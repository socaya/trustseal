"""TRUSTSEAL Brand Identity Studio Engine.

Provides:
- 24 bespoke precision geometric vector brand marks (pure SVG, zero external CDN icons)
- 12 curated executive color palettes with exact HEX, RGB, CMYK & WCAG contrast specs
- 10 curated typography pairings (modern sans, editorial serif, geometric display)
- Smashing-Logo-style multi-concept generator producing 12 distinct brand identities
- 4 production vector logo lockups (primary full-color, dark monochrome, reversed light, square icon)
- Comprehensive Brand Guidelines generator (clear space, minimum sizes, color specs, voice, misuse rules)
"""
from __future__ import annotations

import hashlib
import html
import re
from typing import Any

from app.services.brand_icon_catalog import get_catalog_icon, search_icon_catalog

# ---------------------------------------------------------------------------
# 1. Bespoke Geometric Vector Marks (48x48 viewBox, {primary} & {secondary})
# ---------------------------------------------------------------------------

BRAND_ICONS: list[dict[str, str]] = [
    {
        "id": "shield_check",
        "name": "Verified Shield",
        "category": "Trust & Security",
        "paths": (
            '<path d="M24 4L40 10V23C40 33.2 33.1 41.3 24 44C14.9 41.3 8 33.2 8 23V10L24 4Z" fill="{primary}"/>'
            '<path d="M24 8.5L36 13V22.8C36 30.8 30.7 37.3 24 39.6V8.5Z" fill="{secondary}" fill-opacity="0.22"/>'
            '<path d="M17.2 24.2L22 29L31.4 18.8" fill="none" stroke="{contrast}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "id": "prism_hex",
        "name": "Prism Hexagon",
        "category": "Technology",
        "paths": (
            '<polygon points="24,4 41,14 41,34 24,44 7,34 7,14" fill="{primary}"/>'
            '<polygon points="24,4 41,14 24,24 7,14" fill="{secondary}"/>'
            '<polygon points="24,24 41,14 41,34 24,44" fill="{primary}" fill-opacity="0.72"/>'
            '<circle cx="24" cy="24" r="4.5" fill="{contrast}"/>'
        ),
    },
    {
        "id": "apex_peak",
        "name": "Apex Summit",
        "category": "Finance & Advisory",
        "paths": (
            '<polygon points="24,6 43,40 32.5,40 24,24 15.5,40 5,40" fill="{primary}"/>'
            '<polygon points="24,18 32,33 16,33" fill="{secondary}"/>'
        ),
    },
    {
        "id": "infinity_arc",
        "name": "Infinity Ribbon",
        "category": "Technology",
        "paths": (
            '<path d="M10 24C10 16.5 16 12 22 17.5L26 21.5C32 27 38 22.5 38 15" fill="none" stroke="{primary}" stroke-width="5.2" stroke-linecap="round"/>'
            '<path d="M38 24C38 31.5 32 36 26 30.5L22 26.5C16 21 10 25.5 10 33" fill="none" stroke="{secondary}" stroke-width="5.2" stroke-linecap="round"/>'
        ),
    },
    {
        "id": "compass_star",
        "name": "North Star Compass",
        "category": "Strategy & Consulting",
        "paths": (
            '<circle cx="24" cy="24" r="19" fill="none" stroke="{primary}" stroke-width="3"/>'
            '<polygon points="24,7 28.5,19.5 41,24 28.5,28.5 24,41 19.5,28.5 7,24 19.5,19.5" fill="{primary}"/>'
            '<polygon points="24,12 27,21 36,24 27,27 24,36 21,27 12,24 21,21" fill="{secondary}"/>'
            '<circle cx="24" cy="24" r="3.2" fill="{contrast}"/>'
        ),
    },
    {
        "id": "crown_crest",
        "name": "Executive Crest",
        "category": "Luxury & Legal",
        "paths": (
            '<path d="M7 34L10 15L18.5 23L24 11L29.5 23L38 15L41 34H7Z" fill="{primary}"/>'
            '<rect x="8" y="36.5" width="32" height="4.5" rx="1.5" fill="{secondary}"/>'
            '<circle cx="24" cy="9" r="2.6" fill="{secondary}"/>'
        ),
    },
    {
        "id": "orbit_ring",
        "name": "Orbital Core",
        "category": "Technology",
        "paths": (
            '<ellipse cx="24" cy="24" rx="19" ry="8.5" transform="rotate(-28 24 24)" fill="none" stroke="{primary}" stroke-width="3.6"/>'
            '<ellipse cx="24" cy="24" rx="19" ry="8.5" transform="rotate(28 24 24)" fill="none" stroke="{secondary}" stroke-width="3.6"/>'
            '<circle cx="24" cy="24" r="6" fill="{primary}"/>'
        ),
    },
    {
        "id": "pillar_monolith",
        "name": "Architectural Pillars",
        "category": "Real Estate & Finance",
        "paths": (
            '<rect x="7" y="18" width="8" height="24" fill="{primary}"/>'
            '<rect x="20" y="8" width="8" height="34" fill="{secondary}"/>'
            '<rect x="33" y="14" width="8" height="28" fill="{primary}"/>'
            '<rect x="5" y="42" width="38" height="3" fill="{primary}"/>'
        ),
    },
    {
        "id": "wave_flow",
        "name": "Horizon Wave",
        "category": "Logistics & Mobility",
        "paths": (
            '<path d="M5 20C11 10 19 10 24 19C29 28 37 28 43 18" fill="none" stroke="{primary}" stroke-width="5.2" stroke-linecap="round"/>'
            '<path d="M5 31C11 21 19 21 24 30C29 39 37 39 43 29" fill="none" stroke="{secondary}" stroke-width="5.2" stroke-linecap="round"/>'
        ),
    },
    {
        "id": "leaf_sprout",
        "name": "Botanical Leaf",
        "category": "Sustainability & Health",
        "paths": (
            '<path d="M10 38C10 18 22 8 40 8C40 26 30 38 10 38Z" fill="{secondary}"/>'
            '<path d="M10 38C18 28 28 20 38 11" fill="none" stroke="{primary}" stroke-width="3.4" stroke-linecap="round"/>'
            '<path d="M18 30C15 24 16 17 20 12" fill="none" stroke="{contrast}" stroke-width="2.4" stroke-linecap="round"/>'
        ),
    },
    {
        "id": "diamond_facet",
        "name": "Faceted Diamond",
        "category": "Luxury & Retail",
        "paths": (
            '<polygon points="14,8 34,8 43,19 24,42 5,19" fill="{primary}"/>'
            '<polygon points="14,8 34,8 29,19 19,19" fill="{secondary}"/>'
            '<polygon points="19,19 29,19 24,42" fill="{contrast}" fill-opacity="0.22"/>'
        ),
    },
    {
        "id": "bridge_arch",
        "name": "Span Bridge",
        "category": "Infrastructure & Engineering",
        "paths": (
            '<path d="M6 36V22C6 13.5 14 8 24 8C34 8 42 13.5 42 22V36H35V23C35 17.5 30 14 24 14C18 14 13 17.5 13 23V36H6Z" fill="{primary}"/>'
            '<rect x="6" y="38" width="36" height="4" fill="{secondary}"/>'
        ),
    },
    {
        "id": "circuit_node",
        "name": "Neural Matrix",
        "category": "Technology",
        "paths": (
            '<rect x="13" y="13" width="22" height="22" rx="4" fill="{primary}"/>'
            '<circle cx="24" cy="24" r="5" fill="{secondary}"/>'
            '<path d="M24 5V13M24 35V43M5 24H13M35 24H43" stroke="{primary}" stroke-width="3.2" stroke-linecap="round"/>'
            '<circle cx="24" cy="5" r="2.6" fill="{secondary}"/>'
            '<circle cx="43" cy="24" r="2.6" fill="{secondary}"/>'
        ),
    },
    {
        "id": "flame_spark",
        "name": "Ignite Spark",
        "category": "Energy & Ventures",
        "paths": (
            '<path d="M25 5C33 13 38 20 38 29C38 37 31.8 43 24 43C16.2 43 10 37 10 29C10 22 14.5 16 19 12C18 18 21 21 23 22C21 15 22 10 25 5Z" fill="{primary}"/>'
            '<path d="M24 24C28 27 30 30.5 30 34C30 37.5 27.3 40 24 40C20.7 40 18 37.5 18 34C18 30.5 20 27 24 24Z" fill="{secondary}"/>'
        ),
    },
    {
        "id": "globe_meridian",
        "name": "Global Meridian",
        "category": "Global Trade",
        "paths": (
            '<circle cx="24" cy="24" r="18" fill="none" stroke="{primary}" stroke-width="3.4"/>'
            '<ellipse cx="24" cy="24" rx="8.5" ry="18" fill="none" stroke="{secondary}" stroke-width="2.8"/>'
            '<line x1="6" y1="24" x2="42" y2="24" stroke="{primary}" stroke-width="2.8"/>'
            '<line x1="9" y1="15" x2="39" y2="15" stroke="{primary}" stroke-width="2"/>'
            '<line x1="9" y1="33" x2="39" y2="33" stroke="{primary}" stroke-width="2"/>'
        ),
    },
    {
        "id": "key_vault",
        "name": "Vault Keystone",
        "category": "Trust & Security",
        "paths": (
            '<rect x="7" y="7" width="34" height="34" rx="7" fill="{primary}"/>'
            '<circle cx="24" cy="20" r="6" fill="{secondary}"/>'
            '<path d="M21 24H27L29 35H19L21 24Z" fill="{contrast}"/>'
        ),
    },
    {
        "id": "scales_justice",
        "name": "Lex Balance",
        "category": "Legal & Governance",
        "paths": (
            '<line x1="24" y1="7" x2="24" y2="39" stroke="{primary}" stroke-width="3.4" stroke-linecap="round"/>'
            '<line x1="10" y1="14" x2="38" y2="14" stroke="{primary}" stroke-width="3.4" stroke-linecap="round"/>'
            '<path d="M10 14L5.5 26H14.5L10 14Z" fill="{secondary}"/>'
            '<path d="M38 14L33.5 26H42.5L38 14Z" fill="{secondary}"/>'
            '<rect x="15" y="38" width="18" height="4" rx="1.5" fill="{primary}"/>'
        ),
    },
    {
        "id": "cube_iso",
        "name": "Isometric Cube",
        "category": "Engineering & SaaS",
        "paths": (
            '<polygon points="24,5 41,14.5 24,24 7,14.5" fill="{secondary}"/>'
            '<polygon points="7,14.5 24,24 24,43 7,33.5" fill="{primary}"/>'
            '<polygon points="41,14.5 24,24 24,43 41,33.5" fill="{primary}" fill-opacity="0.72"/>'
        ),
    },
    {
        "id": "bolt_pulse",
        "name": "Kinetic Pulse",
        "category": "Energy & FinTech",
        "paths": (
            '<polygon points="27,4 10,27 22,27 19,44 38,20 26,20" fill="{primary}"/>'
            '<polygon points="27,4 22,19 31,19" fill="{secondary}"/>'
        ),
    },
    {
        "id": "sunburst_horizon",
        "name": "Dawn Horizon",
        "category": "Hospitality & Media",
        "paths": (
            '<path d="M8 31A16 16 0 0 1 40 31Z" fill="{secondary}"/>'
            '<rect x="5" y="34" width="38" height="4.5" rx="2" fill="{primary}"/>'
            '<rect x="11" y="41" width="26" height="3" rx="1.5" fill="{primary}" fill-opacity="0.7"/>'
        ),
    },
    {
        "id": "helix_dna",
        "name": "Vitality Pulse",
        "category": "Healthcare & Biotech",
        "paths": (
            '<rect x="19" y="6" width="10" height="36" rx="2.5" fill="{primary}"/>'
            '<rect x="6" y="19" width="36" height="10" rx="2.5" fill="{primary}"/>'
            '<rect x="19" y="19" width="10" height="10" rx="2" fill="{secondary}"/>'
        ),
    },
    {
        "id": "feather_quill",
        "name": "Editorial Quill",
        "category": "Publishing & Legal",
        "paths": (
            '<path d="M39 7C25 9 14 19 10 38L14 41C16 33 21 29 29 27C35 23 39 16 39 7Z" fill="{primary}"/>'
            '<path d="M10 38L34 13" stroke="{secondary}" stroke-width="2.8" stroke-linecap="round"/>'
        ),
    },
    {
        "id": "anchor_marine",
        "name": "Maritime Crest",
        "category": "Logistics & Trade",
        "paths": (
            '<circle cx="24" cy="11" r="4.5" fill="none" stroke="{secondary}" stroke-width="3.2"/>'
            '<line x1="24" y1="15.5" x2="24" y2="39" stroke="{primary}" stroke-width="3.6" stroke-linecap="round"/>'
            '<line x1="15" y1="21" x2="33" y2="21" stroke="{primary}" stroke-width="3.2" stroke-linecap="round"/>'
            '<path d="M10 30C10 37 16.5 41 24 41C31.5 41 38 37 38 30" fill="none" stroke="{primary}" stroke-width="3.6" stroke-linecap="round"/>'
        ),
    },
    {
        "id": "monogram_frame",
        "name": "Architectural Frame",
        "category": "Corporate & Consulting",
        "paths": (
            '<rect x="6" y="6" width="36" height="36" fill="none" stroke="{primary}" stroke-width="4"/>'
            '<rect x="13" y="13" width="22" height="22" fill="{primary}"/>'
            '<rect x="26" y="6" width="16" height="8" fill="{secondary}"/>'
        ),
    },
]

BRAND_ICONS_BY_ID = {i["id"]: i for i in BRAND_ICONS}

# ---------------------------------------------------------------------------
# 2. Curated Executive Color Palettes
# ---------------------------------------------------------------------------

BRAND_PALETTES: list[dict[str, str]] = [
    {"id": "trustseal_navy", "name": "TrustSeal Navy & Emerald", "primary": "#002769", "secondary": "#02982e", "accent": "#1d4ed8", "dark": "#0f172a", "light": "#f4f7fc"},
    {"id": "sovereign_gold", "name": "Sovereign Midnight & Gold", "primary": "#0b1930", "secondary": "#c59b27", "accent": "#1e3a5f", "dark": "#070f1d", "light": "#f8f6f0"},
    {"id": "swiss_crimson", "name": "Swiss Crimson & Slate", "primary": "#991b1b", "secondary": "#0f172a", "accent": "#dc2626", "dark": "#111827", "light": "#faf7f7"},
    {"id": "nordic_forest", "name": "Nordic Forest & Sage", "primary": "#064e3b", "secondary": "#10b981", "accent": "#047857", "dark": "#052e16", "light": "#f2faf6"},
    {"id": "fintech_indigo", "name": "FinTech Indigo & Cyan", "primary": "#1e1b4b", "secondary": "#0284c7", "accent": "#4338ca", "dark": "#0f172a", "light": "#f3f6fd"},
    {"id": "obsidian_champagne", "name": "Obsidian & Champagne", "primary": "#18181b", "secondary": "#b48a4e", "accent": "#3f3f46", "dark": "#09090b", "light": "#f9f8f6"},
    {"id": "medtech_teal", "name": "MedTech Deep Teal", "primary": "#115e59", "secondary": "#0ea5e9", "accent": "#0f766e", "dark": "#042f2e", "light": "#f0fdfa"},
    {"id": "energy_amber", "name": "Industrial Navy & Amber", "primary": "#172554", "secondary": "#d97706", "accent": "#1d4ed8", "dark": "#0c142c", "light": "#fdfaf3"},
    {"id": "burgundy_heritage", "name": "Heritage Burgundy & Bronze", "primary": "#5b1525", "secondary": "#b07d48", "accent": "#881337", "dark": "#260910", "light": "#fbf7f8"},
    {"id": "cobalt_electric", "name": "Cobalt Velocity", "primary": "#0038a8", "secondary": "#059669", "accent": "#2563eb", "dark": "#0a1633", "light": "#f2f6ff"},
    {"id": "terracotta_studio", "name": "Architectural Terracotta", "primary": "#9a3412", "secondary": "#1e293b", "accent": "#c2410c", "dark": "#1c1917", "light": "#faf6f3"},
    {"id": "graphite_minimal", "name": "Graphite Architectural", "primary": "#1e293b", "secondary": "#0284c7", "accent": "#334155", "dark": "#0f172a", "light": "#f8fafc"},
]

# 60 Curated Google Web Fonts across 6 categories (loaded cleanly via 2 compact CSS links)
FONT_PAIRINGS: list[dict[str, str]] = [
    # Modern Sans (14)
    {"id": "inter", "name": "Inter", "family": "Inter", "category": "Modern Sans", "heading": "'Inter', sans-serif", "body": "'Inter', sans-serif", "label": "Executive Clean"},
    {"id": "montserrat", "name": "Montserrat", "family": "Montserrat", "category": "Modern Sans", "heading": "'Montserrat', sans-serif", "body": "'Inter', sans-serif", "label": "Geometric Corporate"},
    {"id": "jakarta", "name": "Plus Jakarta Sans", "family": "Plus Jakarta Sans", "category": "Modern Sans", "heading": "'Plus Jakarta Sans', sans-serif", "body": "'Plus Jakarta Sans', sans-serif", "label": "Modern SaaS"},
    {"id": "poppins", "name": "Poppins", "family": "Poppins", "category": "Modern Sans", "heading": "'Poppins', sans-serif", "body": "'Inter', sans-serif", "label": "Friendly Geometric"},
    {"id": "raleway", "name": "Raleway", "family": "Raleway", "category": "Modern Sans", "heading": "'Raleway', sans-serif", "body": "'Inter', sans-serif", "label": "Architectural Thin"},
    {"id": "dm_sans", "name": "DM Sans", "family": "DM Sans", "category": "Modern Sans", "heading": "'DM Sans', sans-serif", "body": "'DM Sans', sans-serif", "label": "Crisp Product"},
    {"id": "outfit", "name": "Outfit", "family": "Outfit", "category": "Modern Sans", "heading": "'Outfit', sans-serif", "body": "'Inter', sans-serif", "label": "Contemporary Bold"},
    {"id": "manrope", "name": "Manrope", "family": "Manrope", "category": "Modern Sans", "heading": "'Manrope', sans-serif", "body": "'Inter', sans-serif", "label": "Fintech Precision"},
    {"id": "work_sans", "name": "Work Sans", "family": "Work Sans", "category": "Modern Sans", "heading": "'Work Sans', sans-serif", "body": "'Inter', sans-serif", "label": "Editorial Utility"},
    {"id": "rubik", "name": "Rubik", "family": "Rubik", "category": "Modern Sans", "heading": "'Rubik', sans-serif", "body": "'Inter', sans-serif", "label": "Rounded Tech"},
    {"id": "nunito_sans", "name": "Nunito Sans", "family": "Nunito Sans", "category": "Modern Sans", "heading": "'Nunito Sans', sans-serif", "body": "'Nunito Sans', sans-serif", "label": "Balanced Warm"},
    {"id": "quicksand", "name": "Quicksand", "family": "Quicksand", "category": "Modern Sans", "heading": "'Quicksand', sans-serif", "body": "'Inter', sans-serif", "label": "Soft Minimal"},
    {"id": "josefin_sans", "name": "Josefin Sans", "family": "Josefin Sans", "category": "Modern Sans", "heading": "'Josefin Sans', sans-serif", "body": "'Inter', sans-serif", "label": "Vintage Geometric"},
    {"id": "syne", "name": "Syne", "family": "Syne", "category": "Modern Sans", "heading": "'Syne', sans-serif", "body": "'Inter', sans-serif", "label": "Avant-Garde Studio"},

    # Geometric & Tech (10)
    {"id": "space_grotesk", "name": "Space Grotesk", "family": "Space Grotesk", "category": "Tech & Futuristic", "heading": "'Space Grotesk', sans-serif", "body": "'Inter', sans-serif", "label": "AI & Engineering"},
    {"id": "orbitron", "name": "Orbitron", "family": "Orbitron", "category": "Tech & Futuristic", "heading": "'Orbitron', sans-serif", "body": "'Inter', sans-serif", "label": "Aerospace & Cyber"},
    {"id": "exo_2", "name": "Exo 2", "family": "Exo 2", "category": "Tech & Futuristic", "heading": "'Exo 2', sans-serif", "body": "'Inter', sans-serif", "label": "Dynamic Tech"},
    {"id": "rajdhani", "name": "Rajdhani", "family": "Rajdhani", "category": "Tech & Futuristic", "heading": "'Rajdhani', sans-serif", "body": "'Inter', sans-serif", "label": "Squared Industrial"},
    {"id": "chakra_petch", "name": "Chakra Petch", "family": "Chakra Petch", "category": "Tech & Futuristic", "heading": "'Chakra Petch', sans-serif", "body": "'Inter', sans-serif", "label": "Hardware & EV"},
    {"id": "audiowide", "name": "Audiowide", "family": "Audiowide", "category": "Tech & Futuristic", "heading": "'Audiowide', sans-serif", "body": "'Inter', sans-serif", "label": "Media & Audio"},
    {"id": "sora", "name": "Sora", "family": "Sora", "category": "Tech & Futuristic", "heading": "'Sora', sans-serif", "body": "'Inter', sans-serif", "label": "Next-Gen Cloud"},
    {"id": "lexend", "name": "Lexend", "family": "Lexend", "category": "Tech & Futuristic", "heading": "'Lexend', sans-serif", "body": "'Inter', sans-serif", "label": "Hyper-Legible"},
    {"id": "oxanium", "name": "Oxanium", "family": "Oxanium", "category": "Tech & Futuristic", "heading": "'Oxanium', sans-serif", "body": "'Inter', sans-serif", "label": "Robotics & Gaming"},
    {"id": "michroma", "name": "Michroma", "family": "Michroma", "category": "Tech & Futuristic", "heading": "'Michroma', sans-serif", "body": "'Inter', sans-serif", "label": "Wide Automotive"},

    # Luxury & Editorial Serif (12)
    {"id": "playfair", "name": "Playfair Display", "family": "Playfair Display", "category": "Luxury Serif", "heading": "'Playfair Display', Georgia, serif", "body": "'Inter', sans-serif", "label": "Luxury Editorial"},
    {"id": "cinzel", "name": "Cinzel", "family": "Cinzel", "category": "Luxury Serif", "heading": "'Cinzel', Georgia, serif", "body": "'Inter', sans-serif", "label": "Sovereign Capitals"},
    {"id": "cormorant", "name": "Cormorant Garamond", "family": "Cormorant Garamond", "category": "Luxury Serif", "heading": "'Cormorant Garamond', Georgia, serif", "body": "'Inter', sans-serif", "label": "Private Banking"},
    {"id": "merriweather", "name": "Merriweather", "family": "Merriweather", "category": "Luxury Serif", "heading": "'Merriweather', Georgia, serif", "body": "'Inter', sans-serif", "label": "Institutional Press"},
    {"id": "lora", "name": "Lora", "family": "Lora", "category": "Luxury Serif", "heading": "'Lora', Georgia, serif", "body": "'Inter', sans-serif", "label": "Contemporary Serif"},
    {"id": "baskerville", "name": "Libre Baskerville", "family": "Libre Baskerville", "category": "Luxury Serif", "heading": "'Libre Baskerville', Georgia, serif", "body": "'Inter', sans-serif", "label": "Law & Chambers"},
    {"id": "bodoni", "name": "Bodoni Moda", "family": "Bodoni Moda", "category": "Luxury Serif", "heading": "'Bodoni Moda', Georgia, serif", "body": "'Inter', sans-serif", "label": "High Fashion"},
    {"id": "eb_garamond", "name": "EB Garamond", "family": "EB Garamond", "category": "Luxury Serif", "heading": "'EB Garamond', Georgia, serif", "body": "'Inter', sans-serif", "label": "Classical Heritage"},
    {"id": "crimson_pro", "name": "Crimson Pro", "family": "Crimson Pro", "category": "Luxury Serif", "heading": "'Crimson Pro', Georgia, serif", "body": "'Inter', sans-serif", "label": "Academic Advisory"},
    {"id": "dm_serif", "name": "DM Serif Display", "family": "DM Serif Display", "category": "Luxury Serif", "heading": "'DM Serif Display', Georgia, serif", "body": "'DM Sans', sans-serif", "label": "Bold Editorial"},
    {"id": "prata", "name": "Prata", "family": "Prata", "category": "Luxury Serif", "heading": "'Prata', Georgia, serif", "body": "'Inter', sans-serif", "label": "Fine Jewellery"},
    {"id": "marcellus", "name": "Marcellus", "family": "Marcellus", "category": "Luxury Serif", "heading": "'Marcellus', Georgia, serif", "body": "'Inter', sans-serif", "label": "Architectural Roman"},

    # Bold Display & Industrial (10)
    {"id": "oswald", "name": "Oswald", "family": "Oswald", "category": "Bold Display", "heading": "'Oswald', sans-serif", "body": "'Inter', sans-serif", "label": "Industrial Condensed"},
    {"id": "bebas_neue", "name": "Bebas Neue", "family": "Bebas Neue", "category": "Bold Display", "heading": "'Bebas Neue', sans-serif", "body": "'Inter', sans-serif", "label": "Impact Headline"},
    {"id": "anton", "name": "Anton", "family": "Anton", "category": "Bold Display", "heading": "'Anton', sans-serif", "body": "'Inter', sans-serif", "label": "Heavy Billboard"},
    {"id": "archivo_black", "name": "Archivo Black", "family": "Archivo Black", "category": "Bold Display", "heading": "'Archivo Black', sans-serif", "body": "'Inter', sans-serif", "label": "Strong Geometric"},
    {"id": "righteous", "name": "Righteous", "family": "Righteous", "category": "Bold Display", "heading": "'Righteous', sans-serif", "body": "'Inter', sans-serif", "label": "Modern Retro"},
    {"id": "teko", "name": "Teko", "family": "Teko", "category": "Bold Display", "heading": "'Teko', sans-serif", "body": "'Inter', sans-serif", "label": "Tall Engineering"},
    {"id": "barlow_cond", "name": "Barlow Condensed", "family": "Barlow Condensed", "category": "Bold Display", "heading": "'Barlow Condensed', sans-serif", "body": "'Inter', sans-serif", "label": "Logistics & Fleet"},
    {"id": "fjalla_one", "name": "Fjalla One", "family": "Fjalla One", "category": "Bold Display", "heading": "'Fjalla One', sans-serif", "body": "'Inter', sans-serif", "label": "Sports & Energy"},
    {"id": "russo_one", "name": "Russo One", "family": "Russo One", "category": "Bold Display", "heading": "'Russo One', sans-serif", "body": "'Inter', sans-serif", "label": "Power & Motors"},
    {"id": "bungee", "name": "Bungee", "family": "Bungee", "category": "Bold Display", "heading": "'Bungee', sans-serif", "body": "'Inter', sans-serif", "label": "Signage Block"},

    # Script & Signature (8)
    {"id": "great_vibes", "name": "Great Vibes", "family": "Great Vibes", "category": "Script & Signature", "heading": "'Great Vibes', cursive", "body": "'Inter', sans-serif", "label": "Calligraphy Luxury"},
    {"id": "pacifico", "name": "Pacifico", "family": "Pacifico", "category": "Script & Signature", "heading": "'Pacifico', cursive", "body": "'Inter', sans-serif", "label": "Artisan Hospitality"},
    {"id": "dancing_script", "name": "Dancing Script", "family": "Dancing Script", "category": "Script & Signature", "heading": "'Dancing Script', cursive", "body": "'Inter', sans-serif", "label": "Boutique & Cafe"},
    {"id": "satisfy", "name": "Satisfy", "family": "Satisfy", "category": "Script & Signature", "heading": "'Satisfy', cursive", "body": "'Inter', sans-serif", "label": "Timeless Brush"},
    {"id": "allura", "name": "Allura", "family": "Allura", "category": "Script & Signature", "heading": "'Allura', cursive", "body": "'Inter', sans-serif", "label": "Formal Script"},
    {"id": "alex_brush", "name": "Alex Brush", "family": "Alex Brush", "category": "Script & Signature", "heading": "'Alex Brush', cursive", "body": "'Inter', sans-serif", "label": "Signature Mark"},
    {"id": "sacramento", "name": "Sacramento", "family": "Sacramento", "category": "Script & Signature", "heading": "'Sacramento', cursive", "body": "'Inter', sans-serif", "label": "Monoline Script"},
    {"id": "kaushan", "name": "Kaushan Script", "family": "Kaushan Script", "category": "Script & Signature", "heading": "'Kaushan Script', cursive", "body": "'Inter', sans-serif", "label": "Expressive Craft"},

    # Monospace & Cyber (6)
    {"id": "jetbrains_mono", "name": "JetBrains Mono", "family": "JetBrains Mono", "category": "Monospace & Code", "heading": "'JetBrains Mono', monospace", "body": "'Inter', sans-serif", "label": "Developer & Cyber"},
    {"id": "fira_code", "name": "Fira Code", "family": "Fira Code", "category": "Monospace & Code", "heading": "'Fira Code', monospace", "body": "'Inter', sans-serif", "label": "Systems & API"},
    {"id": "space_mono", "name": "Space Mono", "family": "Space Mono", "category": "Monospace & Code", "heading": "'Space Mono', monospace", "body": "'Inter', sans-serif", "label": "Editorial Tech"},
    {"id": "ibm_plex_mono", "name": "IBM Plex Mono", "family": "IBM Plex Mono", "category": "Monospace & Code", "heading": "'IBM Plex Mono', monospace", "body": "'Inter', sans-serif", "label": "Enterprise Data"},
    {"id": "source_code_pro", "name": "Source Code Pro", "family": "Source Code Pro", "category": "Monospace & Code", "heading": "'Source Code Pro', monospace", "body": "'Inter', sans-serif", "label": "Clean Terminal"},
    {"id": "share_tech_mono", "name": "Share Tech Mono", "family": "Share Tech Mono", "category": "Monospace & Code", "heading": "'Share Tech Mono', monospace", "body": "'Inter', sans-serif", "label": "Security & Ledger"},
]


def _build_google_fonts_urls() -> list[str]:
    """Split all 60 Google Fonts cleanly into 2 compact Google Fonts v2 CSS2 URLs."""
    chunk_size = 30
    urls: list[str] = []
    for i in range(0, len(FONT_PAIRINGS), chunk_size):
        chunk = FONT_PAIRINGS[i : i + chunk_size]
        parts = []
        for f in chunk:
            fam = f["family"].replace(" ", "+")
            # Request standard + bold weights where supported cleanly (Google Fonts v2 serves nearest available weight)
            if f["category"] in ("Script & Signature",) or f["id"] in (
                "bebas_neue", "anton", "archivo_black", "righteous", "fjalla_one",
                "russo_one", "bungee", "audiowide", "michroma", "prata", "marcellus",
                "dm_serif", "share_tech_mono"
            ):
                parts.append(f"family={fam}")
            else:
                parts.append(f"family={fam}:wght@400;600;700")
        urls.append("https://fonts.googleapis.com/css2?" + "&".join(parts) + "&display=swap")
    return urls


GOOGLE_FONTS_URLS: list[str] = _build_google_fonts_urls()
GOOGLE_FONTS_URL: str = GOOGLE_FONTS_URLS[0]

# 12 Changeable Logo Container Shapes (with auto-fit geometry hints)
LOGO_LAYOUTS: list[dict[str, str]] = [
    {"id": "horizontal", "name": "Horizontal Lockup", "description": "Mark left, wordmark right. Classic corporate."},
    {"id": "stacked", "name": "Stacked", "description": "Mark above the wordmark. Works great for apps & mobile."},
    {"id": "emblem", "name": "Emblem Seal", "description": "Mark centered inside a ring. Executive & official."},
    {"id": "monogram", "name": "Monogram Block", "description": "Initials in a colored block beside the name."},
    {"id": "wordmark", "name": "Wordmark", "description": "Type-only lockup with an accent underscore."},
    {"id": "badge", "name": "Circular Badge", "description": "Icon + curved name. Great for seals & packaging."},
    {"id": "framed", "name": "Framed Lockup", "description": "Boxed card lockup for stationery & signage."},
    {"id": "inline_minimal", "name": "Inline Minimal", "description": "Tiny icon + wordmark in one line. Favicons & nav bars."},
]

LOGO_TEXT_CASES: list[dict[str, str]] = [
    {"id": "upper", "name": "UPPERCASE"},
    {"id": "preserve", "name": "Preserve Case"},
    {"id": "title", "name": "Title Case"},
    {"id": "lower", "name": "lowercase"},
]

LOGO_FILL_STYLES: list[dict[str, str]] = [
    {"id": "flat", "name": "Flat Color"},
    {"id": "gradient", "name": "Brand Gradient (Primary → Secondary)"},
]

LOGO_BG_STYLES: list[dict[str, str]] = [
    {"id": "transparent", "name": "Transparent"},
    {"id": "light", "name": "Light Card"},
    {"id": "dark", "name": "Dark Card"},
    {"id": "brand", "name": "Brand Card (Primary)"},
]

LOGO_SHAPES: list[dict[str, Any]] = [
    {"id": "none", "name": "Open (No Shape)", "mode": "horizontal"},
    {"id": "circle_ring", "name": "Circle Ring", "mode": "circle"},
    {"id": "double_seal", "name": "Double Seal", "mode": "circle"},
    {"id": "circle_solid", "name": "Solid Circle", "mode": "badge"},
    {"id": "shield", "name": "Shield Crest", "mode": "crest"},
    {"id": "hexagon", "name": "Hexagon", "mode": "crest"},
    {"id": "octagon", "name": "Octagon", "mode": "crest"},
    {"id": "diamond", "name": "Diamond", "mode": "crest"},
    {"id": "squircle", "name": "Rounded Box", "mode": "crest"},
    {"id": "pill", "name": "Pill Banner", "mode": "banner"},
    {"id": "arch", "name": "Arch Crest", "mode": "crest"},
    {"id": "ribbon_box", "name": "Executive Frame", "mode": "banner"},
]

INDUSTRIES = [
    "Technology & SaaS",
    "Finance, Banking & SACCO",
    "Legal, Audit & Governance",
    "Engineering & Construction",
    "Healthcare & Life Sciences",
    "Logistics, Fleet & Trade",
    "Consulting & Advisory",
    "Energy & Sustainability",
    "Real Estate & Architecture",
    "Hospitality & Retail",
]

MOCKUP_CATALOG: list[dict[str, str]] = [
    {"id": "business_card", "name": "Executive Business Cards", "category": "Stationery"},
    {"id": "pen", "name": "Engraved Corporate Pen", "category": "Desk & Gifts"},
    {"id": "tshirt", "name": "Branded Polo / T-Shirt", "category": "Apparel"},
    {"id": "cap", "name": "Embroidered Corporate Cap", "category": "Apparel"},
    {"id": "car", "name": "Company Fleet Vehicle Wrap", "category": "Fleet & Mobility"},
    {"id": "billboard", "name": "Highway Outdoor Billboard", "category": "Out-of-Home"},
    {"id": "mug", "name": "Ceramic Executive Mug", "category": "Desk & Gifts"},
    {"id": "tote", "name": "Conference Canvas Tote", "category": "Events"},
    {"id": "office_wall", "name": "3D Reception Wall Signage", "category": "Architecture"},
    {"id": "social_kit", "name": "Mobile App Icon & Social Header", "category": "Digital"},
]

# ---------------------------------------------------------------------------
# 3. Color Conversion Helpers (HEX -> RGB, CMYK)
# ---------------------------------------------------------------------------

def sanitize_hex(color: str, fallback: str = "#002769") -> str:
    c = (color or "").strip()
    if re.fullmatch(r"#[0-9a-fA-F]{6}", c):
        return c.lower()
    if re.fullmatch(r"#[0-9a-fA-F]{3}", c):
        return ("#" + "".join(ch * 2 for ch in c[1:])).lower()
    return fallback


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = sanitize_hex(hex_color).lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def hex_to_cmyk(hex_color: str) -> tuple[int, int, int, int]:
    r, g, b = (v / 255.0 for v in hex_to_rgb(hex_color))
    k = 1.0 - max(r, g, b)
    if k >= 0.999:
        return 0, 0, 0, 100
    c = (1.0 - r - k) / (1.0 - k)
    m = (1.0 - g - k) / (1.0 - k)
    y = (1.0 - b - k) / (1.0 - k)
    return round(c * 100), round(m * 100), round(y * 100), round(k * 100)


def color_spec(name: str, role: str, hex_color: str) -> dict[str, Any]:
    h = sanitize_hex(hex_color)
    r, g, b = hex_to_rgb(h)
    c, m, y, k = hex_to_cmyk(h)
    return {
        "name": name,
        "role": role,
        "hex": h.upper(),
        "rgb": f"rgb({r}, {g}, {b})",
        "cmyk": f"C{c} M{m} Y{y} K{k}",
    }


def _initials(brand_name: str) -> str:
    words = [w for w in re.split(r"[\s\-_&]+", (brand_name or "TS").strip()) if w]
    if len(words) >= 2:
        return (words[0][0] + words[1][0]).upper()
    if words:
        return words[0][:2].upper()
    return "TS"


# ---------------------------------------------------------------------------
# 4. Precision Vector SVG Logo Renderer (4 Production Variants)
# ---------------------------------------------------------------------------

_SAFE_SVG_TAG_RE = re.compile(
    r"<(/?)(path|line|rect|circle|ellipse|polygon|polyline|g)\b([^>]*)>",
    re.IGNORECASE,
)
_SAFE_SVG_ATTR_RE = re.compile(
    r'\b(d|x|y|x1|y1|x2|y2|cx|cy|r|rx|ry|width|height|points|fill|stroke|stroke-width|'
    r'stroke-linecap|stroke-linejoin|stroke-dasharray|fill-opacity|stroke-opacity|opacity|transform)'
    r'="([^"<>]*)"',
    re.IGNORECASE,
)


def sanitize_custom_svg_paths(raw: str | None) -> str:
    """Allow only safe geometric SVG primitives (blocks scripts, events, and URIs)."""
    if not raw or not isinstance(raw, str):
        return ""
    cleaned_parts: list[str] = []
    for m in _SAFE_SVG_TAG_RE.finditer(raw[:32000]):
        slash, tag, attrs_raw = m.group(1), m.group(2).lower(), m.group(3)
        if slash:
            cleaned_parts.append(f"</{tag}>")
            continue
        self_close = attrs_raw.rstrip().endswith("/")
        safe_attrs: list[str] = []
        for am in _SAFE_SVG_ATTR_RE.finditer(attrs_raw):
            k, v = am.group(1).lower(), am.group(2).strip()
            if "javascript:" in v.lower() or "expression(" in v.lower() or "url(" in v.lower():
                continue
            safe_attrs.append(f'{k}="{v}"')
        attr_str = (" " + " ".join(safe_attrs)) if safe_attrs else ""
        cleaned_parts.append(f"<{tag}{attr_str}{'/' if self_close else ''}>")
    return "".join(cleaned_parts)


def resolve_icon_template(icon_id: str, custom_icon_paths: str | None = None) -> str:
    """Resolve an icon's raw 48x48 template paths from custom drawing, flagship, or 5,400+ catalog."""
    if icon_id == "custom_drawn" or (custom_icon_paths and custom_icon_paths.strip()):
        safe = sanitize_custom_svg_paths(custom_icon_paths)
        if safe:
            return safe
    if icon_id in BRAND_ICONS_BY_ID:
        return BRAND_ICONS_BY_ID[icon_id]["paths"]
    cat_icon = get_catalog_icon(icon_id)
    if cat_icon:
        return cat_icon["paths"]
    return BRAND_ICONS[0]["paths"]


def _render_shape_svg(shape_id: str, cx: float, cy: float, w: float, h: float, p: str, s: str, solid: bool = False) -> str:
    """Render any of the 12 changeable logo container shapes cleanly around (cx, cy)."""
    hw, hh = w / 2.0, h / 2.0
    r = min(hw, hh)
    x0, y0 = cx - hw, cy - hh
    if shape_id == "circle_ring":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{p}" stroke-width="5"/>'
    if shape_id == "double_seal":
        return (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{p}" stroke-width="4.5"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 9:.1f}" fill="none" stroke="{s}" stroke-width="1.8" stroke-dasharray="4 3"/>'
        )
    if shape_id == "circle_solid":
        return (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{p}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 8:.1f}" fill="none" stroke="{s}" stroke-width="2"/>'
        )
    if shape_id == "shield":
        return (
            f'<path d="M{cx:.1f} {y0:.1f} L{cx + hw:.1f} {y0 + h * 0.18:.1f} V{y0 + h * 0.56:.1f} '
            f'C{cx + hw:.1f} {y0 + h * 0.82:.1f} {cx + hw * 0.45:.1f} {y0 + h * 0.96:.1f} {cx:.1f} {y0 + h:.1f} '
            f'C{cx - hw * 0.45:.1f} {y0 + h * 0.96:.1f} {cx - hw:.1f} {y0 + h * 0.82:.1f} {cx - hw:.1f} {y0 + h * 0.56:.1f} '
            f'V{y0 + h * 0.18:.1f} Z" fill="none" stroke="{p}" stroke-width="4.5"/>'
            f'<path d="M{cx:.1f} {y0 + 8:.1f} L{cx + hw - 8:.1f} {y0 + h * 0.21:.1f} V{y0 + h * 0.55:.1f} '
            f'C{cx + hw - 8:.1f} {y0 + h * 0.78:.1f} {cx + hw * 0.4:.1f} {y0 + h * 0.91:.1f} {cx:.1f} {y0 + h - 8:.1f} '
            f'C{cx - hw * 0.4:.1f} {y0 + h * 0.91:.1f} {cx - hw + 8:.1f} {y0 + h * 0.78:.1f} {cx - hw + 8:.1f} {y0 + h * 0.55:.1f} '
            f'V{y0 + h * 0.21:.1f} Z" fill="none" stroke="{s}" stroke-width="1.6"/>'
        )
    if shape_id == "hexagon":
        pts = f"{cx:.1f},{y0:.1f} {cx + hw:.1f},{cy - hh * 0.5:.1f} {cx + hw:.1f},{cy + hh * 0.5:.1f} {cx:.1f},{y0 + h:.1f} {cx - hw:.1f},{cy + hh * 0.5:.1f} {cx - hw:.1f},{cy - hh * 0.5:.1f}"
        return f'<polygon points="{pts}" fill="none" stroke="{p}" stroke-width="4.5"/>'
    if shape_id == "octagon":
        dx, dy = w * 0.28, h * 0.28
        pts = f"{x0 + dx:.1f},{y0:.1f} {x0 + w - dx:.1f},{y0:.1f} {x0 + w:.1f},{y0 + dy:.1f} {x0 + w:.1f},{y0 + h - dy:.1f} {x0 + w - dx:.1f},{y0 + h:.1f} {x0 + dx:.1f},{y0 + h:.1f} {x0:.1f},{y0 + h - dy:.1f} {x0:.1f},{y0 + dy:.1f}"
        return f'<polygon points="{pts}" fill="none" stroke="{p}" stroke-width="4.5"/>'
    if shape_id == "diamond":
        pts = f"{cx:.1f},{y0:.1f} {cx + hw:.1f},{cy:.1f} {cx:.1f},{y0 + h:.1f} {cx - hw:.1f},{cy:.1f}"
        return f'<polygon points="{pts}" fill="none" stroke="{p}" stroke-width="4.5"/>'
    if shape_id == "squircle":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="28" fill="none" stroke="{p}" stroke-width="4.5"/>'
            f'<rect x="{x0 + 8:.1f}" y="{y0 + 8:.1f}" width="{w - 16:.1f}" height="{h - 16:.1f}" rx="22" fill="none" stroke="{s}" stroke-width="1.5"/>'
        )
    if shape_id == "pill":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{hh:.1f}" fill="none" stroke="{p}" stroke-width="4.5"/>'
            f'<rect x="{x0 + 7:.1f}" y="{y0 + 7:.1f}" width="{w - 14:.1f}" height="{h - 14:.1f}" rx="{max(4, hh - 7):.1f}" fill="none" stroke="{s}" stroke-width="1.5"/>'
        )
    if shape_id == "arch":
        return (
            f'<path d="M{x0:.1f} {y0 + h:.1f} V{y0 + hw:.1f} A{hw:.1f} {hw:.1f} 0 0 1 {x0 + w:.1f} {y0 + hw:.1f} V{y0 + h:.1f} Z" '
            f'fill="none" stroke="{p}" stroke-width="4.5"/>'
            f'<line x1="{x0 + 16:.1f}" y1="{y0 + h - 8:.1f}" x2="{x0 + w - 16:.1f}" y2="{y0 + h - 8:.1f}" stroke="{s}" stroke-width="3"/>'
        )
    if shape_id == "ribbon_box":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="none" stroke="{p}" stroke-width="4"/>'
            f'<rect x="{x0:.1f}" y="{y0 + h - 10:.1f}" width="{w:.1f}" height="10" fill="{s}"/>'
        )
    return ""


def _apply_text_case(text: str, case_mode: str) -> str:
    """Apply a case transformation. Accepts upper, lower, title, preserve."""
    if not text:
        return text
    mode = (case_mode or "upper").strip().lower()
    if mode == "preserve":
        return text
    if mode == "lower":
        return text.lower()
    if mode == "title":
        return text.title()
    return text.upper()


def render_logo_svg(
    *,
    brand_name: str,
    tagline: str = "",
    icon_id: str = "shield_check",
    custom_icon_paths: str | None = None,
    composition: dict[str, Any] | None = None,
    layout: str = "horizontal",
    primary_color: str = "#002769",
    secondary_color: str = "#02982e",
    dark_color: str = "#0f172a",
    font_heading: str = "'Inter', -apple-system, sans-serif",
    font_tagline: str | None = None,
    font_body: str | None = None,
    letter_spacing: float = 1.5,
    mode: str = "primary",
    text_case: str = "upper",
    fill_style: str = "flat",
    bg_style: str = "transparent",
) -> str:
    """Render a crisp, standalone scalable SVG logo.

    Flexibility additions:
    - ``text_case``: upper | lower | title | preserve
    - ``fill_style``: flat | gradient (icon uses primary→secondary diagonal)
    - ``bg_style``: transparent | light | dark | brand (wraps SVG in a backing rect)
    - ``layout``: horizontal | stacked | emblem | monogram | wordmark | badge | framed | inline_minimal
    """
    name = html.escape((brand_name or "TRUSTSEAL").strip())
    tag = html.escape((tagline or "").strip())
    p = sanitize_hex(primary_color, "#002769")
    s = sanitize_hex(secondary_color, "#02982e")
    d = sanitize_hex(dark_color, "#0f172a")
    ff = html.escape(font_heading or "'Inter', sans-serif", quote=False).replace('"', "'")
    ff_tag = html.escape(font_tagline or font_heading or "'Inter', sans-serif", quote=False).replace('"', "'")
    ff_body = html.escape(font_body or font_heading or "'Inter', sans-serif", quote=False).replace('"', "'")
    # Case + fill-style resolution.
    case = (text_case or "upper").strip().lower()
    use_gradient = (fill_style or "flat").strip().lower() == "gradient" and mode == "primary"
    grad_id = f"bsGrad{abs(hash((p, s))) % 10000}"
    grad_defs = (
        f'<defs><linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{p}"/><stop offset="100%" stop-color="{s}"/>'
        f'</linearGradient></defs>'
    ) if use_gradient else ""

    if mode == "mono_dark":
        icon_p, icon_s, icon_c, txt_main, txt_sub = d, d, "#ffffff", d, d
    elif mode == "mono_light":
        icon_p, icon_s, icon_c, txt_main, txt_sub = "#ffffff", "#ffffff", p, "#ffffff", "rgba(255,255,255,0.82)"
    else:
        icon_p, icon_s, icon_c, txt_main, txt_sub = p, s, "#ffffff", p, "#475569"

    raw_paths = resolve_icon_template(icon_id, custom_icon_paths)
    icon_primary_fill = f"url(#{grad_id})" if use_gradient else icon_p
    mark_inner = (
        raw_paths.replace("{primary}", icon_primary_fill)
        .replace("{secondary}", icon_s)
        .replace("{contrast}", icon_c)
    )

    def _wrap(svg_body: str, w: float, h: float) -> str:
        """Optionally wrap the SVG in a backing surface for ``bg_style``."""
        bs = (bg_style or "transparent").strip().lower()
        if bs == "transparent" or mode == "icon_only":
            return svg_body
        bg_color = "#ffffff"
        if bs == "dark":
            bg_color = d
        elif bs == "brand":
            bg_color = p
        rect = (
            f'<rect x="0" y="0" width="{w:.1f}" height="{h:.1f}" rx="14" fill="{bg_color}"/>'
        )
        # Insert the backing rect right after the opening <svg...> tag.
        return svg_body.replace(">", ">" + rect, 1) if svg_body.startswith("<svg") else svg_body

    title_cased = _apply_text_case(name, case)
    tag_cased = _apply_text_case(tag, case)

    if mode == "icon_only":
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-label="{name} Mark">'
            f'<g transform="translate(12,12) scale(1.5)">{mark_inner}</g>'
            f'</svg>'
        )

    # Interactive Free-Form Composition Mode (when user moved/resized items or chose a custom Shape)
    if composition and isinstance(composition, dict) and composition.get("enabled"):
        cw = float(composition.get("canvas_w") or 600)
        ch = float(composition.get("canvas_h") or 360)
        shape_id = str(composition.get("shape") or "none")
        curved = bool(composition.get("curved_text", False))
        upper = composition.get("uppercase", True)
        title_txt = name.upper() if upper else name
        tag_txt = tag.upper() if upper else tag

        is_solid_badge = shape_id == "circle_solid" and mode == "primary"
        if is_solid_badge:
            mark_inner = raw_paths.replace("{primary}", "#ffffff").replace("{secondary}", s).replace("{contrast}", p)
            txt_main = "#ffffff"
            txt_sub = "rgba(255,255,255,0.84)"

        fr = composition.get("frame") or {"x": cw / 2, "y": ch / 2, "w": 310, "h": 310}
        ic = composition.get("icon") or {"x": cw / 2, "y": ch / 2 - 42, "size": 92, "rotate": 0, "visible": True}
        ti = composition.get("title") or {"x": cw / 2, "y": ch / 2 + 44, "size": 30, "rotate": 0, "anchor": "middle", "visible": True}
        tg = composition.get("tagline") or {"x": cw / 2, "y": ch / 2 + 74, "size": 13, "rotate": 0, "anchor": "middle", "visible": True}

        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cw:.0f} {ch:.0f}" role="img" aria-label="{name}">']
        if shape_id and shape_id != "none":
            parts.append(_render_shape_svg(shape_id, float(fr.get("x", cw / 2)), float(fr.get("y", ch / 2)), float(fr.get("w", 300)), float(fr.get("h", 300)), icon_p, icon_s))
        if ic.get("visible", True):
            ix, iy = float(ic.get("x", cw / 2)), float(ic.get("y", ch / 2))
            isz = max(20.0, float(ic.get("size", 90)))
            irot = float(ic.get("rotate", 0))
            sc = isz / 48.0
            parts.append(
                f'<g transform="translate({ix:.1f},{iy:.1f}) rotate({irot:.1f}) scale({sc:.3f}) translate(-24,-24)">{mark_inner}</g>'
            )
        if curved and shape_id in ("circle_ring", "double_seal", "circle_solid"):
            fx, fy = float(fr.get("x", cw / 2)), float(fr.get("y", ch / 2))
            rr = min(float(fr.get("w", 300)), float(fr.get("h", 300))) / 2.0 - 26.0
            tfs = max(12.0, min(28.0, float(ti.get("size", 22))))
            gfs = max(9.0, min(18.0, float(tg.get("size", 12))))
            parts.append(
                f'<defs>'
                f'<path id="bsTopArc" d="M {fx - rr:.1f} {fy:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {fx + rr:.1f} {fy:.1f}"/>'
                f'<path id="bsBotArc" d="M {fx - rr - 6:.1f} {fy:.1f} A {rr + 6:.1f} {rr + 6:.1f} 0 0 0 {fx + rr + 6:.1f} {fy:.1f}"/>'
                f'</defs>'
            )
            if ti.get("visible", True):
                parts.append(
                    f'<text font-family="{ff}" font-size="{tfs:.1f}" font-weight="800" letter-spacing="{float(letter_spacing):.1f}" fill="{txt_main}">'
                    f'<textPath href="#bsTopArc" startOffset="50%" text-anchor="middle">{title_txt}</textPath></text>'
                )
            if tag_txt and tg.get("visible", True):
                parts.append(
                    f'<text font-family="{ff_tag}" font-size="{gfs:.1f}" font-weight="600" letter-spacing="2.2" fill="{txt_sub}">'
                    f'<textPath href="#bsBotArc" startOffset="50%" text-anchor="middle">{tag_txt}</textPath></text>'
                )
        else:
            if ti.get("visible", True):
                tx, ty = float(ti.get("x", cw / 2)), float(ti.get("y", ch / 2 + 44))
                tfs = max(12.0, float(ti.get("size", 30)))
                trot = float(ti.get("rotate", 0))
                tanc = ti.get("anchor") or "middle"
                tcol = sanitize_hex(ti.get("color") or "", txt_main) if (mode == "primary" and ti.get("color")) else txt_main
                parts.append(
                    f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{tanc}" transform="rotate({trot:.1f} {tx:.1f} {ty:.1f})" '
                    f'font-family="{ff}" font-size="{tfs:.1f}" font-weight="800" letter-spacing="{float(letter_spacing):.1f}" fill="{tcol}">{title_txt}</text>'
                )
            if tag_txt and tg.get("visible", True):
                gx, gy = float(tg.get("x", cw / 2)), float(tg.get("y", ch / 2 + 74))
                gfs = max(9.0, float(tg.get("size", 13)))
                grot = float(tg.get("rotate", 0))
                ganc = tg.get("anchor") or "middle"
                gcol = sanitize_hex(tg.get("color") or "", txt_sub) if (mode == "primary" and tg.get("color")) else txt_sub
                parts.append(
                    f'<text x="{gx:.1f}" y="{gy:.1f}" text-anchor="{ganc}" transform="rotate({grot:.1f} {gx:.1f} {gy:.1f})" '
                    f'font-family="{ff_tag}" font-size="{gfs:.1f}" font-weight="600" letter-spacing="2.2" fill="{gcol}">{tag_txt}</text>'
                )
        parts.append("</svg>")
        return "".join(parts)

    ls = f"{float(letter_spacing):.1f}"
    name_len = max(len(brand_name or "TRUSTSEAL"), 4)
    if name_len <= 12:
        title_fs = 34
    elif name_len <= 17:
        title_fs = 26
    elif name_len <= 22:
        title_fs = 21
    else:
        title_fs = 17

    if layout == "stacked":
        return _wrap(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 220" role="img" aria-label="{name}">'
            + grad_defs
            + f'<g transform="translate(168,22) scale(1.75)">{mark_inner}</g>'
            + f'<text x="210" y="152" text-anchor="middle" font-family="{ff}" font-size="{title_fs}" font-weight="800" letter-spacing="{ls}" fill="{txt_main}">{title_cased}</text>'
            + (f'<text x="210" y="182" text-anchor="middle" font-family="{ff_tag}" font-size="13" font-weight="600" letter-spacing="2.4" fill="{txt_sub}">{tag_cased}</text>' if tag else "")
            + '</svg>',
            420, 220,
        )

    if layout == "emblem":
        return _wrap(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320" role="img" aria-label="{name}">'
            + grad_defs
            + f'<circle cx="160" cy="160" r="144" fill="none" stroke="{icon_p}" stroke-width="5"/>'
            + f'<circle cx="160" cy="160" r="133" fill="none" stroke="{icon_s}" stroke-width="1.8" stroke-dasharray="4 4"/>'
            + f'<g transform="translate(118,52) scale(1.75)">{mark_inner}</g>'
            + f'<text x="160" y="182" text-anchor="middle" font-family="{ff}" font-size="{min(title_fs, 26)}" font-weight="800" letter-spacing="{ls}" fill="{txt_main}">{title_cased}</text>'
            + (f'<text x="160" y="210" text-anchor="middle" font-family="{ff_tag}" font-size="11.5" font-weight="600" letter-spacing="2.2" fill="{txt_sub}">{tag_cased}</text>' if tag else "")
            + f'<line x1="108" y1="232" x2="212" y2="232" stroke="{icon_s}" stroke-width="2.5"/>'
            + '</svg>',
            320, 320,
        )

    if layout == "monogram":
        init = html.escape(_initials(brand_name))
        return _wrap(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 130" role="img" aria-label="{name}">'
            + grad_defs
            + f'<rect x="18" y="18" width="94" height="94" rx="12" fill="{icon_primary_fill}"/>'
            + f'<rect x="18" y="102" width="94" height="10" rx="2" fill="{icon_s}"/>'
            + f'<text x="65" y="76" text-anchor="middle" font-family="{ff}" font-size="40" font-weight="800" letter-spacing="2" fill="{icon_c}">{init}</text>'
            + f'<text x="134" y="{66 if tag else 76}" font-family="{ff}" font-size="{title_fs}" font-weight="800" letter-spacing="{ls}" fill="{txt_main}">{title_cased}</text>'
            + (f'<text x="135" y="92" font-family="{ff_tag}" font-size="12.5" font-weight="600" letter-spacing="2.2" fill="{txt_sub}">{tag_cased}</text>' if tag else "")
            + '</svg>',
            460, 130,
        )

    if layout == "wordmark":
        return _wrap(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 124" role="img" aria-label="{name}">'
            + grad_defs
            + f'<text x="240" y="{64 if tag else 74}" text-anchor="middle" font-family="{ff}" font-size="{title_fs + 6}" font-weight="800" letter-spacing="{float(letter_spacing) + 1.5:.1f}" fill="{txt_main}">{title_cased}</text>'
            + f'<rect x="176" y="{76 if tag else 88}" width="128" height="3.5" fill="{icon_s}"/>'
            + (f'<text x="240" y="102" text-anchor="middle" font-family="{ff_tag}" font-size="12.5" font-weight="600" letter-spacing="2.8" fill="{txt_sub}">{tag_cased}</text>' if tag else "")
            + '</svg>',
            480, 124,
        )

    if layout == "badge":
        # Circular seal with icon on top, name curved below, tagline on bottom arc.
        return _wrap(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320" role="img" aria-label="{name}">'
            + grad_defs
            + f'<defs>'
            + f'<path id="bsBadgeTop" d="M 50 160 A 110 110 0 0 1 270 160"/>'
            + f'<path id="bsBadgeBot" d="M 54 170 A 106 106 0 0 0 266 170"/>'
            + f'</defs>'
            + f'<circle cx="160" cy="160" r="140" fill="{icon_primary_fill}"/>'
            + f'<circle cx="160" cy="160" r="128" fill="none" stroke="#ffffff" stroke-width="2" stroke-opacity="0.65"/>'
            + f'<g transform="translate(130,78) scale(1.4)">'
            + mark_inner.replace("{contrast}", "#ffffff").replace(icon_primary_fill, "#ffffff").replace(icon_s, "#ffffff")
            + f'</g>'
            + f'<text font-family="{ff}" font-size="20" font-weight="800" letter-spacing="{max(float(letter_spacing), 2.5):.1f}" fill="#ffffff">'
            + f'<textPath href="#bsBadgeTop" startOffset="50%" text-anchor="middle">{title_cased}</textPath></text>'
            + (
                f'<text font-family="{ff_tag}" font-size="11" font-weight="600" letter-spacing="2.4" fill="rgba(255,255,255,0.85)">'
                f'<textPath href="#bsBadgeBot" startOffset="50%" text-anchor="middle">{tag_cased}</textPath></text>'
                if tag else ""
            )
            + '</svg>',
            320, 320,
        )

    if layout == "framed":
        return _wrap(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 180" role="img" aria-label="{name}">'
            + grad_defs
            + f'<rect x="8" y="8" width="524" height="164" rx="10" fill="none" stroke="{icon_p}" stroke-width="3"/>'
            + f'<rect x="18" y="18" width="504" height="144" rx="6" fill="none" stroke="{icon_s}" stroke-width="1.2" stroke-dasharray="4 3"/>'
            + f'<g transform="translate(40,44) scale(2)">{mark_inner}</g>'
            + f'<text x="160" y="{98 if tag else 110}" font-family="{ff}" font-size="{title_fs + 2}" font-weight="800" letter-spacing="{ls}" fill="{txt_main}">{title_cased}</text>'
            + (f'<text x="161" y="128" font-family="{ff_tag}" font-size="12.5" font-weight="600" letter-spacing="2.3" fill="{txt_sub}">{tag_cased}</text>' if tag else "")
            + f'<line x1="160" y1="{114 if tag else 122}" x2="300" y2="{114 if tag else 122}" stroke="{icon_s}" stroke-width="2"/>'
            + '</svg>',
            540, 180,
        )

    if layout == "inline_minimal":
        # Ultra-minimal inline: tiny mark + wordmark on one baseline. Great for favicons & nav bars.
        return _wrap(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 96" role="img" aria-label="{name}">'
            + grad_defs
            + f'<g transform="translate(16,20) scale(1.15)">{mark_inner}</g>'
            + f'<text x="82" y="{54 if tag else 60}" font-family="{ff}" font-size="{title_fs + 4}" font-weight="700" letter-spacing="{ls}" fill="{txt_main}">{title_cased}</text>'
            + (f'<text x="83" y="78" font-family="{ff_tag}" font-size="11.5" font-weight="500" letter-spacing="2.0" fill="{txt_sub}">{tag_cased}</text>' if tag else "")
            + '</svg>',
            520, 96,
        )

    # Default: horizontal corporate lockup
    return _wrap(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 120" role="img" aria-label="{name}">'
        + grad_defs
        + f'<g transform="translate(18,16) scale(1.85)">{mark_inner}</g>'
        + f'<text x="122" y="{62 if tag else 72}" font-family="{ff}" font-size="{title_fs}" font-weight="800" letter-spacing="{ls}" fill="{txt_main}">{title_cased}</text>'
        + (f'<text x="123" y="88" font-family="{ff_tag}" font-size="12.5" font-weight="600" letter-spacing="2.3" fill="{txt_sub}">{tag_cased}</text>' if tag else "")
        + '</svg>',
        540, 120,
    )


def render_logo_variants(params: dict[str, Any]) -> dict[str, str]:
    common = dict(
        brand_name=params.get("brand_name") or "TRUSTSEAL",
        tagline=params.get("tagline") or "",
        icon_id=params.get("icon_id") or "shield_check",
        custom_icon_paths=params.get("custom_icon_paths") or "",
        composition=params.get("composition") if isinstance(params.get("composition"), dict) else None,
        layout=params.get("logo_layout") or "horizontal",
        primary_color=params.get("primary_color") or "#002769",
        secondary_color=params.get("secondary_color") or "#02982e",
        dark_color=params.get("dark_color") or "#0f172a",
        font_heading=params.get("font_heading") or "'Inter', -apple-system, sans-serif",
        font_tagline=params.get("font_tagline") or params.get("font_heading") or "'Inter', -apple-system, sans-serif",
        font_body=params.get("font_body") or "'Inter', -apple-system, sans-serif",
        letter_spacing=float(params.get("letter_spacing", 1.5)),
        text_case=params.get("text_case") or "upper",
        fill_style=params.get("fill_style") or "flat",
        bg_style=params.get("bg_style") or "transparent",
    )
    return {
        "primary_svg": render_logo_svg(**common, mode="primary"),
        "mono_dark_svg": render_logo_svg(**common, mode="mono_dark"),
        "mono_light_svg": render_logo_svg(**common, mode="mono_light"),
        "icon_only_svg": render_logo_svg(**common, mode="icon_only"),
    }


# ---------------------------------------------------------------------------
# PNG rasterization — renders any brand SVG to a PNG at an arbitrary square size.
# Used by the raster export endpoint so teams can grab favicons, app icons,
# social OG images, etc. without needing a design tool.
# ---------------------------------------------------------------------------

LOGO_RASTER_SIZES: list[int] = [32, 64, 128, 256, 512, 1024, 2048]


def render_logo_png(svg: str, size: int = 512) -> bytes:
    """Rasterize an SVG string to a square-ish PNG at ``size`` pixels per long edge.

    Tries ``cairosvg`` first (if installed), then falls back to
    ``svglib + reportlab.renderPM``. Raises ``RuntimeError`` with
    ``code='rasterize_unavailable'`` if no backend can render.
    """
    import io
    size = max(16, min(4096, int(size or 512)))
    data = (svg or "").encode("utf-8")
    # 1) cairosvg (fast, high quality) if the environment has it + libcairo.
    try:
        import cairosvg  # type: ignore

        return cairosvg.svg2png(bytestring=data, output_width=size)
    except Exception:
        pass
    # 2) svglib + reportlab renderPM (pure-Python when the _rl_renderPM wheel
    #    is present on the host). May be missing on minimal installs.
    try:
        from svglib.svglib import svg2rlg
        from reportlab.graphics import renderPM

        drawing = svg2rlg(io.BytesIO(data))
        if drawing is None:
            raise ValueError("invalid_svg")
        long_edge = max(drawing.width or 1, drawing.height or 1)
        scale = size / float(long_edge)
        drawing.scale(scale, scale)
        drawing.width = (drawing.width or 1) * scale
        drawing.height = (drawing.height or 1) * scale
        buf = io.BytesIO()
        renderPM.drawToFile(drawing, buf, fmt="PNG", dpi=96)
        return buf.getvalue()
    except Exception as exc:
        err = RuntimeError(
            "PNG rasterization requires cairosvg OR svglib+reportlab (with "
            "_rl_renderPM). Install either to enable PNG exports."
        )
        err.code = "rasterize_unavailable"  # type: ignore[attr-defined]
        err.__cause__ = exc
        raise err


# ---------------------------------------------------------------------------
# 5. Smashing-Logo-Style Multi-Concept Generator (12 Distinct Concepts)
# ---------------------------------------------------------------------------

def generate_logo_concepts(
    *,
    brand_name: str,
    tagline: str = "",
    industry: str = "Technology & SaaS",
    archetype: str = "modern_corporate",
    count: int = 12,
) -> list[dict[str, Any]]:
    """Generate 12 distinct, high-craft brand concepts ready for instant customization."""
    seed = int(hashlib.sha256(f"{brand_name}|{industry}|{archetype}".encode("utf-8")).hexdigest()[:8], 16)
    layouts = [
        "horizontal", "stacked", "monogram", "emblem", "wordmark",
        "badge", "framed", "inline_minimal", "horizontal", "stacked",
    ]
    fill_styles = ["flat", "flat", "gradient"]
    text_cases = ["upper", "upper", "title"]

    # Prioritize icons aligned with industry first, then diversify across geometric marks
    ind_low = (industry or "").lower()
    preferred: list[str] = []
    if "finance" in ind_low or "bank" in ind_low or "sacco" in ind_low:
        preferred = ["shield_check", "pillar_monolith", "apex_peak", "crown_crest", "key_vault", "monogram_frame"]
    elif "legal" in ind_low or "audit" in ind_low or "gov" in ind_low:
        preferred = ["scales_justice", "shield_check", "crown_crest", "feather_quill", "pillar_monolith", "monogram_frame"]
    elif "health" in ind_low or "life" in ind_low:
        preferred = ["helix_dna", "leaf_sprout", "shield_check", "orbit_ring", "wave_flow", "sunburst_horizon"]
    elif "energy" in ind_low or "sustain" in ind_low:
        preferred = ["leaf_sprout", "flame_spark", "bolt_pulse", "sunburst_horizon", "globe_meridian", "prism_hex"]
    elif "logistics" in ind_low or "fleet" in ind_low or "trade" in ind_low:
        preferred = ["globe_meridian", "wave_flow", "anchor_marine", "compass_star", "bridge_arch", "bolt_pulse"]
    elif "engineer" in ind_low or "construct" in ind_low or "real estate" in ind_low:
        preferred = ["bridge_arch", "pillar_monolith", "cube_iso", "apex_peak", "prism_hex", "monogram_frame"]
    else:
        preferred = ["shield_check", "prism_hex", "cube_iso", "circuit_node", "infinity_arc", "orbit_ring"]

    all_icon_ids = preferred + [i["id"] for i in BRAND_ICONS if i["id"] not in preferred]

    concepts: list[dict[str, Any]] = []
    for idx in range(min(max(count, 1), 24)):
        pal = BRAND_PALETTES[(idx + (seed % 3)) % len(BRAND_PALETTES)]
        icon_id = all_icon_ids[idx % len(all_icon_ids)]
        font = FONT_PAIRINGS[(idx + (seed % 2)) % len(FONT_PAIRINGS)]
        layout = layouts[idx % len(layouts)]
        fill_style = fill_styles[idx % len(fill_styles)]
        text_case = text_cases[(idx + (seed % 2)) % len(text_cases)]
        ls = 2.0 if layout in ("wordmark", "stacked", "badge") else 1.4
        params = {
            "brand_name": brand_name,
            "tagline": tagline,
            "industry": industry,
            "archetype": archetype,
            "icon_id": icon_id,
            "logo_layout": layout,
            "font_heading": font["heading"],
            "font_body": font["body"],
            "letter_spacing": ls,
            "text_case": text_case,
            "fill_style": fill_style,
            "primary_color": pal["primary"],
            "secondary_color": pal["secondary"],
            "accent_color": pal["accent"],
            "dark_color": pal["dark"],
            "light_color": pal["light"],
        }
        svgs = render_logo_variants(params)
        suffix = " · Gradient" if fill_style == "gradient" else ""
        concepts.append({
            "concept_index": idx + 1,
            "concept_label": f"{pal['name']} · {layout.replace('_', ' ').title()}{suffix}",
            "palette_name": pal["name"],
            "font_name": font["name"],
            **params,
            **svgs,
        })
    return concepts


# ---------------------------------------------------------------------------
# 6. Complete Brand Guidelines Book Generator
# ---------------------------------------------------------------------------

def build_brand_guidelines(params: dict[str, Any]) -> dict[str, Any]:
    brand = (params.get("brand_name") or "TRUSTSEAL").strip()
    tagline = (params.get("tagline") or "Verified Integrity").strip()
    industry = (params.get("industry") or "Enterprise").strip()
    p = sanitize_hex(params.get("primary_color") or "#002769")
    s = sanitize_hex(params.get("secondary_color") or "#02982e")
    a = sanitize_hex(params.get("accent_color") or "#1d4ed8")
    d = sanitize_hex(params.get("dark_color") or "#0f172a")
    l = sanitize_hex(params.get("light_color") or "#f4f7fc")
    fh = params.get("font_heading") or "Inter"
    fb = params.get("font_body") or "Inter"

    return {
        "brand_name": brand,
        "tagline": tagline,
        "industry": industry,
        "version": "1.0",
        "colors": [
            color_spec("Primary Brand", "Headers, primary logos, key actions, vehicle & signage base", p),
            color_spec("Secondary / Signal", "Accents, verification indicators, embroidery highlights", s),
            color_spec("Supporting Accent", "Interactive highlights, secondary charts & digital links", a),
            color_spec("Executive Ink", "Primary typography, monochrome print & dark apparel", d),
            color_spec("Architectural Surface", "Clean canvas backgrounds, KPI strips & stationery tints", l),
        ],
        "typography": {
            "heading_font": fh,
            "body_font": fb,
            "scale": [
                {"role": "Display / Billboard", "size": "48–64px", "weight": "700–800", "tracking": "-0.03em"},
                {"role": "Section Heading", "size": "24–32px", "weight": "700", "tracking": "-0.02em"},
                {"role": "Subheading / Card", "size": "16–18px", "weight": "600", "tracking": "-0.01em"},
                {"role": "Body Copy", "size": "14–16px", "weight": "400", "tracking": "0em"},
                {"role": "Caption / Code", "size": "12–13px", "weight": "600", "tracking": "0.05em"},
            ],
        },
        "clear_space": {
            "rule": "Maintain a minimum clear space equal to 1× the height of the primary mark icon around all four edges of the logo.",
            "min_digital_px": 120,
            "min_print_mm": 24,
            "min_icon_px": 24,
        },
        "dos": [
            "Use the official full-color vector SVG on crisp white or light architectural surfaces.",
            "Use the Reversed White lockup on Deep Brand Navy, dark charcoal apparel, and night-lit signage.",
            "Use the Square Icon Mark for mobile app icons, favicons, embroidered caps, and pen clips.",
            "Preserve original proportions and official HEX/CMYK color formulas across all print vendors.",
        ],
        "donts": [
            "Do not stretch, skew, rotate, or alter the aspect ratio of the brand mark or wordmark.",
            "Do not apply drop shadows, neon glows, or unapproved gradients over the official logo.",
            "Do not place the dark primary lockup over busy photography without a solid contrast backing.",
            "Do not substitute unapproved display fonts or alter letter-spacing outside the brand book.",
        ],
    }
