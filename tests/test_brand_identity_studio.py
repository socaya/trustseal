"""End-to-end tests for TRUSTSEAL Brand Identity Studio.

Covers:
- Parametric SVG engine (24 icons, 12 palettes, 4 production variants, HEX->RGB/CMYK)
- Smashing-Logo-style 12-concept generator
- Authenticated REST API (/api/brand-studio/*) CRUD, SVG export, and Media Library publishing
- Brand Studio web view (/brand-studio), Printable Brand Guidelines Book (/brand-studio/guidelines/<id>),
  and public module showcase (/platform/brand-studio)
"""
from __future__ import annotations

import pytest

from app.extensions import db
from app.models.media_asset import MediaAsset
from app.models.organization import Organization
from app.models.tsd_letterhead import TSDLetterhead
from app.models.tsd_stamp import TSDStamp
from app.models.user import User
from app.services.brand_icon_catalog import ICON_SECTORS, catalog_total_count, search_icon_catalog
from app.services.brand_studio_engine import (
    BRAND_ICONS,
    BRAND_PALETTES,
    FONT_PAIRINGS,
    GOOGLE_FONTS_URL,
    GOOGLE_FONTS_URLS,
    LOGO_SHAPES,
    MOCKUP_CATALOG,
    build_brand_guidelines,
    generate_logo_concepts,
    hex_to_cmyk,
    hex_to_rgb,
    render_logo_variants,
    sanitize_custom_svg_paths,
)


def _create_logged_in_client(pg_app):
    with pg_app.app_context():
        org = Organization(name="Apex Sovereign Holdings")
        db.session.add(org)
        db.session.flush()
        user = User(
            email="brand.director@apex.test",
            username="brand_director",
            first_name="Elena",
            last_name="Vance",
            organization_id=org.id,
            is_active=True,
        )
        user.set_password("BrandStudio#2026!")
        db.session.add(user)
        db.session.commit()
        uid = user.id
        oid = org.id

    client = pg_app.test_client()
    with client.session_transaction() as sess:
        sess["_user_id"] = str(uid)
        sess["_fresh"] = True
    return client, uid, oid


def test_engine_catalog_and_color_math():
    assert len(BRAND_ICONS) == 24
    assert catalog_total_count() >= 5400
    assert len(ICON_SECTORS) == 25
    assert len(BRAND_PALETTES) == 12
    assert len(FONT_PAIRINGS) == 60
    assert len(GOOGLE_FONTS_URLS) == 2
    assert len(LOGO_SHAPES) == 12
    assert "fonts.googleapis.com" in GOOGLE_FONTS_URL
    assert len(MOCKUP_CATALOG) == 10

    # Interactive shape + curved arc composition rendering
    comp_v = render_logo_variants({
        "brand_name": "Sovereign Vault",
        "tagline": "Verified Trust",
        "icon_id": "shield_check",
        "composition": {
            "enabled": True,
            "canvas_w": 600,
            "canvas_h": 360,
            "shape": "double_seal",
            "curved_text": True,
            "frame": {"x": 300, "y": 180, "w": 306, "h": 306},
            "icon": {"x": 300, "y": 180, "size": 100, "rotate": 0, "visible": True},
            "title": {"x": 300, "y": 90, "size": 22, "rotate": 0, "anchor": "middle", "visible": True},
            "tagline": {"x": 300, "y": 274, "size": 12, "rotate": 0, "anchor": "middle", "visible": True},
        },
    })
    assert "<textPath" in comp_v["primary_svg"]
    assert "SOVEREIGN VAULT" in comp_v["primary_svg"]
    assert hex_to_rgb("#002769") == (0, 39, 105)
    c, m, y, k = hex_to_cmyk("#002769")
    assert c == 100 and k > 50

    # 5,424-icon catalog search & sector filtering
    res = search_icon_catalog(q="shield", sector="Security & Defense", page=1, per_page=24, extra_flagship=BRAND_ICONS)
    assert res["total"] >= 5424
    assert res["filtered_total"] >= 60
    assert len(res["icons"]) == 24

    # Custom drawn vector SVG sanitization (strips scripts/event handlers, preserves geometric primitives)
    dirty = '<path d="M4 4 L44 44" stroke="{primary}" stroke-width="3"/><script>alert(1)</script><circle cx="24" cy="24" r="8" fill="{secondary}" onload="evil()"/>'
    clean = sanitize_custom_svg_paths(dirty)
    assert "<script" not in clean
    assert "onload" not in clean
    assert "<path " in clean and "<circle " in clean

    # Render using a catalog icon ID (#ico_0042) and a custom drawn icon
    cat_v = render_logo_variants({"brand_name": "Aero Cargo", "icon_id": "ico_0042"})
    assert "<svg" in cat_v["primary_svg"]
    drawn_v = render_logo_variants({
        "brand_name": "Handcrafted Guild",
        "icon_id": "custom_drawn",
        "custom_icon_paths": clean,
        "primary_color": "#002769",
        "secondary_color": "#02982e",
    })
    assert "#002769" in drawn_v["icon_only_svg"] and "#02982e" in drawn_v["icon_only_svg"]

    variants = render_logo_variants({
        "brand_name": "Meridian Capital",
        "tagline": "Verified Trust",
        "icon_id": "shield_check",
        "logo_layout": "horizontal",
        "primary_color": "#002769",
        "secondary_color": "#02982e",
    })
    for key in ("primary_svg", "mono_dark_svg", "mono_light_svg", "icon_only_svg"):
        assert "<svg" in variants[key]
        assert "</svg>" in variants[key]

    concepts = generate_logo_concepts(
        brand_name="Meridian Capital",
        tagline="Global Advisory",
        industry="Finance, Banking & SACCO",
        count=12,
    )
    assert len(concepts) == 12
    assert len({c["icon_id"] for c in concepts}) >= 6

    book = build_brand_guidelines({"brand_name": "Meridian Capital", "primary_color": "#002769"})
    assert len(book["colors"]) == 5
    assert book["colors"][0]["hex"] == "#002769"
    assert len(book["dos"]) >= 4 and len(book["donts"]) >= 4


def test_brand_studio_api_and_views_end_to_end(pg_app):
    client, _uid, oid = _create_logged_in_client(pg_app)
    hdrs = {"X-Requested-With": "fetch"}

    # 1. Public showcase page
    pub = client.get("/platform/brand-studio")
    assert pub.status_code == 200
    assert b"Brand Identity Studio" in pub.data

    # 2. Studio main view (platform ribbon, 5,424 icons, draw board, Google Fonts)
    studio = client.get("/brand-studio")
    assert studio.status_code == 200
    assert b"BRAND" in studio.data
    assert b"ts-ed__ribbon" in studio.data
    assert b"drawBoardSvg" in studio.data
    assert b"fonts.googleapis.com" in studio.data

    # 3. Catalog + 5,424-icon search endpoint
    cat = client.get("/api/brand-studio/catalog", headers=hdrs)
    assert cat.status_code == 200
    cdata = cat.get_json()
    assert len(cdata["icons"]) == 24
    assert cdata["total_icons"] >= 5424
    assert len(cdata["fonts"]) == 60
    assert len(cdata["shapes"]) == 12
    assert len(cdata["mockups"]) == 10

    ico_search = client.get("/api/brand-studio/icons?sector=Finance+%26+Banking&page=1&per_page=30", headers=hdrs)
    assert ico_search.status_code == 200
    idata = ico_search.get_json()
    assert idata["total"] >= 5424
    assert idata["filtered_total"] >= 180
    assert len(idata["icons"]) == 30

    # 3b. Save & render a kit with a custom hand-drawn SVG mark
    drawn_kit_res = client.post(
        "/api/brand-studio/kits",
        headers=hdrs,
        json={
            "brand_name": "Atelier Vector",
            "tagline": "Handcrafted Identity",
            "icon_id": "custom_drawn",
            "custom_icon_paths": '<polygon points="24,4 44,40 4,40" fill="{primary}"/><circle cx="24" cy="28" r="5" fill="{secondary}"/>',
            "primary_color": "#002769",
            "secondary_color": "#02982e",
        },
    )
    assert drawn_kit_res.status_code == 201
    dkit = drawn_kit_res.get_json()["kit"]
    assert dkit["icon_id"] == "custom_drawn"
    assert "<polygon" in dkit["icon_only_svg"] and "#02982e" in dkit["icon_only_svg"]

    # 4. Concept Generator (12 Smashing-Logo concepts)
    gen = client.post(
        "/api/brand-studio/generate",
        headers=hdrs,
        json={
            "brand_name": "Vanguard Logistics",
            "tagline": "Precision Fleet Mobility",
            "industry": "Logistics, Fleet & Trade",
            "count": 12,
        },
    )
    assert gen.status_code == 200
    gdata = gen.get_json()
    assert gdata["count"] == 12
    assert len(gdata["concepts"]) == 12
    first = gdata["concepts"][0]

    # 5. Create Brand Identity Kit
    created = client.post(
        "/api/brand-studio/kits",
        headers=hdrs,
        json={
            "brand_name": first["brand_name"],
            "tagline": first["tagline"],
            "industry": first["industry"],
            "icon_id": first["icon_id"],
            "logo_layout": first["logo_layout"],
            "primary_color": first["primary_color"],
            "secondary_color": first["secondary_color"],
        },
    )
    assert created.status_code == 201
    kit = created.get_json()["kit"]
    kit_id = kit["id"]
    assert kit["kit_ref"].startswith("BRD-")
    assert "<svg" in kit["primary_svg"]

    # 6. Update Kit
    patched = client.patch(
        f"/api/brand-studio/kits/{kit_id}",
        headers=hdrs,
        json={"logo_layout": "emblem", "primary_color": "#0b1930"},
    )
    assert patched.status_code == 200
    assert patched.get_json()["kit"]["logo_layout"] == "emblem"
    assert patched.get_json()["kit"]["primary_color"] == "#0b1930"

    # 7. Export SVG + Guidelines JSON
    exp_svg = client.get(f"/api/brand-studio/kits/{kit_id}/export/primary", headers=hdrs)
    assert exp_svg.status_code == 200
    assert exp_svg.mimetype == "image/svg+xml"
    assert b"<svg" in exp_svg.data

    exp_guide = client.get(f"/api/brand-studio/kits/{kit_id}/export/guidelines", headers=hdrs)
    assert exp_guide.status_code == 200
    assert len(exp_guide.get_json()["guidelines"]["colors"]) == 5

    # 8. Publish directly into TRUSTSEAL Media Library
    pub_media = client.post(
        f"/api/brand-studio/kits/{kit_id}/publish-media",
        headers=hdrs,
        json={"variant": "primary"},
    )
    assert pub_media.status_code == 201
    pdata = pub_media.get_json()
    assert pdata["published"] is True
    assert pdata["media_asset"]["category"] == "logo"
    with pg_app.app_context():
        ma = db.session.get(MediaAsset, pdata["media_asset"]["id"])
        assert ma is not None
        assert ma.organization_id == oid
        assert ma.mime_type == "image/svg+xml"

    # 9. Printable Brand Guidelines Book HTML route
    book_page = client.get(f"/brand-studio/guidelines/{kit_id}")
    assert book_page.status_code == 200
    assert b"Vanguard Logistics" in book_page.data
    assert b"Official Color System" in book_page.data

    # 10. Printable Executive Business Cards route
    cards_page = client.get(f"/brand-studio/business-cards/{kit_id}")
    assert cards_page.status_code == 200
    assert b"Executive Business Cards" in cards_page.data
    assert b"8-Up A4 Sheet" in cards_page.data

    # 11. Cross-module integration: Brand Kit -> Letterhead Studio
    lh_res = client.post(
        f"/api/brand-studio/kits/{kit_id}/create-letterhead",
        headers=hdrs,
        json={"style": "ceremonial_crest", "address": "14th Floor, Vanguard Plaza"},
    )
    assert lh_res.status_code == 201
    lh_data = lh_res.get_json()
    assert lh_data["created"] is True
    assert lh_data["edit_url"].startswith("/letterheads?id=")
    with pg_app.app_context():
        lh_row = db.session.get(TSDLetterhead, lh_data["letterhead"]["id"])
        assert lh_row is not None
        assert lh_row.layout["accent_color"] == "#0b1930"
        assert "data:image/svg+xml;base64," in lh_row.layout["logo_data_uri"]

    # 12. Cross-module integration: Brand Kit -> Stamp Studio (seal + rect)
    for st_kind in ("seal", "company_rect"):
        st_res = client.post(
            f"/api/brand-studio/kits/{kit_id}/create-stamp",
            headers=hdrs,
            json={"kind": st_kind, "center_text": "VERIFIED SEAL"},
        )
        assert st_res.status_code == 201
        st_data = st_res.get_json()
        assert st_data["created"] is True
        assert st_data["edit_url"].startswith("/stamps/studio/")
        assert "<svg" in st_data["stamp"]["svg"]
        with pg_app.app_context():
            st_row = db.session.get(TSDStamp, st_data["stamp"]["id"])
            assert st_row is not None
            assert st_row.kind == st_kind
            assert st_row.layout["color"] == "#0b1930"

    # 13. One-click Deploy Complete Brand Suite (Media + Letterhead + 2 Seals)
    suite_res = client.post(
        f"/api/brand-studio/kits/{kit_id}/deploy-brand-suite",
        headers=hdrs,
        json={"style": "executive_split"},
    )
    assert suite_res.status_code == 201
    suite = suite_res.get_json()
    assert suite["deployed"] is True
    assert len(suite["media_assets"]) == 2
    assert suite["links"]["letterhead_url"].startswith("/letterheads?id=")
    assert suite["links"]["stamp_seal_url"].startswith("/stamps/studio/")
    assert suite["links"]["stamp_dated_url"].startswith("/stamps/studio/")
    assert suite["links"]["business_cards_url"] == f"/brand-studio/business-cards/{kit_id}"

    # 14. Bidirectional pull selectors render cleanly in Letterhead & Stamp Studios
    lh_view = client.get(suite["links"]["letterhead_url"])
    assert lh_view.status_code == 200
    assert b"lh-brand-kit-sel" in lh_view.data

    st_view = client.get(suite["links"]["stamp_seal_url"])
    assert st_view.status_code == 200
    assert b"st-brand-kit-sel" in st_view.data

    # 15. Soft-delete Kit
    deleted = client.delete(f"/api/brand-studio/kits/{kit_id}", headers=hdrs)
    assert deleted.status_code == 200
    assert deleted.get_json()["deleted"] is True
