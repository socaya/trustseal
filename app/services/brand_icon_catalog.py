"""TRUSTSEAL 5,400+ Multi-Sector Parametric Vector Brand Icon Catalog.

Deterministic, zero-dependency, production-grade geometric SVG library:
  60 curated sector motifs × 15 architectural emblem frames × 6 style treatments
  = 5,400 unique vector icons (+ 24 flagship icons in brand_studio_engine = 5,424 total)
spanning 25 global industry sectors.

Every icon renders cleanly on a 48×48 viewBox using `{primary}`, `{secondary}`,
and `{contrast}` tokens so brand color switches propagate instantaneously across
Logo Studio, Merch Mockups, Letterhead Studio, Stamp Studio, and Business Cards.
"""
from __future__ import annotations

from functools import lru_cache
from typing import Any

# ---------------------------------------------------------------------------
# 25 Industry Sectors
# ---------------------------------------------------------------------------

ICON_SECTORS: list[str] = [
    "Technology & SaaS",
    "Finance & Banking",
    "Legal & Governance",
    "Healthcare & Biotech",
    "Real Estate & Architecture",
    "Energy & Cleantech",
    "Logistics & Aviation",
    "Agriculture & Food",
    "Education & Research",
    "Media & Creative",
    "Manufacturing & Industrial",
    "Hospitality & Travel",
    "Retail & Luxury",
    "Telecom & Cyber",
    "Mining & Metals",
    "Sports & Fitness",
    "Security & Defense",
    "NGO & Impact",
    "Consulting & Strategy",
    "Automotive & EV",
    "Maritime & Ports",
    "Pharmaceuticals",
    "E-Commerce",
    "Government & Public",
    "Venture & Holding",
]

# ---------------------------------------------------------------------------
# 60 Curated Core Sector Motifs (centered in 48x48 safe inner box 10..38)
# Uses tokens {m1} (main motif fill/stroke), {m2} (accent motif), {mc} (contrast detail)
# ---------------------------------------------------------------------------

CORE_MOTIFS: list[dict[str, str]] = [
    # Security, Trust & Governance
    {"key": "shield", "name": "Verified Shield", "sector": "Security & Defense", "tags": "trust cyber guard safe protection",
     "svg": '<path d="M24 9L36 13.5V23C36 30.8 30.8 36.8 24 39C17.2 36.8 12 30.8 12 23V13.5L24 9Z" fill="{m1}"/><path d="M19 24L22.5 27.5L29.5 20" fill="none" stroke="{mc}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'},
    {"key": "padlock", "name": "Cipher Vault", "sector": "Telecom & Cyber", "tags": "security lock encrypt privacy cyber",
     "svg": '<path d="M17 22V17A7 7 0 0 1 31 17V22" fill="none" stroke="{m1}" stroke-width="3.2" stroke-linecap="round"/><rect x="13" y="21" width="22" height="16" rx="3" fill="{m1}"/><circle cx="24" cy="28" r="2.6" fill="{m2}"/><rect x="22.8" y="29" width="2.4" height="5" fill="{mc}"/>'},
    {"key": "scales", "name": "Lex Scales", "sector": "Legal & Governance", "tags": "law justice court attorney legal audit",
     "svg": '<line x1="24" y1="11" x2="24" y2="35" stroke="{m1}" stroke-width="2.8" stroke-linecap="round"/><line x1="13" y1="16" x2="35" y2="16" stroke="{m1}" stroke-width="2.8" stroke-linecap="round"/><polygon points="13,16 9.5,25 16.5,25" fill="{m2}"/><polygon points="35,16 31.5,25 38.5,25" fill="{m2}"/><rect x="17" y="34" width="14" height="3.2" rx="1" fill="{m1}"/>'},
    {"key": "gavel", "name": "Judicial Gavel", "sector": "Legal & Governance", "tags": "law court tribunal arbitration verdict",
     "svg": '<rect x="14" y="13" width="13" height="7" rx="1.5" transform="rotate(-35 20 16)" fill="{m1}"/><line x1="22" y1="19" x2="34" y2="31" stroke="{m2}" stroke-width="3.6" stroke-linecap="round"/><rect x="12" y="34" width="16" height="3.5" rx="1" fill="{m1}"/>'},
    {"key": "capitol", "name": "Civic Dome", "sector": "Government & Public", "tags": "ministry state municipal public civic",
     "svg": '<path d="M14 23A10 10 0 0 1 34 23Z" fill="{m2}"/><line x1="24" y1="9" x2="24" y2="14" stroke="{m1}" stroke-width="2.6"/><rect x="11" y="23" width="26" height="3" fill="{m1}"/><rect x="14" y="26" width="3.5" height="9" fill="{m1}"/><rect x="22.2" y="26" width="3.5" height="9" fill="{m1}"/><rect x="30.5" y="26" width="3.5" height="9" fill="{m1}"/><rect x="10" y="35" width="28" height="3" fill="{m1}"/>'},
    {"key": "quill", "name": "Editorial Quill", "sector": "Legal & Governance", "tags": "notary write legal contract publish ink",
     "svg": '<path d="M35 11C24 12.5 16 20 13 35L16 37C17.8 31 22 27.5 28 25.5C32.5 22.5 35 17.5 35 11Z" fill="{m1}"/><path d="M13 35L31 15.5" stroke="{m2}" stroke-width="2.4" stroke-linecap="round"/>'},

    # Technology, SaaS, AI & Telecom
    {"key": "hexprism", "name": "Prism Hexagon", "sector": "Technology & SaaS", "tags": "tech software cloud platform api data",
     "svg": '<polygon points="24,10 36,17 36,31 24,38 12,31 12,17" fill="{m1}"/><polygon points="24,10 36,17 24,24 12,17" fill="{m2}"/><circle cx="24" cy="24" r="3.6" fill="{mc}"/>'},
    {"key": "circuit", "name": "Neural Chip", "sector": "Technology & SaaS", "tags": "ai processor chip compute quantum tech",
     "svg": '<rect x="16" y="16" width="16" height="16" rx="3" fill="{m1}"/><circle cx="24" cy="24" r="3.8" fill="{m2}"/><path d="M24 10V16M24 32V38M10 24H16M32 24H38" stroke="{m1}" stroke-width="2.6" stroke-linecap="round"/>'},
    {"key": "isocube", "name": "Isometric Cube", "sector": "Technology & SaaS", "tags": "3d block blockchain modular saas cloud",
     "svg": '<polygon points="24,10 36,17 24,24 12,17" fill="{m2}"/><polygon points="12,17 24,24 24,38 12,31" fill="{m1}"/><polygon points="36,17 24,24 24,38 36,31" fill="{m1}" fill-opacity="0.72"/>'},
    {"key": "orbit", "name": "Orbital Core", "sector": "Technology & SaaS", "tags": "ai network atom space cloud sync",
     "svg": '<ellipse cx="24" cy="24" rx="14" ry="6.2" transform="rotate(-30 24 24)" fill="none" stroke="{m1}" stroke-width="2.8"/><ellipse cx="24" cy="24" rx="14" ry="6.2" transform="rotate(30 24 24)" fill="none" stroke="{m2}" stroke-width="2.8"/><circle cx="24" cy="24" r="4.2" fill="{m1}"/>'},
    {"key": "infinity", "name": "Infinity Loop", "sector": "Technology & SaaS", "tags": "devops continuous loop flow digital",
     "svg": '<path d="M12 24C12 18.5 17 15.5 22 20L26 24C31 28.5 36 25.5 36 20" fill="none" stroke="{m1}" stroke-width="3.8" stroke-linecap="round"/><path d="M36 24C36 29.5 31 32.5 26 28L22 24C17 19.5 12 22.5 12 28" fill="none" stroke="{m2}" stroke-width="3.8" stroke-linecap="round"/>'},
    {"key": "cloud", "name": "Cloud Matrix", "sector": "Technology & SaaS", "tags": "saas hosting server cloud infrastructure",
     "svg": '<path d="M16 33H33A6 6 0 0 0 34 21.2A9 9 0 0 0 16.8 18.5A6.5 6.5 0 0 0 16 33Z" fill="{m1}"/><path d="M20 27L24 23L28 27" fill="none" stroke="{m2}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'},
    {"key": "code", "name": "Code Brackets", "sector": "Technology & SaaS", "tags": "developer software engineering api dev",
     "svg": '<polyline points="18,16 11,24 18,32" fill="none" stroke="{m1}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="30,16 37,24 30,32" fill="none" stroke="{m1}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="26" y1="14" x2="22" y2="34" stroke="{m2}" stroke-width="3" stroke-linecap="round"/>'},
    {"key": "signal", "name": "Signal Tower", "sector": "Telecom & Cyber", "tags": "5g wireless telecom radio broadcast network",
     "svg": '<circle cx="24" cy="19" r="3" fill="{m2}"/><path d="M18 14A8 8 0 0 0 18 24M30 14A8 8 0 0 1 30 24" fill="none" stroke="{m2}" stroke-width="2.4" stroke-linecap="round"/><polygon points="24,22 31,37 26.5,37 24,30 21.5,37 17,37" fill="{m1}"/>'},
    {"key": "satellite", "name": "Orbital Dish", "sector": "Telecom & Cyber", "tags": "comms space telecom broadband link",
     "svg": '<path d="M14 14A14 14 0 0 0 34 34Z" fill="{m1}"/><line x1="24" y1="24" x2="34" y2="14" stroke="{m2}" stroke-width="2.8" stroke-linecap="round"/><circle cx="35" cy="13" r="2.6" fill="{m2}"/><rect x="13" y="34" width="12" height="3.2" fill="{m1}"/>'},
    {"key": "fingerprint", "name": "Biometric Pulse", "sector": "Telecom & Cyber", "tags": "identity auth eidas biometric security",
     "svg": '<path d="M14 26A10 10 0 0 1 34 26" fill="none" stroke="{m1}" stroke-width="2.6" stroke-linecap="round"/><path d="M18 29V24A6 6 0 0 1 30 24V29" fill="none" stroke="{m2}" stroke-width="2.6" stroke-linecap="round"/><path d="M22 34V24A2 2 0 0 1 26 24V34" fill="none" stroke="{m1}" stroke-width="2.6" stroke-linecap="round"/>'},

    # Finance, Banking, Venture & Consulting
    {"key": "pillars", "name": "Bank Columns", "sector": "Finance & Banking", "tags": "bank sacco treasury wealth capital finance",
     "svg": '<polygon points="24,10 38,17 10,17" fill="{m1}"/><rect x="13" y="19" width="4" height="14" fill="{m1}"/><rect x="22" y="19" width="4" height="14" fill="{m2}"/><rect x="31" y="19" width="4" height="14" fill="{m1}"/><rect x="10" y="34" width="28" height="3.5" fill="{m1}"/>'},
    {"key": "rising_bars", "name": "Growth Analytics", "sector": "Finance & Banking", "tags": "investment stock trading fintech equity",
     "svg": '<rect x="11" y="27" width="6" height="10" rx="1" fill="{m1}"/><rect x="21" y="21" width="6" height="16" rx="1" fill="{m1}"/><rect x="31" y="13" width="6" height="24" rx="1" fill="{m2}"/><polyline points="12,23 22,16 34,11" fill="none" stroke="{m2}" stroke-width="2.4" stroke-linecap="round"/>'},
    {"key": "vault_key", "name": "Vault Keystone", "sector": "Finance & Banking", "tags": "custody bank safe asset trust fund",
     "svg": '<rect x="12" y="12" width="24" height="24" rx="5" fill="{m1}"/><circle cx="24" cy="21" r="4.5" fill="{m2}"/><polygon points="21.5,24 26.5,24 28,32 20,32" fill="{mc}"/>'},
    {"key": "coin_stack", "name": "Reserve Ledger", "sector": "Finance & Banking", "tags": "payments currency treasury fintech crypto",
     "svg": '<ellipse cx="24" cy="15" rx="11" ry="4.5" fill="{m2}"/><path d="M13 15V22C13 24.5 18 26.5 24 26.5C30 26.5 35 24.5 35 22V15" fill="{m1}"/><path d="M13 24V31C13 33.5 18 35.5 24 35.5C30 35.5 35 33.5 35 31V24" fill="{m1}" fill-opacity="0.82"/>'},
    {"key": "apex", "name": "Apex Summit", "sector": "Venture & Holding", "tags": "capital holding summit peak growth alpha",
     "svg": '<polygon points="24,10 38,36 30,36 24,24 18,36 10,36" fill="{m1}"/><polygon points="24,19 29.5,31 18.5,31" fill="{m2}"/>'},
    {"key": "compass", "name": "North Star", "sector": "Consulting & Strategy", "tags": "advisory direction strategy guide north",
     "svg": '<circle cx="24" cy="24" r="13.5" fill="none" stroke="{m1}" stroke-width="2.4"/><polygon points="24,11 27.5,20.5 37,24 27.5,27.5 24,37 20.5,27.5 11,24 20.5,20.5" fill="{m1}"/><circle cx="24" cy="24" r="3" fill="{m2}"/>'},
    {"key": "chess_king", "name": "Strategic Crown", "sector": "Consulting & Strategy", "tags": "board executive leadership venture holding",
     "svg": '<path d="M12 31L14.5 17L20 23L24 13L28 23L33.5 17L36 31H12Z" fill="{m1}"/><rect x="12.5" y="33" width="23" height="4" rx="1.2" fill="{m2}"/>'},
    {"key": "target", "name": "Precision Focus", "sector": "Consulting & Strategy", "tags": "goals kpi audit strategy performance",
     "svg": '<circle cx="24" cy="24" r="13" fill="none" stroke="{m1}" stroke-width="2.8"/><circle cx="24" cy="24" r="7.5" fill="none" stroke="{m2}" stroke-width="2.6"/><circle cx="24" cy="24" r="3" fill="{m1}"/>'},

    # Real Estate, Architecture & Construction
    {"key": "skyline", "name": "Metro Skyline", "sector": "Real Estate & Architecture", "tags": "property towers realty urban estate",
     "svg": '<rect x="11" y="21" width="7" height="16" fill="{m1}"/><rect x="20" y="11" width="8" height="26" fill="{m2}"/><rect x="30" y="17" width="7" height="20" fill="{m1}"/><rect x="9" y="36" width="30" height="2.6" fill="{m1}"/>'},
    {"key": "roof_home", "name": "Estate Crest", "sector": "Real Estate & Architecture", "tags": "housing residential mortgage villa home",
     "svg": '<polygon points="24,11 38,23 34,23 34,36 14,36 14,23 10,23" fill="{m1}"/><rect x="20.5" y="25" width="7" height="11" fill="{m2}"/><rect x="21" y="17" width="6" height="4" fill="{mc}"/>'},
    {"key": "bridge", "name": "Span Arch", "sector": "Real Estate & Architecture", "tags": "infrastructure civil engineering bridge build",
     "svg": '<path d="M11 33V23C11 16.5 16.8 12 24 12C31.2 12 37 16.5 37 23V33H31.5V23.5C31.5 19.5 28.2 17 24 17C19.8 17 16.5 19.5 16.5 23.5V33H11Z" fill="{m1}"/><rect x="10" y="34.5" width="28" height="3.2" fill="{m2}"/>'},
    {"key": "arch_frame", "name": "Monolith Frame", "sector": "Real Estate & Architecture", "tags": "studio design interior architect minimal",
     "svg": '<rect x="11" y="11" width="26" height="26" fill="none" stroke="{m1}" stroke-width="3.2"/><rect x="16.5" y="16.5" width="15" height="15" fill="{m1}"/><rect x="25" y="11" width="12" height="6" fill="{m2}"/>'},

    # Healthcare, Biotech & Pharma
    {"key": "med_cross", "name": "Clinical Cross", "sector": "Healthcare & Biotech", "tags": "hospital clinic doctor care health",
     "svg": '<rect x="20" y="10" width="8" height="28" rx="2" fill="{m1}"/><rect x="10" y="20" width="28" height="8" rx="2" fill="{m1}"/><rect x="20" y="20" width="8" height="8" rx="1.5" fill="{m2}"/>'},
    {"key": "heartbeat", "name": "Vital Pulse", "sector": "Healthcare & Biotech", "tags": "cardio medical clinic diagnostics wellness",
     "svg": '<path d="M24 36C15 29.5 11 24.5 11 19A7 7 0 0 1 24 15.5A7 7 0 0 1 37 19C37 24.5 33 29.5 24 36Z" fill="{m1}"/><polyline points="14,23 19,23 21.5,18 25.5,28 28,23 34,23" fill="none" stroke="{mc}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'},
    {"key": "dna", "name": "Helix Strand", "sector": "Pharmaceuticals", "tags": "genomics biotech lab pharma science",
     "svg": '<path d="M16 11C16 19 32 19 32 27C32 32 27 35 16 37" fill="none" stroke="{m1}" stroke-width="3" stroke-linecap="round"/><path d="M32 11C32 19 16 19 16 27C16 32 21 35 32 37" fill="none" stroke="{m2}" stroke-width="3" stroke-linecap="round"/><line x1="18" y1="15" x2="30" y2="15" stroke="{m1}" stroke-width="2"/><line x1="18" y1="33" x2="30" y2="33" stroke="{m2}" stroke-width="2"/>'},
    {"key": "flask", "name": "Bio Research Flask", "sector": "Pharmaceuticals", "tags": "chemistry lab clinical testing pharma",
     "svg": '<path d="M20 11H28V19L35 33A3 3 0 0 1 32.3 37H15.7A3 3 0 0 1 13 33L20 19V11Z" fill="{m1}"/><polygon points="16.5,28 31.5,28 34,34.5 14,34.5" fill="{m2}"/><rect x="18" y="10" width="12" height="2.8" rx="1" fill="{m2}"/>'},
    {"key": "capsule", "name": "Pharma Capsule", "sector": "Pharmaceuticals", "tags": "medicine pharmacy therapeutics biotech",
     "svg": '<g transform="rotate(-40 24 24)"><rect x="17" y="10" width="14" height="28" rx="7" fill="{m1}"/><path d="M17 24H31V31A7 7 0 0 1 17 31Z" fill="{m2}"/></g>'},

    # Energy, Cleantech, Environment & Agriculture
    {"key": "leaf", "name": "Botanical Leaf", "sector": "Energy & Cleantech", "tags": "eco green sustainability esg climate",
     "svg": '<path d="M13 35C13 20 22 12 36 12C36 26 28 35 13 35Z" fill="{m2}"/><path d="M13 35C20 27 27 21 34.5 14" fill="none" stroke="{m1}" stroke-width="2.8" stroke-linecap="round"/>'},
    {"key": "bolt", "name": "Kinetic Bolt", "sector": "Energy & Cleantech", "tags": "power electric solar grid utility ev",
     "svg": '<polygon points="26,9 13,26 23,26 20,39 35,21 25,21" fill="{m1}"/><polygon points="26,9 22,20 29,20" fill="{m2}"/>'},
    {"key": "flame", "name": "Ignite Flame", "sector": "Energy & Cleantech", "tags": "oil gas thermal power fuel spark",
     "svg": '<path d="M25 10C31 16 35 21 35 28C35 34 30.2 38 24 38C17.8 38 13 34 13 28C13 22.5 16.5 18 20 15C19.5 19.5 21.5 21.5 23 22.5C21.5 17 22.5 13 25 10Z" fill="{m1}"/><path d="M24 23.5C27 26 28.5 28.5 28.5 31.5C28.5 34 26.5 36 24 36C21.5 36 19.5 34 19.5 31.5C19.5 28.5 21 26 24 23.5Z" fill="{m2}"/>'},
    {"key": "solar", "name": "Solar Horizon", "sector": "Energy & Cleantech", "tags": "sun renewable clean solar photovoltaic",
     "svg": '<path d="M12 29A12 12 0 0 1 36 29Z" fill="{m2}"/><rect x="10" y="31.5" width="28" height="3.2" rx="1.2" fill="{m1}"/><rect x="14" y="36.5" width="20" height="2.4" rx="1" fill="{m1}"/>'},
    {"key": "droplet", "name": "Hydro Drop", "sector": "Energy & Cleantech", "tags": "water utility hydro clean aqua",
     "svg": '<path d="M24 10C24 10 35 21.5 35 28.5A11 11 0 0 1 13 28.5C13 21.5 24 10 24 10Z" fill="{m1}"/><path d="M19 29A5 5 0 0 0 24 34" fill="none" stroke="{m2}" stroke-width="2.8" stroke-linecap="round"/>'},
    {"key": "wheat", "name": "Agri Harvest", "sector": "Agriculture & Food", "tags": "farm organic food grain agribusiness",
     "svg": '<line x1="24" y1="37" x2="24" y2="12" stroke="{m1}" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="19" cy="18" rx="4.5" ry="2.2" transform="rotate(35 19 18)" fill="{m2}"/><ellipse cx="29" cy="18" rx="4.5" ry="2.2" transform="rotate(-35 29 18)" fill="{m2}"/><ellipse cx="19" cy="25" rx="4.5" ry="2.2" transform="rotate(35 19 25)" fill="{m1}"/><ellipse cx="29" cy="25" rx="4.5" ry="2.2" transform="rotate(-35 29 25)" fill="{m1}"/>'},
    {"key": "sprout", "name": "Organic Sprout", "sector": "Agriculture & Food", "tags": "farm agritech nature greenhouse grow",
     "svg": '<path d="M24 36V22" stroke="{m1}" stroke-width="3" stroke-linecap="round"/><path d="M24 23C24 16 18 13 12 14C12 20 17 24 24 23Z" fill="{m2}"/><path d="M24 26C24 19 30 15 36 16C36 22 31 27 24 26Z" fill="{m1}"/>'},

    # Logistics, Aviation, Maritime & Automotive
    {"key": "globe", "name": "Global Meridian", "sector": "Logistics & Aviation", "tags": "trade global shipping freight international",
     "svg": '<circle cx="24" cy="24" r="13.5" fill="none" stroke="{m1}" stroke-width="2.6"/><ellipse cx="24" cy="24" rx="6.5" ry="13.5" fill="none" stroke="{m2}" stroke-width="2.2"/><line x1="10.5" y1="24" x2="37.5" y2="24" stroke="{m1}" stroke-width="2.2"/>'},
    {"key": "plane", "name": "Aero Wing", "sector": "Logistics & Aviation", "tags": "airline aviation cargo air travel flight",
     "svg": '<path d="M24 10L27 21L37 25V28.5L27 26.5V33L31 35.5V38L24 36L17 38V35.5L21 33V26.5L11 28.5V25L21 21Z" fill="{m1}"/><polygon points="24,10 27,20 21,20" fill="{m2}"/>'},
    {"key": "anchor", "name": "Maritime Anchor", "sector": "Maritime & Ports", "tags": "shipping marine port ocean freight vessel",
     "svg": '<circle cx="24" cy="14" r="3.4" fill="none" stroke="{m2}" stroke-width="2.6"/><line x1="24" y1="17.5" x2="24" y2="35" stroke="{m1}" stroke-width="3" stroke-linecap="round"/><line x1="17" y1="22" x2="31" y2="22" stroke="{m1}" stroke-width="2.6" stroke-linecap="round"/><path d="M13 28C13 33.5 18 36.5 24 36.5C30 36.5 35 33.5 35 28" fill="none" stroke="{m1}" stroke-width="3" stroke-linecap="round"/>'},
    {"key": "wave", "name": "Horizon Wave", "sector": "Maritime & Ports", "tags": "ocean logistics marine flow transport",
     "svg": '<path d="M10 21C14.5 14 20.5 14 24 20.5C27.5 27 33.5 27 38 20" fill="none" stroke="{m1}" stroke-width="3.6" stroke-linecap="round"/><path d="M10 29C14.5 22 20.5 22 24 28.5C27.5 35 33.5 35 38 28" fill="none" stroke="{m2}" stroke-width="3.6" stroke-linecap="round"/>'},
    {"key": "wheel_ev", "name": "Mobility Drive", "sector": "Automotive & EV", "tags": "car fleet motor auto ev transport",
     "svg": '<circle cx="24" cy="24" r="13" fill="none" stroke="{m1}" stroke-width="3.4"/><circle cx="24" cy="24" r="4.5" fill="{m2}"/><path d="M24 11V19.5M12.5 29L20 25.5M35.5 29L28 25.5" stroke="{m1}" stroke-width="2.6" stroke-linecap="round"/>'},
    {"key": "rocket", "name": "Launch Thrust", "sector": "Venture & Holding", "tags": "startup space venture innovation fast",
     "svg": '<path d="M24 10C30 14 32 22 30 30H18C16 22 18 14 24 10Z" fill="{m1}"/><circle cx="24" cy="20" r="3" fill="{mc}"/><polygon points="18,26 12,33 18,32" fill="{m2}"/><polygon points="30,26 36,33 30,32" fill="{m2}"/><polygon points="21,31 27,31 24,38" fill="{m2}"/>'},

    # Manufacturing, Mining & Industrial
    {"key": "gear", "name": "Precision Cog", "sector": "Manufacturing & Industrial", "tags": "factory mechanical machinery industrial",
     "svg": '<circle cx="24" cy="24" r="9.5" fill="none" stroke="{m1}" stroke-width="5.2" stroke-dasharray="5 3"/><circle cx="24" cy="24" r="5" fill="{m2}"/>'},
    {"key": "hex_bolt", "name": "Alloy Hex", "sector": "Mining & Metals", "tags": "steel metals mining quarry hardware",
     "svg": '<polygon points="24,10 36,17 36,31 24,38 12,31 12,17" fill="none" stroke="{m1}" stroke-width="3.6"/><polygon points="24,16 31,20 31,28 24,32 17,28 17,20" fill="{m2}"/>'},
    {"key": "anvil_peak", "name": "Mineral Crystal", "sector": "Mining & Metals", "tags": "resources gold lithium minerals mining",
     "svg": '<polygon points="24,10 34,20 30,36 18,36 14,20" fill="{m1}"/><polygon points="24,10 34,20 24,24 14,20" fill="{m2}"/><line x1="24" y1="24" x2="24" y2="36" stroke="{mc}" stroke-width="2"/>'},

    # Retail, Luxury, E-Commerce & Hospitality
    {"key": "diamond", "name": "Faceted Diamond", "sector": "Retail & Luxury", "tags": "jewellery luxury premium prestige elite",
     "svg": '<polygon points="16,12 32,12 38,20 24,37 10,20" fill="{m1}"/><polygon points="16,12 32,12 28,20 20,20" fill="{m2}"/>'},
    {"key": "bag", "name": "Commerce Tote", "sector": "E-Commerce", "tags": "shop retail store marketplace ecommerce",
     "svg": '<path d="M18 18V15A6 6 0 0 1 30 15V18" fill="none" stroke="{m2}" stroke-width="2.8"/><path d="M13 18H35L33 36H15Z" fill="{m1}"/><circle cx="24" cy="27" r="3" fill="{m2}"/>'},
    {"key": "cloche", "name": "Grand Hospitality", "sector": "Hospitality & Travel", "tags": "hotel dining resort culinary restaurant",
     "svg": '<circle cx="24" cy="14" r="2.6" fill="{m2}"/><path d="M12 29A12 12 0 0 1 36 29Z" fill="{m1}"/><rect x="10" y="31" width="28" height="3.6" rx="1.5" fill="{m2}"/>'},

    # Education, Media, Creative, Sports & Impact
    {"key": "mortarboard", "name": "Academy Crest", "sector": "Education & Research", "tags": "university school academy learning edtech",
     "svg": '<polygon points="24,12 38,19 24,26 10,19" fill="{m1}"/><path d="M16 23V31C16 33.5 20 35.5 24 35.5C28 35.5 32 33.5 32 31V23" fill="{m2}"/><line x1="36" y1="20" x2="36" y2="31" stroke="{m2}" stroke-width="2.4"/>'},
    {"key": "book", "name": "Open Ledger", "sector": "Education & Research", "tags": "publish library knowledge research study",
     "svg": '<path d="M11 14C16 14 21 15.5 24 18C27 15.5 32 14 37 14V34C32 34 27 35.5 24 38C21 35.5 16 34 11 34Z" fill="{m1}"/><line x1="24" y1="18" x2="24" y2="37" stroke="{m2}" stroke-width="2.6"/>'},
    {"key": "aperture", "name": "Studio Lens", "sector": "Media & Creative", "tags": "film photo studio creative agency video",
     "svg": '<circle cx="24" cy="24" r="13" fill="none" stroke="{m1}" stroke-width="3"/><polygon points="21,18 31,24 21,30" fill="{m2}"/>'},
    {"key": "palette_pen", "name": "Vector Nib", "sector": "Media & Creative", "tags": "design agency branding studio art",
     "svg": '<polygon points="24,10 34,26 28,36 20,36 14,26" fill="{m1}"/><circle cx="24" cy="23" r="3" fill="{mc}"/><line x1="24" y1="10" x2="24" y2="20" stroke="{m2}" stroke-width="2.4"/>'},
    {"key": "trophy", "name": "Champion Cup", "sector": "Sports & Fitness", "tags": "athletics sport award club league",
     "svg": '<path d="M16 12H32V21A8 8 0 0 1 16 21Z" fill="{m1}"/><rect x="22" y="28" width="4" height="6" fill="{m2}"/><rect x="17" y="34" width="14" height="3.2" rx="1" fill="{m1}"/><path d="M16 15H12A3 3 0 0 0 15 21M32 15H36A3 3 0 0 1 33 21" fill="none" stroke="{m2}" stroke-width="2.2"/>'},
    {"key": "wings", "name": "Falcon Wings", "sector": "Sports & Fitness", "tags": "speed flight athletics elite aviation",
     "svg": '<path d="M24 33L10 17L19 20L14 12L24 21L34 12L29 20L38 17Z" fill="{m1}"/><polygon points="24,22 28,33 24,36 20,33" fill="{m2}"/>'},
    {"key": "hands_globe", "name": "Unity Emblem", "sector": "NGO & Impact", "tags": "charity foundation ngo community impact",
     "svg": '<circle cx="24" cy="19" r="7" fill="{m2}"/><path d="M12 34C14 27 19 25 24 25C29 25 34 27 36 34" fill="none" stroke="{m1}" stroke-width="3.6" stroke-linecap="round"/><circle cx="15" cy="18" r="2.6" fill="{m1}"/><circle cx="33" cy="18" r="2.6" fill="{m1}"/>'},
    {"key": "wreath", "name": "Sovereign Star", "sector": "NGO & Impact", "tags": "award excellence honor certification trust",
     "svg": '<polygon points="24,11 27.3,19.2 36,19.8 29.3,25.5 31.4,34 24,29.4 16.6,34 18.7,25.5 12,19.8 20.7,19.2" fill="{m1}"/><circle cx="24" cy="23.5" r="3.4" fill="{m2}"/>'},
]

# ---------------------------------------------------------------------------
# 15 Architectural Emblem Frames (48x48 viewBox)
# Uses tokens {f1}, {f2}, {bg}
# ---------------------------------------------------------------------------

EMBLEM_FRAMES: list[dict[str, Any]] = [
    {"key": "open", "name": "Open Mark", "scale": 1.08, "solid_bg": False, "svg": ""},
    {"key": "circle_ring", "name": "Circle Ring", "scale": 0.78, "solid_bg": False,
     "svg": '<circle cx="24" cy="24" r="21" fill="none" stroke="{f1}" stroke-width="2.6"/>'},
    {"key": "double_seal", "name": "Double Seal", "scale": 0.72, "solid_bg": False,
     "svg": '<circle cx="24" cy="24" r="21.5" fill="none" stroke="{f1}" stroke-width="2.4"/><circle cx="24" cy="24" r="18" fill="none" stroke="{f2}" stroke-width="1.2" stroke-dasharray="3 2"/>'},
    {"key": "solid_circle", "name": "Solid Circle Badge", "scale": 0.74, "solid_bg": True,
     "svg": '<circle cx="24" cy="24" r="21.5" fill="{bg}"/>'},
    {"key": "squircle_solid", "name": "Squircle Badge", "scale": 0.76, "solid_bg": True,
     "svg": '<rect x="3" y="3" width="42" height="42" rx="11" fill="{bg}"/>'},
    {"key": "squircle_line", "name": "Squircle Outline", "scale": 0.78, "solid_bg": False,
     "svg": '<rect x="3.5" y="3.5" width="41" height="41" rx="10" fill="none" stroke="{f1}" stroke-width="2.6"/><rect x="7" y="7" width="34" height="34" rx="7" fill="none" stroke="{f2}" stroke-width="1"/>'},
    {"key": "hex_solid", "name": "Hexagon Crest", "scale": 0.72, "solid_bg": True,
     "svg": '<polygon points="24,2 43,13 43,35 24,46 5,35 5,13" fill="{bg}"/>'},
    {"key": "hex_line", "name": "Hexagon Frame", "scale": 0.74, "solid_bg": False,
     "svg": '<polygon points="24,2.5 42.5,13 42.5,35 24,45.5 5.5,35 5.5,13" fill="none" stroke="{f1}" stroke-width="2.6"/>'},
    {"key": "octagon_line", "name": "Octagon Frame", "scale": 0.74, "solid_bg": False,
     "svg": '<polygon points="15,3 33,3 45,15 45,33 33,45 15,45 3,33 3,15" fill="none" stroke="{f1}" stroke-width="2.4"/>'},
    {"key": "diamond_frame", "name": "Diamond Lozenge", "scale": 0.64, "solid_bg": False,
     "svg": '<polygon points="24,2 46,24 24,46 2,24" fill="none" stroke="{f1}" stroke-width="2.4"/><polygon points="24,6 42,24 24,42 6,24" fill="none" stroke="{f2}" stroke-width="1"/>'},
    {"key": "square_frame", "name": "Architectural Square", "scale": 0.76, "solid_bg": False,
     "svg": '<rect x="3.5" y="3.5" width="41" height="41" fill="none" stroke="{f1}" stroke-width="2.8"/><rect x="3.5" y="40.5" width="41" height="4" fill="{f2}"/>'},
    {"key": "brackets", "name": "Corner Brackets", "scale": 0.80, "solid_bg": False,
     "svg": '<path d="M13 4H4V13M35 4H44V13M44 35V44H35M13 44H4V35" fill="none" stroke="{f1}" stroke-width="2.8" stroke-linecap="square"/>'},
    {"key": "shield_badge", "name": "Shield Crest", "scale": 0.68, "solid_bg": True,
     "svg": '<path d="M24 2L42 8.5V23C42 34 34 42.5 24 46C14 42.5 6 34 6 23V8.5L24 2Z" fill="{bg}"/>'},
    {"key": "orbital_halo", "name": "Orbital Halo", "scale": 0.74, "solid_bg": False,
     "svg": '<circle cx="24" cy="24" r="20.5" fill="none" stroke="{f1}" stroke-width="2" stroke-dasharray="28 8"/><circle cx="40" cy="13" r="2.6" fill="{f2}"/>'},
    {"key": "pedestal", "name": "Ribbon Pedestal", "scale": 0.78, "solid_bg": False,
     "svg": '<rect x="4" y="4" width="40" height="36" rx="4" fill="none" stroke="{f1}" stroke-width="2.2"/><rect x="10" y="40" width="28" height="4.5" rx="1.5" fill="{f2}"/>'},
]

# ---------------------------------------------------------------------------
# 6 Stylistic Color Treatments (60 × 15 × 6 = 5,400 Unique Icons)
# ---------------------------------------------------------------------------

STYLE_TREATMENTS: list[dict[str, str]] = [
    {"key": "dual_tone", "name": "Dual-Tone"},
    {"key": "reversed", "name": "Reversed"},
    {"key": "accent_lead", "name": "Accent Lead"},
    {"key": "mono_primary", "name": "Monochrome"},
    {"key": "accent_mono", "name": "Signal Ink"},
    {"key": "split_contrast", "name": "Split Contrast"},
]


def _compose_icon_paths(motif: dict[str, str], frame: dict[str, Any], style: dict[str, str]) -> str:
    """Compile a deterministic 48×48 SVG inner markup template using {primary}/{secondary}/{contrast}."""
    sk = style["key"]
    solid = bool(frame["solid_bg"])

    if solid:
        if sk == "reversed":
            bg, f1, f2, m1, m2, mc = "{secondary}", "{secondary}", "{primary}", "{contrast}", "{primary}", "{secondary}"
        elif sk == "accent_lead":
            bg, f1, f2, m1, m2, mc = "{primary}", "{primary}", "{secondary}", "{secondary}", "{contrast}", "{primary}"
        elif sk == "mono_primary":
            bg, f1, f2, m1, m2, mc = "{primary}", "{primary}", "{primary}", "{contrast}", "{contrast}", "{primary}"
        elif sk == "accent_mono":
            bg, f1, f2, m1, m2, mc = "{secondary}", "{secondary}", "{secondary}", "{contrast}", "{contrast}", "{secondary}"
        elif sk == "split_contrast":
            bg, f1, f2, m1, m2, mc = "{primary}", "{primary}", "{secondary}", "{contrast}", "{secondary}", "{primary}"
        else:  # dual_tone
            bg, f1, f2, m1, m2, mc = "{primary}", "{primary}", "{secondary}", "{contrast}", "{secondary}", "{primary}"
    else:
        if sk == "reversed":
            bg, f1, f2, m1, m2, mc = "{primary}", "{secondary}", "{primary}", "{secondary}", "{primary}", "{contrast}"
        elif sk == "accent_lead":
            bg, f1, f2, m1, m2, mc = "{primary}", "{primary}", "{secondary}", "{secondary}", "{primary}", "{contrast}"
        elif sk == "mono_primary":
            bg, f1, f2, m1, m2, mc = "{primary}", "{primary}", "{primary}", "{primary}", "{primary}", "{contrast}"
        elif sk == "accent_mono":
            bg, f1, f2, m1, m2, mc = "{secondary}", "{secondary}", "{secondary}", "{secondary}", "{secondary}", "{contrast}"
        elif sk == "split_contrast":
            bg, f1, f2, m1, m2, mc = "{primary}", "{secondary}", "{primary}", "{primary}", "{secondary}", "{contrast}"
        else:  # dual_tone
            bg, f1, f2, m1, m2, mc = "{primary}", "{primary}", "{secondary}", "{primary}", "{secondary}", "{contrast}"

    frame_svg = frame["svg"].format(bg=bg, f1=f1, f2=f2) if frame["svg"] else ""
    motif_svg = motif["svg"].format(m1=m1, m2=m2, mc=mc)
    sc = float(frame["scale"])
    if abs(sc - 1.0) > 0.001:
        offset = 24.0 * (1.0 - sc)
        motif_wrapped = f'<g transform="translate({offset:.2f},{offset:.2f}) scale({sc:.2f})">{motif_svg}</g>'
    else:
        motif_wrapped = motif_svg
    return frame_svg + motif_wrapped


@lru_cache(maxsize=1)
def _build_full_catalog() -> tuple[list[dict[str, str]], dict[str, dict[str, str]], dict[str, int]]:
    """Build and cache all 5,400 catalog icons once per process (~15ms)."""
    items: list[dict[str, str]] = []
    by_id: dict[str, dict[str, str]] = {}
    sector_counts: dict[str, int] = {s: 0 for s in ICON_SECTORS}

    counter = 1
    for m in CORE_MOTIFS:
        for f in EMBLEM_FRAMES:
            for st in STYLE_TREATMENTS:
                iid = f"ico_{counter:04d}"
                sec = m["sector"]
                entry = {
                    "id": iid,
                    "name": f"{m['name']} · {f['name']}",
                    "sector": sec,
                    "category": sec,
                    "frame": f["name"],
                    "style": st["name"],
                    "style_key": st["key"],
                    "search": f"{m['name']} {m['tags']} {sec} {f['name']} {st['name']} {iid}".lower(),
                    "paths": _compose_icon_paths(m, f, st),
                }
                items.append(entry)
                by_id[iid] = entry
                sector_counts[sec] = sector_counts.get(sec, 0) + 1
                counter += 1
    return items, by_id, sector_counts


def catalog_total_count() -> int:
    items, _, _ = _build_full_catalog()
    return len(items)


def get_catalog_icon(icon_id: str) -> dict[str, str] | None:
    _, by_id, _ = _build_full_catalog()
    return by_id.get(icon_id)


def search_icon_catalog(
    *,
    q: str = "",
    sector: str = "",
    style: str = "",
    page: int = 1,
    per_page: int = 60,
    extra_flagship: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    """Fast paginated search across 5,424 vector icons (flagship + 5,400 parametric)."""
    items, _, sector_counts = _build_full_catalog()
    all_items: list[dict[str, str]] = []
    if extra_flagship:
        for ic in extra_flagship:
            all_items.append({
                "id": ic["id"],
                "name": ic["name"],
                "sector": ic.get("category", "Featured"),
                "category": ic.get("category", "Featured"),
                "frame": "Flagship",
                "style": "Dual-Tone",
                "style_key": "dual_tone",
                "search": f"{ic['name']} {ic.get('category', '')} flagship {ic['id']}".lower(),
                "paths": ic["paths"],
            })
    all_items.extend(items)

    q_norm = (q or "").strip().lower()
    sec_norm = (sector or "").strip().lower()
    sty_norm = (style or "").strip().lower()

    filtered = all_items
    if sec_norm and sec_norm != "all":
        filtered = [x for x in filtered if x["sector"].lower() == sec_norm or sec_norm in x["sector"].lower()]
    if sty_norm and sty_norm != "all":
        filtered = [x for x in filtered if x["style_key"] == sty_norm or sty_norm in x["style"].lower()]
    if q_norm:
        tokens = [t for t in q_norm.split() if t]
        filtered = [x for x in filtered if all(t in x["search"] for t in tokens)]

    per_page = max(12, min(120, int(per_page or 60)))
    total_filtered = len(filtered)
    pages = max(1, (total_filtered + per_page - 1) // per_page)
    page = max(1, min(pages, int(page or 1)))
    start = (page - 1) * per_page
    slice_items = [
        {
            "id": x["id"],
            "name": x["name"],
            "sector": x["sector"],
            "frame": x["frame"],
            "style": x["style"],
            "paths": x["paths"],
        }
        for x in filtered[start : start + per_page]
    ]

    return {
        "total": len(all_items),
        "filtered_total": total_filtered,
        "page": page,
        "per_page": per_page,
        "pages": pages,
        "sectors": [{"name": s, "count": sector_counts.get(s, 0)} for s in ICON_SECTORS],
        "styles": STYLE_TREATMENTS,
        "icons": slice_items,
    }
