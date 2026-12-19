"""Letterhead import pipeline — scans / PDFs / images → normalized template.

Accepts raster images (PNG/JPEG/WebP/TIFF) and PDFs. Normalizes to an sRGB
PNG at a safe print resolution, trims paper whitespace, auto-rotates using
EXIF, and (optionally) runs lightweight analysis to extract:

- a 3-stop brand palette (Pillow quantize over header+footer bands)
- header / footer vertical zones (whitespace-delimited bands)
- OCR'd text (ONLY if `pytesseract` is importable and tesseract is installed)

The pipeline is deliberately tolerant: every optional step returns `None`
rather than raising so the caller can fall back to a plain template-mode
import. PDFs use ``pypdfium2`` (pure wheels, no system deps) when
available; absent that, the first page of a PDF cannot be rasterised and
the import is rejected with ``"pdf_render_unavailable"``.
"""
from __future__ import annotations

import base64
import hashlib
import io
import os
from dataclasses import dataclass, field, asdict
from typing import Any

from PIL import Image, ImageOps


# ---------------------------------------------------------------------------
# Limits & accepted types
# ---------------------------------------------------------------------------

ACCEPTED_IMAGE_MIMES = {
    "image/png",
    "image/jpeg",
    "image/jpg",
    "image/webp",
    "image/tiff",
}
ACCEPTED_PDF_MIMES = {"application/pdf"}

MAX_IMAGE_BYTES = 10 * 1024 * 1024   # 10 MB raster
MAX_PDF_BYTES = 25 * 1024 * 1024     # 25 MB PDF

# Longest edge of the normalized PNG (keeps DB-stored data URIs reasonable).
MAX_LONG_EDGE_PX = 2200
PDF_RENDER_DPI = 220


# ---------------------------------------------------------------------------
# Result container
# ---------------------------------------------------------------------------

@dataclass
class ImportResult:
    png_bytes: bytes
    mime: str = "image/png"
    width: int = 0
    height: int = 0
    page_count: int = 1
    source_kind: str = "image"   # "image" | "pdf"
    thumbnail_data_uri: str = ""
    sha256: str = ""
    detection: dict[str, Any] = field(default_factory=dict)

    def as_payload(self) -> dict[str, Any]:
        d = asdict(self)
        # Drop raw bytes from JSON responses.
        d.pop("png_bytes", None)
        return d


class ImportError(Exception):
    """Raised for user-facing import failures. ``code`` is a stable string."""

    def __init__(self, code: str, message: str = "") -> None:
        super().__init__(message or code)
        self.code = code


# ---------------------------------------------------------------------------
# Public entry points
# ---------------------------------------------------------------------------

def handle_upload(
    raw: bytes,
    mime: str,
    filename: str = "",
    *,
    analyze: bool = True,
) -> ImportResult:
    """Normalize an uploaded letterhead into a PNG + optional detection payload."""
    mime = (mime or "").lower().strip()
    if mime == "image/jpg":
        mime = "image/jpeg"

    if not mime or mime == "application/octet-stream":
        mime = _guess_mime(filename)

    if mime in ACCEPTED_PDF_MIMES:
        if len(raw) > MAX_PDF_BYTES:
            raise ImportError("file_too_large", "PDF exceeds 25 MB limit.")
        pil, page_count = _rasterize_pdf_first_page(raw)
        source_kind = "pdf"
    elif mime in ACCEPTED_IMAGE_MIMES:
        if len(raw) > MAX_IMAGE_BYTES:
            raise ImportError("file_too_large", "Image exceeds 10 MB limit.")
        pil = _load_raster(raw)
        page_count = 1
        source_kind = "image"
    else:
        raise ImportError("unsupported_mime", f"Unsupported file type: {mime}")

    pil = _normalize(pil)

    png_bytes = _to_png(pil)
    width, height = pil.size

    thumb = _make_thumbnail(pil, long_edge=320)
    thumb_uri = "data:image/png;base64," + base64.b64encode(thumb).decode("ascii")

    detection: dict[str, Any] = {}
    if analyze:
        try:
            detection = analyze_letterhead(pil)
        except Exception:
            detection = {}

    return ImportResult(
        png_bytes=png_bytes,
        width=width,
        height=height,
        page_count=page_count,
        source_kind=source_kind,
        thumbnail_data_uri=thumb_uri,
        sha256=hashlib.sha256(png_bytes).hexdigest(),
        detection=detection,
    )


# ---------------------------------------------------------------------------
# Loaders & normalization
# ---------------------------------------------------------------------------

def _guess_mime(filename: str) -> str:
    import mimetypes
    guessed, _ = mimetypes.guess_type(filename or "")
    return (guessed or "application/octet-stream").lower()


def _load_raster(raw: bytes) -> Image.Image:
    try:
        im = Image.open(io.BytesIO(raw))
        im.load()
    except Exception as exc:
        raise ImportError("invalid_image", f"Could not decode image: {exc}")
    # EXIF auto-orient before anything else.
    try:
        im = ImageOps.exif_transpose(im)
    except Exception:
        pass
    return im


def _rasterize_pdf_first_page(raw: bytes) -> tuple[Image.Image, int]:
    """Render page 1 of a PDF using pypdfium2. Raises if that lib is missing."""
    try:
        import pypdfium2 as pdfium  # type: ignore
    except Exception:
        raise ImportError(
            "pdf_render_unavailable",
            "PDF rendering requires the 'pypdfium2' package.",
        )
    try:
        doc = pdfium.PdfDocument(raw)
        page_count = len(doc)
        if page_count < 1:
            raise ImportError("pdf_empty", "PDF contains no pages.")
        page = doc[0]
        scale = PDF_RENDER_DPI / 72.0
        pil = page.render(scale=scale).to_pil()
        page.close()
        doc.close()
        return pil, int(page_count)
    except ImportError:
        raise
    except Exception as exc:
        raise ImportError("pdf_render_failed", f"Failed to render PDF: {exc}")


def _normalize(pil: Image.Image) -> Image.Image:
    """Flatten onto white, trim paper whitespace, clamp to MAX_LONG_EDGE_PX."""
    if pil.mode in ("RGBA", "LA") or (pil.mode == "P" and "transparency" in pil.info):
        bg = Image.new("RGB", pil.size, (255, 255, 255))
        rgba = pil.convert("RGBA")
        bg.paste(rgba, mask=rgba.split()[-1])
        pil = bg
    elif pil.mode != "RGB":
        pil = pil.convert("RGB")

    pil = _trim_paper_margins(pil)

    w, h = pil.size
    long_edge = max(w, h)
    if long_edge > MAX_LONG_EDGE_PX:
        scale = MAX_LONG_EDGE_PX / float(long_edge)
        pil = pil.resize((int(w * scale), int(h * scale)), Image.LANCZOS)

    return pil


def _trim_paper_margins(pil: Image.Image) -> Image.Image:
    """Crop uniform near-white borders. Leaves content untouched if no margin."""
    try:
        gray = pil.convert("L")
        # Pixels darker than ~240 count as content.
        mask = gray.point(lambda v: 0 if v >= 240 else 255)
        bbox = mask.getbbox()
    except Exception:
        return pil
    if not bbox:
        return pil
    w, h = pil.size
    x0, y0, x1, y1 = bbox
    # Only trim if margins are plausibly whitespace (each side <15% of edge).
    margin_slack = 2
    if (
        x0 <= int(w * 0.15) + margin_slack
        and y0 <= int(h * 0.15) + margin_slack
        and x1 >= int(w * 0.85) - margin_slack
        and y1 >= int(h * 0.85) - margin_slack
    ):
        pad = 6
        x0 = max(0, x0 - pad)
        y0 = max(0, y0 - pad)
        x1 = min(w, x1 + pad)
        y1 = min(h, y1 + pad)
        return pil.crop((x0, y0, x1, y1))
    return pil


def _to_png(pil: Image.Image) -> bytes:
    buf = io.BytesIO()
    pil.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def _make_thumbnail(pil: Image.Image, long_edge: int = 320) -> bytes:
    w, h = pil.size
    if max(w, h) > long_edge:
        s = long_edge / float(max(w, h))
        thumb = pil.resize((max(1, int(w * s)), max(1, int(h * s))), Image.LANCZOS)
    else:
        thumb = pil.copy()
    return _to_png(thumb)


# ---------------------------------------------------------------------------
# Detection — palette, zones, optional OCR
# ---------------------------------------------------------------------------

def analyze_letterhead(pil: Image.Image) -> dict[str, Any]:
    """Return a best-effort detection payload; every subkey is optional."""
    out: dict[str, Any] = {}
    try:
        out["palette"] = _extract_palette(pil)
    except Exception:
        out["palette"] = []
    try:
        out["zones"] = _detect_zones(pil)
    except Exception:
        out["zones"] = {}
    ocr = _try_ocr(pil, out.get("zones"))
    if ocr:
        out["ocr"] = ocr
    return out


def _extract_palette(pil: Image.Image, k: int = 5) -> list[dict[str, Any]]:
    """Dominant non-white colors from the top 30% + bottom 20% bands."""
    w, h = pil.size
    header_band = pil.crop((0, 0, w, int(h * 0.30)))
    footer_band = pil.crop((0, int(h * 0.80), w, h))
    combined = Image.new("RGB", (w, header_band.height + footer_band.height), (255, 255, 255))
    combined.paste(header_band, (0, 0))
    combined.paste(footer_band, (0, header_band.height))

    small = combined.copy()
    small.thumbnail((360, 480), Image.LANCZOS)
    quant = small.convert("RGB").quantize(colors=max(3, k), method=Image.Quantize.MEDIANCUT)
    palette = quant.getpalette() or []
    counts = sorted(quant.getcolors() or [], reverse=True)

    entries: list[dict[str, Any]] = []
    seen: set[str] = set()
    for count, idx in counts:
        r = palette[idx * 3]
        g = palette[idx * 3 + 1]
        b = palette[idx * 3 + 2]
        # Skip near-white & near-black (paper + body text).
        if r > 236 and g > 236 and b > 236:
            continue
        if r < 20 and g < 20 and b < 20:
            continue
        hex_code = f"#{r:02x}{g:02x}{b:02x}"
        if hex_code in seen:
            continue
        seen.add(hex_code)
        entries.append({
            "hex": hex_code,
            "rgb": [int(r), int(g), int(b)],
            "weight": int(count),
        })
        if len(entries) >= 3:
            break
    return entries


def _detect_zones(pil: Image.Image) -> dict[str, Any]:
    """Pinpoint the actual end of the header band + start of the footer band.

    Approach: for every row (downsampled), measure the fraction of dark pixels.
    The header is the top contiguous region of mostly-content rows, but body
    text can interrupt that. We find the *first long run of near-empty rows*
    after the first content row — that gap marks the end of the header. Same
    logic from the bottom for the footer.
    """
    w, h = pil.size
    if w < 10 or h < 10:
        return {}
    gray = pil.convert("L")
    row_stride = max(1, h // 500)
    gray_bytes = gray.tobytes()
    densities: list[float] = []
    for y in range(0, h, row_stride):
        start = y * w
        row_data = gray_bytes[start:start + w]
        dark = sum(1 for v in row_data if v < 220)
        densities.append(dark / float(max(1, w)))

    n = len(densities)
    if not n:
        return {}

    # Noise-aware thresholds: many real letterheads have a side rule or
    # watermark that puts a constant low-density "noise floor" on every row.
    # Pure-whitespace rows won't be exactly zero. Compute the floor from the
    # calmest 30% of rows and set thresholds relative to it.
    sorted_d = sorted(densities)
    quiet = sorted_d[: max(1, int(n * 0.30))]
    noise_floor = sum(quiet) / float(len(quiet))
    empty_threshold = noise_floor + 0.010  # ≤ 1% above the floor still counts as whitespace
    content_threshold = max(noise_floor + 0.025, 0.020)
    min_gap_rows = max(4, int(n * 0.02))  # ≥2% of page height to count as a gap

    # Find the first content row anywhere near the top (ignore leading paper).
    first_content = 0
    for i, dens in enumerate(densities):
        if dens >= content_threshold:
            first_content = i
            break

    # Walk forward from first_content and locate the first whitespace gap of
    # at least `min_gap_rows`. That gap's top is the end of the header.
    header_end = first_content
    gap_start: int | None = None
    for i in range(first_content, n):
        if densities[i] <= empty_threshold:
            if gap_start is None:
                gap_start = i
            elif i - gap_start >= min_gap_rows:
                header_end = gap_start
                break
        else:
            gap_start = None
    else:
        # No internal gap found — treat the whole page as the header.
        header_end = min(int(n * 0.30), n - 1)

    # Walk BACKWARDS from the bottom and locate the first whitespace gap.
    last_content = n - 1
    for i in range(n - 1, -1, -1):
        if densities[i] >= content_threshold:
            last_content = i
            break

    footer_start = last_content
    gap_bot_start: int | None = None
    for i in range(last_content, -1, -1):
        if densities[i] <= empty_threshold:
            if gap_bot_start is None:
                gap_bot_start = i
            elif gap_bot_start - i >= min_gap_rows:
                footer_start = gap_bot_start
                break
        else:
            gap_bot_start = None
    else:
        footer_start = max(int(n * 0.70), 0)

    header_px = header_end * row_stride
    footer_px = (n - 1 - footer_start) * row_stride
    header_ratio = header_px / float(h)
    footer_ratio = footer_px / float(h)
    # Clamp to sensible bounds so an empty page doesn't produce an all-header layout.
    header_ratio = max(0.07, min(0.40, header_ratio))
    footer_ratio = max(0.04, min(0.25, footer_ratio))

    return {
        "header_ratio": round(header_ratio, 3),
        "footer_ratio": round(footer_ratio, 3),
        "header_px": int(header_px),
        "footer_px": int(footer_px),
    }


def _try_ocr(pil: Image.Image, zones: dict[str, Any] | None = None) -> dict[str, Any] | None:
    """Optional OCR. Reads header, footer, AND body zones so callers can seed
    an editable content area with the original body text from the scan.

    Returns None unless ``pytesseract`` + the ``tesseract`` binary are usable.
    """
    if os.environ.get("TRUSTSEAL_LETTERHEAD_OCR", "").lower() in ("0", "false", "off"):
        return None
    try:
        import pytesseract  # type: ignore
    except Exception:
        return None
    try:
        pytesseract.get_tesseract_version()
    except Exception:
        return None
    try:
        w, h = pil.size
        hr = float((zones or {}).get("header_ratio") or 0.22)
        fr = float((zones or {}).get("footer_ratio") or 0.14)
        hr = max(0.07, min(0.40, hr))
        fr = max(0.04, min(0.25, fr))
        header = pil.crop((0, 0, w, int(h * hr)))
        footer = pil.crop((0, int(h * (1 - fr)), w, h))
        body = pil.crop((0, int(h * hr), w, int(h * (1 - fr))))
        header_text = pytesseract.image_to_string(header).strip()
        footer_text = pytesseract.image_to_string(footer).strip()
        body_text = pytesseract.image_to_string(body).strip()
    except Exception:
        return None
    header_text = header_text[:800]
    footer_text = footer_text[:800]
    body_text = body_text[:4000]
    if not header_text and not footer_text and not body_text:
        return None
    # Convert the OCR body text into an editor-friendly HTML snippet so the
    # letterhead can hand it straight to the document editor as default content.
    body_html = ""
    if body_text:
        import html as _h
        paras = [p.strip() for p in body_text.split("\n\n") if p.strip()]
        body_html = "\n".join(
            f"<p>{_h.escape(p).replace(chr(10), '<br>')}</p>" for p in paras
        )
    return {
        "header_text": header_text,
        "footer_text": footer_text,
        "body_text": body_text,
        "body_html": body_html,
    }
