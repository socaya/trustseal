"""Unit tests for the letterhead import pipeline.

These tests exercise the pure-function layer
(``app/services/letterhead_import.py``) without touching the database or
Flask app, so they skip the Postgres fixtures entirely.
"""
from __future__ import annotations

import io

import pytest
from PIL import Image, ImageDraw

from app.services.letterhead_import import (
    ACCEPTED_IMAGE_MIMES,
    ACCEPTED_PDF_MIMES,
    ImportError as LHImportError,
    MAX_IMAGE_BYTES,
    MAX_PDF_BYTES,
    analyze_letterhead,
    handle_upload,
)

# _build_imported_layout lives on the API module — import separately so it
# can be tested without a Flask request context.
from app.blueprints.estamp.media_letterheads_api import _build_imported_layout


def _mock_letterhead_png(
    width: int = 1240,
    height: int = 1754,
    header_color: str = "#0f213d",
    footer_color: str = "#c59b27",
) -> bytes:
    """Build a minimally realistic letterhead image for testing."""
    im = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(im)
    draw.rectangle([0, 0, width, int(height * 0.14)], fill=header_color)
    draw.rectangle([0, int(height * 0.90), width, height], fill=footer_color)
    draw.rectangle([80, 80, 200, 200], fill=footer_color)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return buf.getvalue()


# ---------------------------------------------------------------------------
# handle_upload success paths
# ---------------------------------------------------------------------------

def test_handle_upload_png_returns_normalized_result():
    raw = _mock_letterhead_png()
    result = handle_upload(raw, "image/png", filename="Acme Letterhead.png", analyze=True)
    assert result.mime == "image/png"
    assert result.source_kind == "image"
    assert result.page_count == 1
    assert result.width > 0 and result.height > 0
    assert result.thumbnail_data_uri.startswith("data:image/png;base64,")
    assert len(result.sha256) == 64


def test_handle_upload_jpeg_alias_accepted():
    """image/jpg should be normalized to image/jpeg under the hood."""
    im = Image.new("RGB", (400, 600), "white")
    buf = io.BytesIO()
    im.save(buf, format="JPEG")
    result = handle_upload(buf.getvalue(), "image/jpg", filename="x.jpg", analyze=False)
    assert result.source_kind == "image"


def test_handle_upload_clamps_long_edge():
    """Oversized images are downscaled to MAX_LONG_EDGE_PX."""
    im = Image.new("RGB", (4000, 5600), "white")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    result = handle_upload(buf.getvalue(), "image/png", analyze=False)
    assert max(result.width, result.height) <= 2200


# ---------------------------------------------------------------------------
# handle_upload rejection codes (stable for UI)
# ---------------------------------------------------------------------------

def test_handle_upload_rejects_unsupported_mime():
    with pytest.raises(LHImportError) as exc_info:
        handle_upload(b"junk", "application/zip", filename="x.zip")
    assert exc_info.value.code == "unsupported_mime"


def test_handle_upload_rejects_oversized_image():
    big = b"x" * (MAX_IMAGE_BYTES + 1)
    with pytest.raises(LHImportError) as exc_info:
        handle_upload(big, "image/png", filename="big.png")
    assert exc_info.value.code == "file_too_large"


def test_handle_upload_rejects_oversized_pdf():
    big = b"%PDF-1.4\n" + (b"x" * MAX_PDF_BYTES)
    with pytest.raises(LHImportError) as exc_info:
        handle_upload(big, "application/pdf", filename="big.pdf")
    assert exc_info.value.code == "file_too_large"


def test_handle_upload_rejects_corrupt_image():
    with pytest.raises(LHImportError) as exc_info:
        handle_upload(b"not an image", "image/png", filename="x.png")
    assert exc_info.value.code == "invalid_image"


def test_handle_upload_pdf_requires_renderer():
    """Without pypdfium2 installed the service must fail with a stable code.

    When pypdfium2 IS installed, the fake PDF above still fails — but with a
    different code (``pdf_render_failed``). Either outcome is acceptable as a
    stable UI-facing error.
    """
    with pytest.raises(LHImportError) as exc_info:
        handle_upload(b"%PDF-1.4\n%junk\n", "application/pdf", filename="x.pdf")
    assert exc_info.value.code in {"pdf_render_unavailable", "pdf_render_failed"}


# ---------------------------------------------------------------------------
# Detection (palette + zones)
# ---------------------------------------------------------------------------

def test_analyze_letterhead_extracts_palette_and_zones():
    im = Image.open(io.BytesIO(_mock_letterhead_png())).convert("RGB")
    detection = analyze_letterhead(im)
    palette = detection.get("palette", [])
    assert len(palette) >= 2, "expected at least navy + gold in palette"
    # Palette hex codes should be close to the input colours.
    hexes = [p["hex"].lower() for p in palette]
    assert any(h.startswith("#0") or h.startswith("#1") for h in hexes), hexes
    zones = detection.get("zones", {})
    assert 0 < zones.get("header_ratio", 0) <= 0.45
    assert 0 < zones.get("footer_ratio", 0) <= 0.35


def test_analyze_letterhead_handles_blank_page():
    im = Image.new("RGB", (800, 1100), "white")
    detection = analyze_letterhead(im)
    assert detection.get("palette") == [] or isinstance(detection["palette"], list)


# ---------------------------------------------------------------------------
# _build_imported_layout (API-layer helper)
# ---------------------------------------------------------------------------

def test_build_imported_layout_template_mode_hides_native_header():
    layout = _build_imported_layout(
        asset_id=42,
        data_uri="data:image/png;base64,AAA",
        mode="template",
        opacity=90,
        detection={"palette": [{"hex": "#0f213d"}, {"hex": "#c59b27"}]},
        brand_kit_id=None,
    )
    assert layout["imported_background"]["asset_id"] == 42
    assert layout["imported_background"]["mode"] == "template"
    assert layout["imported_background"]["opacity"] == 90
    assert layout["hide_org_name"] is True
    assert layout["show_footer"] is False
    assert layout["accent_color"] == "#0f213d"
    assert layout["brand_secondary"] == "#c59b27"


def test_build_imported_layout_header_only_keeps_footer_editable():
    layout = _build_imported_layout(
        asset_id=1,
        data_uri="data:image/png;base64,AAA",
        mode="header_only",
        opacity=95,
        detection={},
        brand_kit_id=None,
    )
    assert layout["imported_background"]["mode"] == "header_only"
    assert layout["hide_org_name"] is False
    assert layout["show_footer"] is True


def test_build_imported_layout_normalizes_invalid_mode():
    layout = _build_imported_layout(
        asset_id=1,
        data_uri="data:image/png;base64,AAA",
        mode="UNKNOWN",
        opacity=999,          # clamped
        detection={},
        brand_kit_id=None,
    )
    assert layout["imported_background"]["mode"] == "template"
    assert layout["imported_background"]["opacity"] == 100


def test_build_imported_layout_seeds_text_from_ocr():
    layout = _build_imported_layout(
        asset_id=1,
        data_uri="data:image/png;base64,AAA",
        mode="header_only",
        opacity=95,
        detection={
            "ocr": {
                "header_text": "ACME HOLDINGS LIMITED\n14th Floor Delta Towers",
                "footer_text": "Confidential · All Rights Reserved",
            },
        },
        brand_kit_id=7,
    )
    assert layout["org_name"] == "ACME HOLDINGS LIMITED"
    assert layout["footer_text"].startswith("Confidential")
    assert layout["brand_identity_kit_id"] == 7


# ---------------------------------------------------------------------------
# Constants / mime surface
# ---------------------------------------------------------------------------

def test_mime_surface_stays_tight():
    """The UI advertises these exact types in the file-picker accept attr."""
    assert "application/pdf" in ACCEPTED_PDF_MIMES
    assert {"image/png", "image/jpeg", "image/webp", "image/tiff"}.issubset(
        ACCEPTED_IMAGE_MIMES
    )
    # Guard against accidental re-admission of unsafe types.
    assert "image/svg+xml" not in ACCEPTED_IMAGE_MIMES
