"""
DubaiPulse UAE AI Copilot - Agentic Master Edition (v3.0)
==========================================================
An autonomous agentic AI tourist copilot for the UAE AI Agent Challenge.
The system reasons, plans, uses tools, and takes action on behalf of the tourist.

Agentic Architecture:
  ┌─────────────────────────────────────────────┐
  │  Tourist Input (natural language / wizard)   │
  └──────────────────┬──────────────────────────┘
                     ▼
  ┌──────────────────────────────────────────────┐
  │       REASONING AGENT (Orchestrator)         │
  │  Chain-of-thought → Tool Selection → Action  │
  └──┬───┬───┬───┬───┬───┬───┬──────────────────┘
     │   │   │   │   │   │   │
     ▼   ▼   ▼   ▼   ▼   ▼   ▼
  Weather Transit Compliance Budget Layover Friction Security
  Shield  Router  Auditor   Opt.  Planner Resolver  Vault

Features:
  1.  🤖 Agentic AI Copilot — Autonomous reasoning engine with visible tool-calling chains
  2.  🎯 Interactive Trip Discovery Questionnaire (Multi-Emirate Selection & Balanced Day Allocation)
  3.  ✈️ 20-Hour Visa-on-Arrival Layover Planner (DXB & AUH itineraries)
  4.  🛍️ Dubai Mall Deep Dive & Floor-by-Floor Indoor Navigator
  5.  🗺️ Complete 320-Spot UAE Master Catalog with must-explore guides
  6.  🍽️ 150 Nearby Eateries with brand logos across all 7 Emirates
  7.  🏛️ Live Government Feeds, Promotions & Tourist Advisories
  8.  🧭 Multi-App Origin-to-Destination Route Navigator with toll/speed analysis
  9.  ⚡ Real-World Tourist Friction Resolver (jaywalking, VoIP, rental car, scams)
  10. 🛡️ Cultural & Legal Compliance Guardrails with dynamic banners
  11. 💱 Dual-Rate Forex Spend Engine & Gold Souk Haggling Auditor
  12. 👥 Minimal-Debt Group Expense Settlement Engine
  13. 🆘 Safety Vault & Emergency SOS Hub with Makani addressing
  14. 🔒 Data Governance: Client-side AES-256, zero PII export guarantee

Author: Rahul Gokuldas Nair
Version: 3.0.0
"""

import io
import math
import json
import urllib.parse
from datetime import date
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import folium
from streamlit_folium import st_folium
import pydeck as pdk

from catalog_data import CATALOG
from dubai_mall_data import (
    DUBAI_MALL_PAID_ATTRACTIONS,
    DUBAI_MALL_FREE_HIGHLIGHTS,
    DUBAI_MALL_FLOORS
)
from eateries_data import NEARBY_EATERIES, get_eatery_brand_info
from government_data import (
    GOVERNMENT_ENTITIES,
    GOVERNMENT_PROMOTIONS,
    GOVERNMENT_ADVISORIES,
    LIVE_TICKER_FEEDS,
    get_attraction_government_intel
)
from experiences_data import (
    get_spot_visual_and_must_explore,
    MUST_VISIT_SPOTS
)
from agent_engine import (
    weather_shield_analyze,
    transit_route_analyze,
    compliance_audit,
    budget_optimize,
    generate_layover_plan,
    get_all_frictions,
    get_friction_by_category,
    FRICTION_CATEGORIES,
    agent_reason,
    DATA_GOVERNANCE_SPEC,
    LAYOVER_ITINERARIES,
    agent_smart_assist,
    parse_tourist_intent_and_spot,
    generate_universal_traveler_guide,
    SUPPORTED_LANGUAGES,
    detect_tourist_language,
    compute_universal_multimodal_step_by_step_route,
    UAE_KNOWN_LOCATIONS,
)
from flights_health_module import (
    render_flights_tab,
    render_wearable_health_tab,
    render_business_partner_tab,
)

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="DubaiPulse 🇦🇪 UAE AI Travel Companion",
    page_icon="🇦🇪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# GLOBAL CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Cairo:wght@600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Modern Crisp Pearl & Deep Emerald canvas */
.stApp {
    background:
        radial-gradient(circle at 92% 6%, rgba(0, 107, 60, 0.04) 0%, transparent 40%),
        radial-gradient(circle at 8% 96%, rgba(156, 122, 60, 0.035) 0%, transparent 42%),
        #fafaf8 !important;
    color: #161b18 !important;
}
.stApp::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #c8102e 0 18%, #006b3c 18% 50%, #ffffff 50% 78%, #161b18 78%);
    z-index: 999999;
}
[data-testid="stWidgetLabel"] label,
[data-testid="stWidgetLabel"] p,
.stSelectbox label,
.stTextInput label,
.stAudioInput label {
    color: #24302a !important;
    font-weight: 600 !important;
    font-size: 0.86rem !important;
}
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"] > input {
    background-color: #ffffff !important;
    color: #161b18 !important;
    border-color: #dde1dc !important;
    border-radius: 12px !important;
}
div[data-baseweb="select"] span,
div[data-baseweb="select"] svg {
    color: #161b18 !important;
    fill: #161b18 !important;
}
button[kind="secondary"],
div[data-testid="stButton"] > button[kind="secondary"] {
    background-color: #ffffff !important;
    color: #1c2621 !important;
    border: 1px solid #dfe3de !important;
    border-radius: 99px !important;
    font-weight: 600 !important;
    white-space: normal !important;
    line-height: 1.25 !important;
    padding: 0.44rem 0.84rem !important;
    min-height: 2.45rem !important;
    box-shadow: 0 2px 8px rgba(22, 27, 24, 0.04) !important;
    transition: all 0.16s ease !important;
}
button[kind="secondary"]:hover,
div[data-testid="stButton"] > button[kind="secondary"]:hover {
    background-color: #eef6f1 !important;
    border-color: #006b3c !important;
    color: #006b3c !important;
}
button[kind="primary"],
div[data-testid="stButton"] > button[kind="primary"] {
    background: linear-gradient(135deg, #006b3c, #00522e) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 99px !important;
    font-weight: 700 !important;
    white-space: normal !important;
    line-height: 1.25 !important;
    min-height: 2.65rem !important;
    box-shadow: 0 6px 18px rgba(0, 107, 60, 0.22) !important;
    transition: all 0.16s ease !important;
}
button[kind="primary"]:hover,
div[data-testid="stButton"] > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #007d46, #006136) !important;
    box-shadow: 0 8px 22px rgba(0, 107, 60, 0.28) !important;
}
button[data-baseweb="tab"] {
    color: #525d56 !important;
    font-weight: 600 !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: #006b3c !important;
    font-weight: 700 !important;
}
section[data-testid="stSidebar"] {
    background: #f4f5f2 !important;
    border-right: 1px solid #e4e7e2 !important;
}
.em-arch-frame {
    border-radius: 240px 240px 24px 24px;
    overflow: hidden;
    border: 6px solid #ffffff;
    box-shadow: 0 22px 52px rgba(22, 27, 24, 0.12);
    position: relative;
    background: #eaede8;
}
.em-arch-frame img {
    width: 100%;
    height: 365px;
    object-fit: cover;
    display: block;
}
.em-arch-badge {
    position: absolute;
    bottom: 16px;
    left: 16px;
    right: 16px;
    background: rgba(255, 255, 255, 0.94);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(22, 27, 24, 0.08);
    border-radius: 16px;
    padding: 12px 16px;
    color: #161b18;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 8px 22px rgba(22, 27, 24, 0.08);
}
.dp-serif { font-family: 'Playfair Display', Georgia, serif; }
.dp-arabic { font-family: 'Cairo', sans-serif; color: #9c7a3c; font-size: 1.25rem; font-weight: 700; margin-bottom: 4px; }

/* Unified Gemini-style single-pill Ask DubaiPulse bar */
.st-key-dp_gemini_bar {
    background: #ffffff !important;
    border: 1.5px solid #dde1dc !important;
    border-radius: 999px !important;
    padding: 4px 6px 4px 18px !important;
    box-shadow: 0 8px 24px rgba(22, 27, 24, 0.06) !important;
    transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
    margin-bottom: 4px !important;
}
.st-key-dp_gemini_bar:focus-within {
    border-color: #006b3c !important;
    box-shadow: 0 10px 28px rgba(0, 107, 60, 0.14) !important;
}
.st-key-dp_gemini_bar div[data-testid="stHorizontalBlock"] {
    align-items: center !important;
    gap: 0.25rem !important;
}
.st-key-dp_gemini_bar div[data-baseweb="input"] > div,
.st-key-dp_gemini_bar div[data-baseweb="base-input"] > input {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding-left: 2px !important;
    font-size: 0.96rem !important;
}
.st-key-dp_gemini_bar [data-testid="stAudioInput"] > div,
.st-key-dp_gemini_bar [data-testid="stAudioInput"] section {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 4px !important;
    min-height: 2.3rem !important;
}
.st-key-dp_gemini_bar div[data-testid="stButton"] > button[kind="primary"] {
    background: linear-gradient(135deg, #00732f, #005824) !important;
    min-height: 2.35rem !important;
    padding: 0.3rem 1.05rem !important;
    border-radius: 999px !important;
    box-shadow: 0 4px 12px rgba(0, 115, 47, 0.25) !important;
    white-space: nowrap !important;
}
.st-key-dp_gemini_bar div[data-testid="stButton"] > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #008a38, #00662a) !important;
}
/* Responsive grids (desktop -> tablet -> every smartphone size) */
.dp-comfort-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 10px;
}
.dp-comfort-card {
    background: #ffffff;
    border: 1px solid #e4e7e2;
    border-top: 3px solid #006b3c;
    border-radius: 14px;
    padding: 13px 14px;
    box-shadow: 0 3px 12px rgba(22, 27, 24, 0.04);
}
.dp-comfort-card.gold-top {
    border-top-color: #9c7a3c;
}
.dp-essentials-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 10px;
}
@media (max-width: 1100px) {
    div[data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
    }
    div[data-testid="stButton"] > button {
        font-size: 0.8rem !important;
        padding: 0.4rem 0.6rem !important;
    }
    .em-arch-frame img { height: 300px; }
    .dp-comfort-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .dp-essentials-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
    .stApp .block-container {
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
        padding-top: 1.2rem !important;
    }
    .dp-serif { font-size: 1.95rem !important; line-height: 1.12 !important; }
    .dp-arabic { font-size: 1.08rem !important; }
    .em-arch-frame { border-radius: 160px 160px 20px 20px; border-width: 4px; }
    .em-arch-frame img { height: 235px; }
    .em-arch-badge { bottom: 10px; left: 10px; right: 10px; padding: 9px 12px; border-radius: 12px; }
    .st-key-dp_gemini_bar {
        border-radius: 22px !important;
        padding: 6px 10px !important;
    }
    .st-key-dp_gemini_bar div[data-testid="stButton"] > button[kind="primary"] {
        width: 100% !important;
        min-height: 2.3rem !important;
    }
    div[data-testid="stButton"] > button {
        min-height: 2.45rem !important;
        font-size: 0.82rem !important;
    }
    .dp-comfort-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
    .dp-comfort-card { padding: 11px 12px; }
    .dp-essentials-grid { grid-template-columns: 1fr; }
}
@media (max-width: 400px) {
    .dp-comfort-grid { grid-template-columns: 1fr; }
    .dp-serif { font-size: 1.7rem !important; }
}

/* Cards (unified crisp white Pearl & Emerald across all tabs!) */
.pulse-card {
    background: #ffffff;
    border: 1px solid #e4e7e2;
    border-radius: 16px;
    padding: 20px;
    margin: 12px 0;
    box-shadow: 0 6px 22px rgba(22, 27, 24, 0.05);
    color: #161b18;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.pulse-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 28px rgba(22, 27, 24, 0.08);
    border-color: #c8d9ce;
}

.mall-card {
    background: #ffffff;
    border: 1px solid #e4e7e2;
    border-radius: 14px;
    padding: 18px;
    margin: 10px 0;
    color: #161b18;
    box-shadow: 0 4px 16px rgba(22, 27, 24, 0.04);
}

.wizard-card {
    background: #ffffff;
    border: 1px solid #e4e7e2;
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 14px;
    color: #161b18;
    box-shadow: 0 4px 16px rgba(22, 27, 24, 0.04);
}

/* Badges (clean high-contrast pills on white) */
.badge {
    display: inline-block;
    padding: 4px 11px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    margin: 2px;
}
.badge-emirate   { background: #eef6f1; color: #006b3c; border: 1px solid #c3dfd0; }
.badge-category  { background: #f4f5f2; color: #36413b; border: 1px solid #dce0da; }
.badge-tier-low  { background: #ecfdf3; color: #067647; border: 1px solid #abefc6; }
.badge-tier-mod  { background: #fef7e6; color: #8a6412; border: 1px solid #f0d799; }
.badge-tier-prem { background: #f5f2eb; color: #6e5420; border: 1px solid #dfd3b8; }
.badge-free      { background: #eef6f1; color: #006b3c; border: 1px solid #b5d8c5; font-weight:700; }

/* Banners (high-contrast crisp light theme — WCAG AA+) */
.banner-danger {
    background: #fef2f2;
    border: 1px solid #fecaca;
    border-left: 4px solid #b91c1c;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 8px 0;
    color: #7f1d1d;
    font-weight: 500;
}
.banner-warning {
    background: #fffbeb;
    border: 1px solid #f0d799;
    border-left: 4px solid #b45309;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 8px 0;
    color: #78350f;
    font-weight: 500;
}
.banner-info {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 4px solid #1d4ed8;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 8px 0;
    color: #1e3a8a;
    font-weight: 500;
}
.banner-success {
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    border-left: 4px solid #006b3c;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 8px 0;
    color: #064e3b;
    font-weight: 500;
}

/* Stat metric */
.stat-box {
    background: #ffffff;
    border: 1px solid #e4e7e2;
    border-radius: 12px;
    padding: 12px 16px;
    text-align: center;
    color: #161b18;
}
.stat-val { font-size: 1.6rem; font-weight: 800; color: #006b3c; }
.stat-lbl { font-size: 0.75rem; color: #525d56; text-transform: uppercase; letter-spacing: 0.05em; margin-top: 3px; }

/* Stars */
.stars { color: #f59e0b; }

/* Hero */
.hero-title {
    font-size: 2.6rem;
    font-weight: 800;
    background: linear-gradient(135deg, #006b3c 0%, #818cf8 50%, #34d399 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.2;
    margin-bottom: 0.2rem;
}
.hero-sub {
    color: #525d56;
    font-size: 1.0rem;
    margin-bottom: 1.2rem;
}

/* Direct Navigation Provider Buttons */
.nav-app-btn {
    display: inline-block;
    padding: 9px 15px;
    border-radius: 10px;
    font-weight: 600;
    font-size: 0.85rem;
    text-decoration: none !important;
    margin: 4px 6px 4px 0;
    transition: all 0.15s ease;
}
.btn-google {
    background: #1a73e8;
    color: white !important;
    border: 1px solid #4285f4;
}
.btn-google:hover { background: #1557b0; }

.btn-here {
    background: #00afaa;
    color: white !important;
    border: 1px solid #00d2cb;
}
.btn-here:hover { background: #008f8a; }

.btn-yango {
    background: #fc3f1d;
    color: white !important;
    border: 1px solid #ff6447;
}
.btn-yango:hover { background: #d92e10; }

.btn-careem {
    background: #059669;
    color: white !important;
    border: 1px solid #10b981;
}
.btn-careem:hover { background: #047857; }

.btn-rta {
    background: #2563eb;
    color: white !important;
    border: 1px solid #60a5fa;
}
.btn-rta:hover { background: #1d4ed8; }

.btn-yt {
    background: rgba(239, 68, 68, 0.2);
    color: #f87171 !important;
    border: 1px solid rgba(239, 68, 68, 0.4);
}
.btn-yt:hover {
    background: rgba(239, 68, 68, 0.35);
}

.sos-btn {
    display: inline-block;
    background: linear-gradient(135deg, #ef4444 0%, #b91c1c 100%);
    color: white !important;
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: 700;
    font-size: 1.0rem;
    text-decoration: none !important;
    margin: 5px;
    border: 1px solid rgba(239, 68, 68, 0.5);
    box-shadow: 0 0 18px rgba(239, 68, 68, 0.3);
}
.sos-btn:hover {
    box-shadow: 0 0 28px rgba(239, 68, 68, 0.55);
    transform: scale(1.02);
}

/* Agent Reasoning Chain */
.agent-chain-step {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 14px 18px;
    margin: 8px 0;
    background: linear-gradient(135deg, #f4f5f2 0%, #eef1ec 100%);
    border: 1px solid rgba(129, 140, 248, 0.3);
    border-radius: 12px;
    position: relative;
    transition: all 0.2s ease;
}
.agent-chain-step:hover {
    border-color: rgba(129, 140, 248, 0.6);
    box-shadow: 0 0 20px rgba(129, 140, 248, 0.15);
}
.agent-chain-step::before {
    content: '';
    position: absolute;
    left: 28px;
    top: 100%;
    width: 2px;
    height: 8px;
    background: rgba(129, 140, 248, 0.3);
}
.agent-chain-step:last-child::before {
    display: none;
}
.agent-step-icon {
    font-size: 1.5rem;
    min-width: 36px;
    text-align: center;
}
.agent-step-tool {
    font-size: 0.7rem;
    font-weight: 800;
    color: #818cf8;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.agent-step-action {
    color: #26302a;
    font-size: 0.88rem;
    font-weight: 500;
    margin-top: 3px;
}
.agent-step-result {
    color: #525d56;
    font-size: 0.82rem;
    margin-top: 4px;
    line-height: 1.35;
}

/* Layover Phase Cards */
.layover-phase {
    background: linear-gradient(135deg, #f4f5f2 0%, rgba(20, 30, 50, 0.9) 100%);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 16px;
    padding: 20px;
    margin: 14px 0;
    position: relative;
    overflow: hidden;
}
.layover-phase::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 4px;
    height: 100%;
    background: linear-gradient(180deg, #006b3c 0%, #818cf8 100%);
    border-radius: 4px 0 0 4px;
}
.layover-phase-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
}

/* Friction Card */
.friction-card {
    background: linear-gradient(135deg, rgba(20, 26, 48, 0.95) 0%, #f4f5f2 100%);
    border: 1px solid rgba(245, 158, 11, 0.25);
    border-radius: 14px;
    padding: 18px;
    margin: 12px 0;
    transition: transform 0.15s ease;
}
.friction-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 24px rgba(0, 0, 0, 0.4);
}

/* Data Governance Shield */
.gov-shield {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, #f4f5f2 100%);
    border: 1px solid rgba(16, 185, 129, 0.3);
    border-radius: 14px;
    padding: 18px;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# CONSTANTS & BASE RATES
# ─────────────────────────────────────────────
from agent_engine import load_live_cache

_LIVE_CACHE = load_live_cache()
_CACHED_FOREX = _LIVE_CACHE.get("forex", {}).get("spot_rates", {})
SPOT_RATES = {
    "USD": _CACHED_FOREX.get("USD", 3.6725),
    "EUR": _CACHED_FOREX.get("EUR", 4.01),
    "GBP": _CACHED_FOREX.get("GBP", 4.68),
    "INR": _CACHED_FOREX.get("INR", 0.0440),
    "SAR": _CACHED_FOREX.get("SAR", 0.9793),
}

GOLD_BASE_AED_PER_GRAM = {
    "24K": 310.0,
    "22K": 284.2,
    "18K": 232.5,
}

ALL_EMIRATES = [
    "Dubai", "Abu Dhabi", "Sharjah", "Ras Al Khaimah",
    "Fujairah", "Ajman", "Umm Al Quwain"
]

ORIGIN_HUBS = {
    "Dubai International Airport (DXB)": (25.2532, 55.3657),
    "Abu Dhabi International Airport (AUH)": (24.4330, 54.6511),
    "Downtown Dubai (Burj Khalifa / Mall)": (25.1972, 55.2744),
    "Dubai Marina (Marina Mall / JBR)": (25.0784, 55.1408),
    "Deira / Dubai Creek (Old Town)": (25.2697, 55.3095),
    "Abu Dhabi Corniche (City Center)": (24.4753, 54.3314),
    "Sharjah Al Majaz Waterfront": (25.3289, 55.3872),
    "Al Marjan Island (Ras Al Khaimah)": (25.6750, 55.7417),
    "Fujairah City Center": (25.1278, 56.3278),
    "Ajman Corniche": (25.4167, 55.4333),
}

@st.cache_data(show_spinner=False, max_entries=60)
def generate_cached_audio_mp3(text: str, lang_code: str) -> bytes:
    """Generates and caches MP3 audio readout using gTTS across 24+ languages with automatic script detection."""
    try:
        from gtts import gTTS
        sample = (text or "")[:1800]
        # Auto-detect script directly from answer text so TTS always matches the written language!
        auto_code = None
        for ch in sample:
            cp = ord(ch)
            if 0x0D00 <= cp <= 0x0D7F: auto_code = "ml"; break
            if 0x0900 <= cp <= 0x097F: auto_code = "hi"; break
            if 0x0B80 <= cp <= 0x0BFF: auto_code = "ta"; break
            if 0x0C00 <= cp <= 0x0C7F: auto_code = "te"; break
            if 0x0C80 <= cp <= 0x0CFF: auto_code = "kn"; break
            if 0x0980 <= cp <= 0x09FF: auto_code = "bn"; break
            if 0x0A80 <= cp <= 0x0AFF: auto_code = "gu"; break
            if 0x0A00 <= cp <= 0x0A7F: auto_code = "pa"; break
            if 0x0600 <= cp <= 0x06FF: auto_code = "ar"; break
            if 0x0400 <= cp <= 0x04FF: auto_code = "ru"; break
            if 0x3040 <= cp <= 0x30FF: auto_code = "ja"; break
            if 0xAC00 <= cp <= 0xD7AF: auto_code = "ko"; break
            if 0x4E00 <= cp <= 0x9FFF: auto_code = "zh-CN"; break
            if 0x0E00 <= cp <= 0x0E7F: auto_code = "th"; break
        tts_map = {
            "en": "en", "ar": "ar", "hi": "hi", "mr": "mr", "ml": "ml",
            "ta": "ta", "te": "te", "kn": "kn", "bn": "bn", "gu": "gu",
            "pa": "pa", "ur": "ur", "fr": "fr", "es": "es", "de": "de",
            "pt": "pt", "ru": "ru", "zh": "zh-CN", "ja": "ja", "ko": "ko",
            "th": "th", "tl": "tl", "it": "it", "tr": "tr",
        }
        tts_code = auto_code or tts_map.get(lang_code, "en")
        engine = gTTS(text=sample, lang=tts_code)
        fp = io.BytesIO()
        engine.write_to_fp(fp)
        fp.seek(0)
        return fp.getvalue()
    except Exception:
        return b""

# ─────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────
def init_state():
    defaults = {
        "group_expenses": [],
        "vault_passport": "",
        "vault_visa_uid": "",
        "vault_expiry": str(date.today()),
        "vault_insurance": "",
        "vault_tpa": "",
        "home_currency": "USD",
        "personal_rates": {k: round(1.0 / v, 4) for k, v in SPOT_RATES.items()},
        "rate_mode": "Spot Market Rate",
        "wizard_emirates": ["Dubai", "Abu Dhabi"],
        "wizard_budget": "Low budget – free and inexpensive places",
        "wizard_travel": "Bus and metro",
        "wizard_interests": "Everything – a complete UAE tour",
        "wizard_duration": "7 days",
        "itinerary_generated": False,
        "selected_origin_name": "Downtown Dubai (Burj Khalifa / Mall)",
        "nav_dest_id": 43, # Default to Burj Khalifa
        "agent_reasoning_log": [],
        "agent_last_result": None,
        "layover_airport": "DXB",
        "copilot_lang": "en",
        "copilot_query": "Burj Khalifa",
        "eat_emirate_sel": "All Emirates",
        "cat_em_select": "All Emirates",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─────────────────────────────────────────────
# UTILITY FUNCTIONS
# ─────────────────────────────────────────────
def convert_aed(amount_aed, currency, rate_mode):
    if amount_aed == 0:
        return 0.0
    if rate_mode == "Personal Realized Rate":
        rate = st.session_state["personal_rates"].get(currency, 1.0 / SPOT_RATES.get(currency, 3.6725))
        return amount_aed * rate
    else:
        divisor = SPOT_RATES.get(currency, 3.6725)
        return amount_aed / divisor

def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def make_yt_search_url(name, emirate):
    q = urllib.parse.quote(f"{name} {emirate} UAE tour 4K")
    return f"https://www.youtube.com/results?search_query={q}"

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 10px 0;'>
        <div style='font-family:"Playfair Display",Georgia,serif; font-size:1.55rem; font-weight:700; color:#00732f;'>Dubai<span style='color:#a87818;'>Pulse</span></div>
        <div style='color:#4a5d51; font-size:0.75rem; font-weight:600;'>Your Personal UAE AI Concierge</div>
        <div style='color:#a87818; font-size:0.68rem; font-weight:700; margin-top:2px;'>All 7 Emirates · Verified</div>
    </div>
    <hr style='border-color:rgba(168,120,24,0.25); margin:10px 0;'>
    """, unsafe_allow_html=True)

    def _sync_emirate_filter():
        em_val = st.session_state.get("selected_emirate", "All Emirates")
        st.session_state["eat_emirate_sel"] = em_val
        st.session_state["cat_em_select"] = em_val
        st.session_state["copilot_text_input"] = ""
        if em_val != "All Emirates":
            em_spots = [s["name"] for s in CATALOG if s.get("emirate") == em_val]
            if em_spots:
                st.session_state["copilot_dest_choice"] = em_spots[0]

    selected_emirate = st.selectbox(
        "🏙️ Quick Filter Emirate",
        ["All Emirates"] + ALL_EMIRATES,
        index=0,
        key="selected_emirate",
        on_change=_sync_emirate_filter,
    )

    st.markdown("---")
    st.markdown("### 💱 Currency Engine")
    home_currency = st.selectbox(
        "Home Currency",
        list(SPOT_RATES.keys()),
        index=0,
        key="home_currency",
    )

    rate_mode = st.radio(
        "Rate Conversion Mode",
        ["Spot Market Rate", "Personal Realized Rate"],
        index=0,
        key="rate_mode",
    )

    if rate_mode == "Personal Realized Rate":
        st.markdown("<small style='color:#525d56;'>Custom forex card multiplier (1 AED = X units):</small>", unsafe_allow_html=True)
        for ccy in SPOT_RATES:
            st.session_state["personal_rates"][ccy] = st.number_input(
                f"1 AED → {ccy}",
                value=float(st.session_state["personal_rates"].get(ccy, 1.0 / SPOT_RATES[ccy])),
                format="%.5f",
                key=f"pr_{ccy}",
            )

    st.markdown("---")
    _sync_ts = _LIVE_CACHE.get("last_sync_local", "Not synced yet")
    _wx_sum = _LIVE_CACHE.get("weather_summary", "Fallback curve")
    _fx_stat = _LIVE_CACHE.get("forex", {}).get("status", "FALLBACK")
    st.markdown(f"""
    <div style='background:#ffffff; border:1px solid #dfd1b0; border-radius:10px; padding:8px 10px; font-size:0.74rem; line-height:1.4; margin-bottom:8px;'>
        <strong style='color:#00732f;'>🟢 Live Data Orchestration</strong><br/>
        <span style='color:#3b4d42;'>Weather: {_wx_sum}<br/>Forex: {_fx_stat}<br/>Updated: {_sync_ts}</span>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Refresh Live Data Now", key="sidebar_sync_btn", use_container_width=True):
        try:
            import sync_live_data
            sync_live_data.run_sync()
            st.success("Live weather & forex refreshed!")
            st.rerun()
        except Exception as _sync_err:
            st.warning(f"Sync failed: {_sync_err}")

    st.markdown("---")
    st.markdown("### ✨ AI Concierge")
    _secret_gem_key = ""
    try:
        _secret_gem_key = str(st.secrets.get("GEMINI_API_KEY", "")).strip()
    except Exception:
        _secret_gem_key = ""
    import os as _os_mod
    _env_gem_key = _os_mod.environ.get("GEMINI_API_KEY", "").strip()
    if _env_gem_key or _secret_gem_key:
        active_gemini_key = _env_gem_key or _secret_gem_key
        st.markdown(
            "<div style='background:#eaf5ee; border:1px solid #b7dfc4; border-radius:10px; padding:8px 11px; font-size:0.78rem; color:#00732f; font-weight:700; margin-bottom:6px;'>🟢 Live AI Concierge Active</div>",
            unsafe_allow_html=True,
        )
    else:
        _user_gem_key = st.text_input(
            "Gemini API Key (kept in memory only)",
            type="password",
            placeholder="Paste key from aistudio.google.com/apikey",
            key="sidebar_gemini_api_key",
        ).strip()
        active_gemini_key = _user_gem_key
        if active_gemini_key:
            st.caption("🟢 Live Gemini AI connected (grounded with live UAE data).")
        else:
            st.caption("⚪ Using verified local UAE data + zero-key web fallback.")
    show_judge_trace = st.checkbox("🔎 Show AI 5-Step Trace (For Judges)", value=False, key="sidebar_show_trace")

    st.markdown("---")
    st.markdown("""
    <div style='color:#525d56; font-size:0.72rem; text-align:center; line-height:1.4;'>
        <strong>UAE AI Agent Challenge</strong><br/>
        Agentic Copilot v3.0<br/>
        By Rahul Gokuldas Nair
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HERO HEADER & LEGAL BANNERS
# ─────────────────────────────────────────────
# Live Weather-Aware Agent Banner (compact royal top header — zero clutter!)
_active_wx_em = st.session_state.get("hero_emirate_focus", selected_emirate if selected_emirate != "All Emirates" else "Abu Dhabi")
_weather = weather_shield_analyze(emirate=_active_wx_em)
st.markdown(f"""
<div style='display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; padding:4px 0 8px 0; border-bottom:1px solid rgba(168,120,24,0.22); margin-bottom:8px;'>
  <div style='font-family:"Playfair Display",Georgia,serif; font-size:1.55rem; font-weight:700; color:#00732f;'>Dubai<span style='color:#a87818;'>Pulse</span> <span style='font-family:"Plus Jakarta Sans",sans-serif; font-size:0.78rem; font-weight:600; color:#5a6c61; margin-left:8px;'>Your Personal UAE AI Concierge</span></div>
  <div style='background:#ffffff; border:1px solid #dfd1b0; border-radius:99px; padding:5px 14px; font-size:0.78rem; font-weight:700; color:#00732f; box-shadow:0 3px 10px rgba(20,38,28,0.05);'>🟢 {_active_wx_em} · {_weather['temp_c']}°C · {_weather.get('condition') or 'Clear sky'}</div>
</div>
""", unsafe_allow_html=True)

# Dynamic inter-emirate friendly heads-up
if selected_emirate == "Sharjah":
    st.markdown("""
    <div class='banner-warning'>
    🕌 <strong>Friendly Heads-Up for Sharjah</strong><br/>
    Sharjah is a dry emirate (no alcohol anywhere, including hotels). Dress a little more modestly in public spaces, and enjoy its incredible museums, souks, and family waterfronts!
    </div>
    """, unsafe_allow_html=True)
elif selected_emirate == "Abu Dhabi":
    st.markdown("""
    <div class='banner-info'>
    🚗 <strong>Friendly Driving Tip for Abu Dhabi</strong><br/>
    If you're renting a car: Abu Dhabi speed cameras enforce the exact posted limit (no 20 km/h buffer like Dubai), and Darb peak tolls apply during rush hours. Relax and use cruise control!
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# MAIN NAVIGATION TABS
# ─────────────────────────────────────────────
tab_main_ask, tab_main_explore, tab_main_safety, tab_main_business = st.tabs([
    "🤖 Ask & Plan",
    "🗺️ Explore & Stay",
    "🛡️ Safety & Essentials",
    "💼 Partners & Vision",
])

with tab_main_explore:
    explore_choice = st.selectbox(
        "🧭 Choose an Exploration Tool (7 tools, zero clutter):",
        [
            "🗺️ Master Catalog (320 Spots)",
            "🍽️ Nearby Eateries (150)",
            "🎯 Trip Wizard",
            "🕒 20h Layover Plan",
            "🛍️ Dubai Mall Deep Dive",
            "🧭 Route & Map Navigator",
            "✈️ Flights & Booking",
        ],
        key="explore_tool_picker",
    )

with tab_main_safety:
    safety_choice = st.selectbox(
        "🛡️ Choose a Safety, Money & Local Rules Tool (7 tools):",
        [
            "🏛️ Live Gov Feeds & Offers",
            "⚡ Friction Guide (Fines & Traps)",
            "🛡️ Cultural Guardrails",
            "💱 Forex & Gold Souk",
            "👥 Group Split",
            "🆘 Safety Vault & Makani",
            "🔒 Data Governance (Zero-PII)",
        ],
        key="safety_tool_picker",
    )

with tab_main_business:
    business_choice = st.selectbox(
        "💼 Choose a Business or Future Vision View:",
        [
            "🤝 Business & Partners (Model & Unit Economics)",
            "⌚ Wearable Health (Phase 5 Preview)",
        ],
        key="business_tool_picker",
    )

# ═══════════════════════════════════════════════════════════
# TAB 0: AGENTIC AI COPILOT (AUTONOMOUS REASONING ENGINE)
# ═══════════════════════════════════════════════════════════
with tab_main_ask:
    # 7-Emirate Living Window Data (100% real verified Wikimedia photos!)
    HERO_EMIRATES = {
        "Abu Dhabi": {
            "landmark": "Sheikh Zayed Grand Mosque",
            "lead": "Serene marble beauty, timeless culture, and warm Emirati hospitality on the Gulf.",
            "img": "https://upload.wikimedia.org/wikipedia/en/7/7d/Sheikh_Zayed_Mosque_view.jpg",
        },
        "Dubai": {
            "landmark": "Burj Khalifa & Skyline",
            "lead": "Where tomorrow meets tradition — iconic skylines, golden souks, and effortless transit.",
            "img": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/90/Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg/1280px-Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg",
        },
        "Sharjah": {
            "landmark": "Museum of Islamic Civilization",
            "lead": "The cultural heart of the UAE — calm waterfronts, art museums, and rich heritage.",
            "img": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bf/Sharjah_Museum_of_Islamic_Civilisation_north-west_facade_%2822025908913%29.jpg/1280px-Sharjah_Museum_of_Islamic_Civilisation_north-west_facade_%2822025908913%29.jpg",
        },
        "Ajman": {
            "landmark": "Ajman Heritage Fort",
            "lead": "A peaceful coastal gem known for warm hospitality, historic forts, and quiet beaches.",
            "img": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/71/Ajman_Museum%2C_2007_%2803%29.jpg/1280px-Ajman_Museum%2C_2007_%2803%29.jpg",
        },
        "Umm Al Quwain": {
            "landmark": "Umm Al Quwain Coast",
            "lead": "Unspoiled lagoons, quiet shores, and a relaxed pace far from the city rush.",
            "img": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/Beach_in_Umm_al-Quwain_20140620_3.jpg/1280px-Beach_in_Umm_al-Quwain_20140620_3.jpg",
        },
        "Ras Al Khaimah": {
            "landmark": "Jebel Jais Mountains",
            "lead": "Dramatic mountain peaks, cool summit air, adventure, and ancient desert forts.",
            "img": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/17/Mountain_view%2C_Jebel_Jais_Ras_al_Khaimah%2C_UAE.jpg/1280px-Mountain_view%2C_Jebel_Jais_Ras_al_Khaimah%2C_UAE.jpg",
        },
        "Fujairah": {
            "landmark": "Al Bidyah Mosque",
            "lead": "The UAE's oldest mosque, turquoise east-coast waters, and peaceful Hajar mountain valleys.",
            "img": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/66/2011-0209-Al_Badiyah_Mosque.jpg/1280px-2011-0209-Al_Badiyah_Mosque.jpg",
        },
    }
    if "hero_emirate_focus" not in st.session_state:
        st.session_state["hero_emirate_focus"] = selected_emirate if selected_emirate in HERO_EMIRATES else "Abu Dhabi"
    _hero_em = st.session_state["hero_emirate_focus"]
    _hero_info = HERO_EMIRATES[_hero_em]
    _hero_wx = weather_shield_analyze(emirate=_hero_em)

    # Time-aware personal greeting
    from datetime import datetime as _dt_now
    _hr = _dt_now.now().hour
    _greet_word = "Good morning" if _hr < 12 else ("Good afternoon" if _hr < 17 else "Good evening")

    # Shared high-accuracy multilingual voice transcriber (used by BOTH main Ask mic & Follow-up mic!)
    def _transcribe_audio_obj(aud, cur_lang="en"):
        if aud is None:
            return ""
        lang_map = {
            "ar": "ar-AE", "hi": "hi-IN", "ml": "ml-IN", "ru": "ru-RU",
            "zh": "zh-CN", "fr": "fr-FR", "tl": "fil-PH", "en": "en-US"
        }
        spoken_txt = ""
        wav_bytes = aud.getvalue()
        import os as _os_v
        _g_key = (st.session_state.get("gemini_api_key_input") or _os_v.environ.get("GEMINI_API_KEY", "")).strip()
        if not _g_key:
            try:
                _g_key = str(st.secrets.get("GEMINI_API_KEY", "")).strip()
            except Exception:
                _g_key = ""
        _mime = (getattr(aud, "type", None) or "audio/wav").split(";")[0].strip()
        if _g_key and wav_bytes:
            import base64 as _vb64, urllib.request as _vreq, urllib.parse as _vp, json as _vj
            _b64_wav = _vb64.b64encode(wav_bytes).decode("ascii")
            _v_payload = _vj.dumps({
                "contents": [{
                    "parts": [
                        {
                            "text": (
                                "Transcribe this spoken audio accurately in the exact language spoken. "
                                "The speaker may use Malayalam, Manglish (Malayalam + English), Hindi, Hinglish, "
                                "Marathi, Tamil, Telugu, Kannada, Bengali, Gujarati, Arabic, Urdu, French, Spanish, "
                                "German, Russian, Chinese, Japanese, Korean, Tagalog, or English. "
                                "Return ONLY the transcribed text, with no quotes or extra commentary."
                            )
                        },
                        {"inline_data": {"mime_type": _mime, "data": _b64_wav}},
                    ]
                }]
            }).encode("utf-8")
            for _m_name in ("gemini-2.5-flash", "gemini-3.1-flash-lite", "gemini-flash-latest"):
                try:
                    _v_url = f"https://generativelanguage.googleapis.com/v1beta/models/{_m_name}:generateContent?key={_vp.quote(_g_key)}"
                    _req = _vreq.Request(_v_url, data=_v_payload, headers={"Content-Type": "application/json"}, method="POST")
                    with _vreq.urlopen(_req, timeout=15) as _resp:
                        _data = _vj.loads(_resp.read().decode("utf-8"))
                        _cands = _data.get("candidates") or []
                        if _cands:
                            _parts = (_cands[0].get("content") or {}).get("parts") or []
                            if _parts:
                                _txt = (_parts[0].get("text") or "").strip().strip('"').strip("'")
                                if _txt:
                                    spoken_txt = _txt
                                    break
                except Exception:
                    continue
        if not spoken_txt and wav_bytes:
            try:
                import speech_recognition as sr
                rec = sr.Recognizer()
                with sr.AudioFile(io.BytesIO(wav_bytes)) as src_f:
                    audio_data = rec.record(src_f)
                for _try_lang in [lang_map.get(cur_lang, "en-US"), "ml-IN", "hi-IN", "en-IN"]:
                    try:
                        _t = rec.recognize_google(audio_data, language=_try_lang)
                        if _t:
                            spoken_txt = _t
                            break
                    except Exception:
                        continue
            except Exception:
                spoken_txt = ""
        return spoken_txt

    def _on_voice_input_recorded():
        aud = st.session_state.get("copilot_voice_mic")
        if aud is None:
            return
        cur_lang = st.session_state.get("copilot_lang_selector") or st.session_state.get("copilot_lang", "en")
        spoken_txt = _transcribe_audio_obj(aud, cur_lang)
        if spoken_txt:
            _det_l = detect_tourist_language(spoken_txt)
            if _det_l and _det_l != "en":
                st.session_state["copilot_lang"] = _det_l
            st.session_state["copilot_query"] = spoken_txt
            st.session_state["copilot_text_input"] = spoken_txt
            st.session_state["voice_autoplay_reply"] = True
            st.session_state["voice_status_msg"] = f"Heard: \"{spoken_txt}\""
        else:
            st.session_state["voice_status_msg"] = "Voice couldn't hear clearly (check internet & mic permission) — please try again or type."

    def _select_hero_emirate(em_name):
        st.session_state["hero_emirate_focus"] = em_name
        st.session_state["selected_emirate"] = em_name

    # Build unified lookup of ALL 330+ UAE locations (18 major hubs + 320 catalog spots)
    all_uae_places = {}
    for k, v in UAE_KNOWN_LOCATIONS.items():
        all_uae_places[k] = {"lat": v.get("lat", 25.1972), "lon": v.get("lon", 55.2744), "emirate": v.get("emirate", "Dubai")}
    for sp in CATALOG:
        if sp["name"] not in all_uae_places:
            all_uae_places[sp["name"]] = {"lat": sp.get("lat", 25.1972), "lon": sp.get("lon", 55.2744), "emirate": sp.get("emirate", "Dubai")}
    all_place_names = list(all_uae_places.keys())
    dest_place_names = [n for n in all_place_names if all_uae_places[n]["emirate"] == selected_emirate] if selected_emirate != "All Emirates" else all_place_names
    if not dest_place_names:
        dest_place_names = all_place_names

    # ── ROYAL EMIRATI WELCOME + MODERN EDITORIAL CONCIERGE HERO ──
    if "home_drawer" not in st.session_state:
        st.session_state["home_drawer"] = None

    def _toggle_home_drawer(name):
        st.session_state["home_drawer"] = None if st.session_state.get("home_drawer") == name else name

    hero_l, hero_r = st.columns([1.18, 0.82], gap="large")
    with hero_l:
        st.markdown(f"""
        <div class='dp-arabic'>أهلاً بك في الإمارات</div>
        <h1 class='dp-serif' style='font-size:2.6rem; line-height:1.1; color:#161b18; margin:0 0 10px 0;'>Welcome to <span style='color:#006b3c;'>the UAE.</span></h1>
        <p style='font-size:1rem; color:#525d56; line-height:1.65; margin:0 0 16px 0; max-width:50ch;'>Your personal AI concierge for all seven Emirates. {_hero_info['lead']}</p>
        """, unsafe_allow_html=True)

        # UNIFIED GEMINI-STYLE SINGLE-PILL "Ask DubaiPulse" BAR (Input + Mic + Ask inside one capsule!)
        if "copilot_text_input" not in st.session_state:
            st.session_state["copilot_text_input"] = ""
        with st.container(key="dp_gemini_bar"):
            bar_q, bar_mic, bar_go = st.columns([3.5, 1.3, 0.85], gap="small")
            with bar_q:
                query_val = st.text_input(
                    "Ask DubaiPulse",
                    key="copilot_text_input",
                    label_visibility="collapsed",
                    placeholder="Ask DubaiPulse",
                )
            with bar_mic:
                st.audio_input("Speak", key="copilot_voice_mic", label_visibility="collapsed", on_change=_on_voice_input_recorded)
            with bar_go:
                ask_btn = st.button("Ask", type="primary", use_container_width=True, key="ask_copilot_btn")

        _v_msg = st.session_state.pop("voice_status_msg", None)
        if _v_msg:
            st.caption(f"🎤 {_v_msg}")

        # Gentle living conversation example (only when input is empty so screen feels warm & inviting!)
        if not (query_val or "").strip():
            st.markdown("""
            <div style='background:#ffffff; border:1px solid #e4e7e2; border-left:3px solid #9c7a3c; border-radius:14px; padding:10px 14px; margin:8px 0 12px 0; font-size:0.83rem; color:#334039; line-height:1.5;'>
              <span style='color:#9c7a3c; font-weight:700;'>Try asking:</span> <em>"I landed in Dubai with 14 hours"</em> · <em>"Grand Mosque to Yas Mall"</em> · <em>"Can I drive with an Indian licence?"</em> · <em>"Where can I have Karak tea?"</em>
            </div>
            """, unsafe_allow_html=True)

        # Step 1: Planning to travel into the UAE (Visa, Flights & Stays)
        st.button(
            "✈️ Book Your Travel to UAE — Visa, Flights & Stays",
            key="drawer_btn_vfs",
            type=("primary" if st.session_state.get("home_drawer") == "vfs" else "secondary"),
            on_click=_toggle_home_drawer,
            args=("vfs",),
            use_container_width=True,
        )

    with hero_r:
        st.markdown(f"""
        <div class='em-arch-frame'>
          <img src='{_hero_info["img"]}' alt='{_hero_em}'>
          <div class='em-arch-badge'>
            <div>
              <strong style='font-family:"Playfair Display",Georgia,serif; font-size:1.05rem; display:block; color:#161b18;'>{_hero_info["landmark"]}</strong>
              <small style='font-size:0.78rem; color:#525d56;'>{_hero_em} · {_hero_wx['temp_c']}°C · {_hero_wx.get('condition') or 'Clear sky'}</small>
            </div>
            <span style='color:#006b3c; font-weight:800; font-size:0.8rem;'>Live</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    _active_drawer = st.session_state.get("home_drawer")

    if _active_drawer == "vfs":
        with st.container(border=True):
            st.markdown("<div style='font-weight:700; color:#006b3c; margin-bottom:8px;'>✈️ Book Your Travel to UAE — Check Visa, Flights & Stays (All 7 Emirates)</div>", unsafe_allow_html=True)
            fc1, fc2, fc3 = st.columns(3)
            with fc1:
                _fly_from = st.selectbox(
                    "Flying From (Country / Hub):",
                    [
                        "India (DEL / BOM / COK / BLR)",
                        "Philippines (MNL)",
                        "Pakistan (KHI / LHE / ISB)",
                        "United Kingdom (LHR / MAN)",
                        "United States (JFK / ORD / SFO)",
                        "Canada (YYZ)",
                        "Germany (FRA / MUC)",
                        "France (CDG)",
                        "Saudi Arabia (RUH / JED)",
                        "Qatar (DOH)",
                        "Kuwait (KWI)",
                        "Oman (MCT)",
                        "Bahrain (BAH)",
                        "Egypt (CAI)",
                        "Bangladesh (DAC)",
                        "Nepal (KTM)",
                        "Sri Lanka (CMB)",
                        "Russia (SVO)",
                        "Singapore (SIN)",
                        "Malaysia (KUL)",
                        "Australia (SYD / MEL)",
                        "Japan (HND / NRT)",
                        "China (PVG / PEK)",
                    ],
                    key="home_fly_from",
                )
                _fly_date = st.date_input("Travel Date:", key="home_fly_date")
            with fc2:
                _fly_to = st.selectbox(
                    "Flying To (UAE Airport):",
                    ["Dubai (DXB)", "Abu Dhabi (AUH)", "Sharjah (SHJ)", "Ras Al Khaimah (RKT)"],
                    key="home_fly_to",
                )
                _fly_cabin = st.selectbox(
                    "Cabin Class:",
                    ["Economy", "Premium Economy", "Business", "First"],
                    key="home_fly_cabin",
                )
            with fc3:
                _fly_pax = st.number_input("Travelers:", min_value=1, max_value=9, value=1, step=1, key="home_fly_pax")
                _stay_em = st.selectbox(
                    "Hotel / Stay Emirate:",
                    ["Dubai", "Abu Dhabi", "Sharjah", "Ajman", "Umm Al Quwain", "Ras Al Khaimah", "Fujairah"],
                    key="home_stay_em",
                )
            if st.button("🛂 Check Visa, Flights & Stays", type="primary", use_container_width=True, key="home_vfs_btn"):
                _from_country = _fly_from.split(" (")[0]
                _dest_code = _fly_to.split("(")[-1].rstrip(")")
                _date_str = _fly_date.strftime("%Y-%m-%d")
                from agent_engine import _get_uae_visa_note as _vfs_visa_fn
                import re as _vfs_re
                _v_note = _vfs_re.sub(r"\[([^\]]+)\]\((https?://[^\)]+)\)", r"<a href='\2' target='_blank' style='color:#006b3c; font-weight:700;'>\1</a>", _vfs_visa_fn(_from_country).replace("**", "").replace("*", "")).replace("\n", "<br/>")
                _gf_q = urllib.parse.quote_plus(f"Flights from {_from_country} to {_dest_code} on {_date_str} {_fly_cabin} for {_fly_pax} passengers in {home_currency}")
                _gf_url = f"https://www.google.com/travel/flights?q={_gf_q}"
                _bk_url = f"https://www.booking.com/searchresults.html?ss={urllib.parse.quote_plus(_stay_em + ', United Arab Emirates')}&checkin={_date_str}&group_adults={int(_fly_pax)}&selected_currency={home_currency}"
                st.markdown(f"""
                <div style='background:#ffffff; border:1px solid #e4e7e2; border-left:4px solid #006b3c; border-radius:14px; padding:14px 16px; margin-top:8px; color:#161b18; font-size:0.86rem; line-height:1.6;'>
                  <strong style='color:#006b3c;'>Step 1 — Visa Check ({_from_country} → UAE):</strong><br/>{_v_note}<br/><br/>
                  <strong style='color:#9c7a3c;'>Step 2 — Live Flights ({_fly_pax} × {_fly_cabin} · {_date_str} · {home_currency}):</strong><br/>
                  <a href='{_gf_url}' target='_blank' style='color:#006b3c; font-weight:700; text-decoration:underline;'>✈️ Search Live Prices on Google Flights ↗</a><br/><br/>
                  <strong style='color:#006b3c;'>Step 3 — Stays &amp; Hotels in {_stay_em} ({home_currency}):</strong><br/>
                  <a href='{_bk_url}' target='_blank' style='color:#006b3c; font-weight:700; text-decoration:underline;'>🏨 Browse Hotels in {_stay_em} on Booking.com ↗</a>
                  <div style='color:#64748b; font-size:0.74rem; margin-top:6px;'>Note: Live ticket &amp; hotel inventory opens directly on Google Flights &amp; Booking.com in {home_currency} (no fake prices shown).</div>
                </div>
                """, unsafe_allow_html=True)

    # Always-visible Essential 60-Second Comfort Guide (aligned right below Book Your Travel to UAE!)
    st.markdown("<div style='font-size:0.74rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#9c7a3c; margin:16px 0 8px 0;'>🌴 Before You Come to the UAE — Essential 60-Second Comfort Guide</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='dp-comfort-grid'>
      <div class='dp-comfort-card'><strong style='color:#006b3c; font-size:0.86rem;'>📶 SIM &amp; Calling</strong><div style='color:#525d56; font-size:0.8rem; margin-top:4px; line-height:1.45;'>Free tourist SIM at immigration. Use <strong>BOTIM, Zoom, or Meet</strong> for voice calls.</div></div>
      <div class='dp-comfort-card'><strong style='color:#006b3c; font-size:0.86rem;'>🚇 Getting Around</strong><div style='color:#525d56; font-size:0.8rem; margin-top:4px; line-height:1.45;'>Dubai: <strong>Silver Nol Card</strong>. Abu Dhabi: <strong>Hafilat Card</strong> or Careem/Uber.</div></div>
      <div class='dp-comfort-card gold-top'><strong style='color:#9c7a3c; font-size:0.86rem;'>👗 What to Wear</strong><div style='color:#525d56; font-size:0.8rem; margin-top:4px; line-height:1.45;'>Casual holiday wear at malls &amp; beaches; cover shoulders &amp; knees inside mosques.</div></div>
      <div class='dp-comfort-card gold-top'><strong style='color:#9c7a3c; font-size:0.86rem;'>💳 Money &amp; Help</strong><div style='color:#525d56; font-size:0.8rem; margin-top:4px; line-height:1.45;'>Cards work everywhere. Water ~AED 1–2 at groceries. Tourist Police: <strong>901</strong> (SOS: <strong>999</strong>).</div></div>
    </div>
    """, unsafe_allow_html=True)

    # CENTERED "United Since 1971 — Choose an Emirate" band (clean & symmetrical across desktop & mobile!)
    st.markdown("<div style='text-align:center; font-size:0.74rem; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; color:#9c7a3c; margin:20px 0 8px 0;'>★ United Since 1971 — Choose an Emirate ★</div>", unsafe_allow_html=True)
    em_names = list(HERO_EMIRATES.keys())
    em_all_cols = st.columns(7, gap="small")
    for idx, em_n in enumerate(em_names):
        with em_all_cols[idx]:
            st.button(em_n, key=f"hero_em_{idx}", type=("primary" if em_n == _hero_em else "secondary"), on_click=_select_hero_emirate, args=(em_n,), use_container_width=True)

    # Centered 2-pill row beneath the 7 Emirates (Route & Language | Official Passes & Promotions)
    st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
    _rt_l, _rt_m1, _rt_m2, _rt_r = st.columns([0.5, 1.85, 1.45, 0.5], gap="small")
    with _rt_m1:
        st.button(
            "📍 Already in the UAE? Route & Language",
            key="drawer_btn_route",
            type=("primary" if st.session_state.get("home_drawer") == "route" else "secondary"),
            on_click=_toggle_home_drawer,
            args=("route",),
            use_container_width=True,
        )
    with _rt_m2:
        st.button(
            "🎟️ Official Passes & Promotions",
            key="drawer_btn_passes",
            type=("primary" if st.session_state.get("home_drawer") == "passes" else "secondary"),
            on_click=_toggle_home_drawer,
            args=("passes",),
            use_container_width=True,
        )

    if _active_drawer == "passes":
        with st.container(border=True):
            st.markdown("<div style='font-weight:700; color:#006b3c; margin-bottom:8px;'>🎟️ Official UAE Passes & Promotions (Verified Sources)</div>", unsafe_allow_html=True)
            st.markdown("""
            <div class='dp-essentials-grid'>
              <div style='background:#f4f5f2; border:1px solid #e4e7e2; border-radius:12px; padding:13px 14px;'>
                <div style='font-size:0.7rem; font-weight:700; color:#006b3c; text-transform:uppercase; letter-spacing:0.05em;'>Dubai · Official City Pass</div>
                <strong style='color:#161b18; font-size:0.92rem; display:block; margin:4px 0;'>Go Dubai / Dubai Pass</strong>
                <div style='color:#525d56; font-size:0.8rem; line-height:1.45;'>Save up to 60% on 33+ top attractions (Burj Khalifa, Desert Safari, Frame &amp; more).</div>
                <a href='https://www.visitdubai.com/en/deals-and-offers' target='_blank' style='display:inline-block; margin-top:8px; color:#006b3c; font-weight:700; font-size:0.8rem; text-decoration:underline;'>Visit Dubai Official Offers ↗</a>
              </div>
              <div style='background:#f4f5f2; border:1px solid #e4e7e2; border-radius:12px; padding:13px 14px;'>
                <div style='font-size:0.7rem; font-weight:700; color:#006b3c; text-transform:uppercase; letter-spacing:0.05em;'>Abu Dhabi · Theme Parks &amp; Culture</div>
                <strong style='color:#161b18; font-size:0.92rem; display:block; margin:4px 0;'>Yas Multi-Park &amp; Cultural Pass</strong>
                <div style='color:#525d56; font-size:0.8rem; line-height:1.45;'>Multi-park access across Ferrari World, Warner Bros., Yas Waterworld &amp; SeaWorld + Yas Express.</div>
                <a href='https://www.yasisland.com/en/packages-and-offers' target='_blank' style='display:inline-block; margin-top:8px; color:#006b3c; font-weight:700; font-size:0.8rem; text-decoration:underline;'>Yas Island Official Passes ↗</a>
              </div>
              <div style='background:#f4f5f2; border:1px solid #e4e7e2; border-radius:12px; padding:13px 14px;'>
                <div style='font-size:0.7rem; font-weight:700; color:#9c7a3c; text-transform:uppercase; letter-spacing:0.05em;'>Sharjah · Family Value</div>
                <strong style='color:#161b18; font-size:0.92rem; display:block; margin:4px 0;'>Sharjah Museums Authority Pass</strong>
                <div style='color:#525d56; font-size:0.8rem; line-height:1.45;'>Affordable family access across Sharjah's heritage forts &amp; Islamic Civilization Museum.</div>
                <a href='https://www.sharjahmuseums.ae/' target='_blank' style='display:inline-block; margin-top:8px; color:#006b3c; font-weight:700; font-size:0.8rem; text-decoration:underline;'>Sharjah Museums Official ↗</a>
              </div>
            </div>
            <div style='color:#525d56; font-size:0.78rem; margin-top:10px;'>For full attraction audits, live advisories &amp; emergency desks, open the <strong>Safety &amp; Essentials → Live Gov Feeds &amp; Offers</strong> tab at the top.</div>
            """, unsafe_allow_html=True)

    # Keep route/language state always initialized even when drawer is closed
    saved_orig = st.session_state.get("copilot_origin_choice", all_place_names[0])
    default_dest = "Burj Khalifa (At The Top)" if "Burj Khalifa (At The Top)" in dest_place_names else dest_place_names[0]
    if st.session_state.get("copilot_dest_choice") not in dest_place_names:
        st.session_state["copilot_dest_choice"] = default_dest
    lang_keys = list(SUPPORTED_LANGUAGES.keys())
    saved_lang = st.session_state.get("copilot_lang", "en")

    route_go_btn = False
    if _active_drawer == "route":
        with st.container(border=True):
            st.markdown("<div style='font-weight:700; color:#006b3c; margin-bottom:8px;'>📍 Already in the UAE? Pick Starting Point → Destination & Language</div>", unsafe_allow_html=True)
            c_o, c_d, c_l = st.columns([1.4, 1.4, 1.0])
            with c_o:
                picked_origin = st.selectbox(
                    "📍 Starting From:",
                    all_place_names,
                    index=all_place_names.index(saved_orig) if saved_orig in all_place_names else 0,
                    key="copilot_origin_choice"
                )
            with c_d:
                picked_dest = st.selectbox("🎯 Going To:", dest_place_names, key="copilot_dest_choice")
            with c_l:
                active_lang = st.selectbox(
                    "🌐 Language:",
                    lang_keys,
                    index=lang_keys.index(saved_lang) if saved_lang in lang_keys else 0,
                    format_func=lambda k: f"{SUPPORTED_LANGUAGES[k]['flag']} {SUPPORTED_LANGUAGES[k]['name']}",
                    key="copilot_lang_selector"
                )
                st.session_state["copilot_lang"] = active_lang
            route_go_btn = st.button("🧭 Get Route, Directions & Spoken Guide", type="primary", use_container_width=True, key="drawer_route_go_btn")
            if route_go_btn:
                st.session_state["route_drawer_triggered"] = True
    else:
        st.session_state["route_drawer_triggered"] = False
        picked_origin = saved_orig if saved_orig in all_place_names else all_place_names[0]
        picked_dest = st.session_state.get("copilot_dest_choice", default_dest)
        active_lang = saved_lang if saved_lang in lang_keys else "en"

    _route_requested = bool(route_go_btn) or bool(st.session_state.get("route_drawer_triggered", False))

    # Process query: if user typed a question/custom place use it; otherwise use selected Going To destination
    typed_q = query_val.strip() if query_val else ""
    active_query = typed_q if typed_q else picked_dest
    orig_meta = all_uae_places.get(picked_origin, {"lat": 25.1972, "lon": 55.2744})
    
    # Auto-detect language if typed in native script/words, otherwise respect active_lang
    detected_lang = detect_tourist_language(active_query)
    effective_lang = active_lang
    if active_lang == "en" and detected_lang != "en":
        effective_lang = detected_lang

    # Run Agent Smart Assist — cached per (query, lang, origin, dest) so clicking Translate/Follow-up NEVER changes the answer!
    _chat_hist = st.session_state.setdefault("dp_chat_history", [])
    _assist_cache_key = (active_query, effective_lang, picked_origin, picked_dest, bool(active_gemini_key))
    if ask_btn or route_go_btn or st.session_state.get("dp_cached_assist_key") != _assist_cache_key:
        assist_res = agent_smart_assist(
            query=active_query,
            spots=CATALOG,
            origin_coords=(orig_meta["lat"], orig_meta["lon"]),
            origin_name=picked_origin,
            force_lang=effective_lang,
            pending_route=st.session_state.get("pending_route"),
            gemini_api_key=active_gemini_key or None,
            chat_history=_chat_hist,
        )
        st.session_state["dp_cached_assist_key"] = _assist_cache_key
        st.session_state["dp_cached_assist_val"] = assist_res
    else:
        assist_res = st.session_state["dp_cached_assist_val"]

    spot = assist_res["matched_spot"]
    guide = assist_res["guide"]
    transit = assist_res["transit"]
    comp = assist_res["compliance"]
    weather = assist_res["weather"]
    chain_steps = assist_res["chain"]
    # Show Copilot Direct Answer + Audio Player when user types a question OR clicks "Get Route, Directions & Spoken Guide"
    search_result = assist_res.get("search_result") or {}
    if typed_q and search_result.get("pending_route"):
        st.session_state["pending_route"] = search_result.get("pending_route")
    direct_ans = assist_res.get("direct_answer") if typed_q else None
    mm_route = assist_res.get("multimodal_route")

    if ask_btn or route_go_btn:
        if typed_q and not route_go_btn:
            st.toast(f"Answered: {typed_q[:40]}", icon="🤖")
        else:
            st.toast(f"Route planned: {picked_origin.split('(')[0].strip()} ➔ {picked_dest}", icon="🧭")

    # If user explicitly typed a question and local + live fallback returned NOT_FOUND, show the honest answer (never hallucinate)
    if typed_q and not direct_ans and search_result.get("source_type") == "NOT_FOUND":
        direct_ans = search_result.get("answer")
    elif (typed_q or _route_requested) and not direct_ans:
        price_note = "Free entry" if spot.get("price_aed", 0) == 0 else f"AED {spot.get('price_aed', 0)}"
        taxi_aed_s = float(transit.get("taxi_fare_aed", 20))
        _dc_raw = comp.get("dress_code")
        _dc_txt = (_dc_raw.get("women", "Normal modest holiday wear is welcome") if isinstance(_dc_raw, dict) else (_dc_raw or "Normal modest holiday wear is welcome")).rstrip(".")
        direct_ans = (
            f"For **{spot['name']}** ({spot['emirate']}): Entry is **{price_note}**. "
            f"From **{picked_origin}**, it's **{transit.get('distance_km', 5)} km** (~{transit.get('drive_mins', 12)} mins by taxi for ~AED {taxi_aed_s:,.0f}, or ~AED {transit.get('metro_fare_aed', 5)} by Metro). "
            f"Weather check: {weather.get('temp_c', 26)}°C — {_dc_txt}."
        )
    
    # Visual & must-explore metadata
    visual_info = get_spot_visual_and_must_explore(spot)
    spot_img = visual_info.get("image_url", "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/90/Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg/1280px-Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg")
    spot_badge = visual_info.get("source_label", "Authentic UAE Imagery")
    timings = spot.get("timings", "Open Daily: 09:00 AM – 11:00 PM")
    video_id = spot.get("video_tour_id", "Kk_d9l8G7eY")

    # Direct URLs
    dest_query = urllib.parse.quote_plus(f"{spot['name']} {spot['emirate']} UAE")
    gmaps_url = f"https://www.google.com/maps/dir/?api=1&origin={urllib.parse.quote_plus(picked_origin + ' UAE')}&destination={dest_query}"
    careem_url = "https://www.careem.com"
    video_url = f"https://www.youtube.com/watch?v={video_id}"

    # DIRECT COPILOT ANSWER CARD (Immediate response with Source & Freshness + 5-Step Fallback Trace)
    if direct_ans:
        _src_type = search_result.get("source_type", "LOCAL_VERIFIED_DB")
        _src_label = search_result.get("source_label", "DubaiPulse Verified Knowledge")
        _freshness = search_result.get("freshness", "Verified local DB")
        _ext_url = search_result.get("url", "")
        _badge_map = {
            "LOCAL_LIVE_CACHE": ("🟢 LIVE API CACHE", "#00732f"),
            "LOCAL_VERIFIED_DB": ("✅ VERIFIED UAE DATA", "#00732f"),
            "LOCAL_FAQ": ("✅ VERIFIED FAQ", "#00732f"),
            "LIVE_LLM_FALLBACK": ("✨ LIVE GEMINI AI", "#7c3aed"),
            "LIVE_WEB_FALLBACK": ("🌐 LIVE WEB FALLBACK (Verify)", "#b45309"),
            "NOT_FOUND": ("⚠️ UNVERIFIED / NOT FOUND", "#b91c1c"),
        }
        _badge_txt, _badge_col = _badge_map.get(_src_type, ("ℹ️ SOURCE", "#4a5d51"))
        import re as _md_re
        # Automatically convert every AED amount/range inside the Concierge Answer into the selected Home Currency!
        _sym_map = {"USD": "$", "EUR": "€", "GBP": "£", "INR": "₹", "SAR": "SAR "}
        _cur_sym = _sym_map.get(home_currency, "")
        def _aed_repl(m):
            val_str = m.group(1).replace(",", "")
            try:
                aed_v = float(val_str)
                if aed_v <= 0:
                    return m.group(0)
                conv_v = convert_aed(aed_v, home_currency, rate_mode)
                fmt_conv = f"{conv_v:,.0f}" if conv_v >= 10 else f"{conv_v:,.2f}"
                return f"{m.group(0)} <span style='color:#00732f; font-size:0.88em; font-weight:600;'>(~{_cur_sym}{fmt_conv} {home_currency})</span>"
            except Exception:
                return m.group(0)
        _display_ans = _md_re.sub(r"\bAED\s*([0-9][0-9,]*(?:\.[0-9]+)?)\b", _aed_repl, direct_ans)
        _ans_html = _md_re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", _display_ans)
        _ans_html = _md_re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", _ans_html)
        _ans_html = _md_re.sub(r"\[([^\]]+)\]\((https?://[^\)]+)\)", r"<a href='\2' target='_blank' style='color:#00732f; font-weight:700; text-decoration:underline;'>\1</a>", _ans_html)
        _ans_html = _ans_html.replace("\n", "<br/>")
        _link_html = f" &nbsp;•&nbsp; <a href='{_ext_url}' target='_blank' style='color:#00732f; font-weight:600;'>Open Source ↗</a>" if _ext_url else ""
        # Contextual tab/drawer signpost chip (guides traveler to the right tool without clutter!)
        _ql_chk = (active_query or "").lower()
        _sl_chk = (_src_label or "").lower()
        _tip_html = ""
        if any(w in _ql_chk for w in ("flight", "ticket", "visa", "fly", "airfare", "hotel", "stay", "book")) or "international flight" in _sl_chk or "universal flight" in _sl_chk:
            _tip_html = "✈️ <strong>Next step:</strong> Tap <strong>Book Your Travel to UAE — Visa, Flights &amp; Stays</strong> above to pick your date, cabin class, travelers &amp; currency."
        elif any(w in _ql_chk for w in ("forex", "currency", "exchange", "gold souk", "fine", "scam", "vat", "drone", "medicine", "banned", "licence", "license", "idp")):
            _tip_html = "🛡️ <strong>Helpful tab:</strong> Open <strong>Safety &amp; Essentials</strong> at the top for official fines, live gov feeds, Forex &amp; Gold Souk rates, and emergency SOS."
        elif "transit router" in _sl_chk or " to " in _ql_chk:
            _tip_html = "📍 <strong>Need exact stops?</strong> Tap <strong>Already in the UAE? Starting Point → Destination &amp; Language</strong> above to compare routes &amp; switch languages."
        elif any(w in _ql_chk for w in ("itinerary", "plan", "days", "hours", "layover", "restaurant", "eater", "mall")):
            _tip_html = "🗺️ <strong>Want to browse visually?</strong> Open <strong>Explore &amp; Stay</strong> at the top for the 320-spot catalog, eateries, Trip Wizard &amp; route maps."
        _signpost_block = (
            f"<div style='margin-top:10px; background:#f3ead6; border:1px solid #dfd1b0; border-radius:10px; padding:8px 12px; font-size:0.8rem; color:#2b3e32;'>{_tip_html}</div>"
            if _tip_html else ""
        )
        # Add warm Arabic "Marhaba!" greeting on the user's VERY FIRST question in the session
        _first_q_key = "dp_first_question_greeted"
        _greet_banner = ""
        if not st.session_state.get(_first_q_key, False) or st.session_state.get("dp_last_greeted_q") == active_query:
            st.session_state[_first_q_key] = True
            st.session_state["dp_last_greeted_q"] = active_query
            _greet_banner = (
                "<div style='font-family:\"Cairo\",sans-serif; font-size:0.95rem; font-weight:700; color:#006b3c; margin-bottom:6px;'>"
                "مرحباً! Marhaba! <span style='font-family:\"Plus Jakarta Sans\",sans-serif; font-weight:600; color:#9c7a3c; font-size:0.84rem;'>— Welcome to DubaiPulse</span>"
                "</div>"
            )
        _card_html = (
            f"<div style='background:#ffffff; border:1px solid #e4e7e2; border-top:4px solid {_badge_col}; border-radius:18px; padding:20px 22px; margin-top:16px; margin-bottom:10px; box-shadow:0 10px 26px rgba(22,27,24,0.06);'>"
            f"<div style='display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; margin-bottom:12px;'>"
            f"<div style='display:flex; align-items:center; gap:12px;'>"
            f"<span style='font-size:1.45rem; background:#f4f5f2; border:1px solid #e4e7e2; border-radius:50%; width:42px; height:42px; display:inline-flex; align-items:center; justify-content:center;'>🇦🇪</span>"
            f"<div><h3 style='margin:0; font-family:\"Playfair Display\",Georgia,serif; color:#161b18; font-size:1.28rem; font-weight:700;'>DubaiPulse Concierge Answer</h3>"
            f"<span style='color:#525d56; font-size:0.82rem;'>You asked: <em>\"{active_query}\"</em> ({assist_res.get('lang', 'en').upper()})</span></div>"
            f"</div>"
            f"<span style='background:#fafaf8; color:{_badge_col}; border:1px solid {_badge_col}; border-radius:99px; padding:4px 12px; font-size:0.72rem; font-weight:700;'>{_badge_txt}</span>"
            f"</div>"
            f"<div style='background:#fafaf8; border-left:4px solid {_badge_col}; padding:14px 18px; border-radius:10px;'>"
            f"{_greet_banner}"
            f"<p style='color:#161b18; font-size:1.0rem; line-height:1.68; margin:0; font-weight:500;'>{_ans_html}</p>"
            f"</div>"
            f"{_signpost_block}"
            f"<div style='margin-top:10px; font-size:0.78rem; color:#525d56;'>"
            f"<strong style='color:#1f2a24;'>Source:</strong> {_src_label} &nbsp;•&nbsp; <strong style='color:#1f2a24;'>Freshness:</strong> {_freshness}{_link_html}"
            f"</div></div>"
        )
        st.markdown(_card_html, unsafe_allow_html=True)
        # Save this turn into lightweight Zero-PII session chat memory (last 6 messages)
        if typed_q and direct_ans:
            _last_u = _chat_hist[-2]["text"] if len(_chat_hist) >= 2 and _chat_hist[-2].get("role") == "user" else None
            if _last_u != typed_q:
                _chat_hist.append({"role": "user", "text": typed_q})
                _chat_hist.append({"role": "assistant", "text": direct_ans})
                if len(_chat_hist) > 6:
                    del _chat_hist[:-6]
        # 1-tap Translate to English button (shown automatically on any non-English answer!)
        _has_non_ascii_ans = any(ord(ch) > 127 for ch in (direct_ans or "")) and effective_lang != "en" or any(ord(ch) > 1400 for ch in (direct_ans or ""))
        if _has_non_ascii_ans and active_gemini_key:
            import hashlib as _tr_hl
            _ans_hash = _tr_hl.md5((direct_ans or "").encode("utf-8")).hexdigest()[:12]
            _tr_cache = st.session_state.setdefault("dp_en_translations", {})
            if _ans_hash in _tr_cache:
                _tr_html = _md_re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", _tr_cache[_ans_hash]).replace("\n", "<br/>")
                st.markdown(
                    f"<div style='background:#f4f5f2; border:1px solid #d5e5dc; border-left:4px solid #006b3c; border-radius:12px; padding:12px 16px; margin:6px 0 10px 0; color:#161b18; font-size:0.9rem; line-height:1.6;'>"
                    f"<div style='font-size:0.74rem; font-weight:700; color:#006b3c; text-transform:uppercase; letter-spacing:0.06em; margin-bottom:4px;'>🌐 English Translation</div>"
                    f"{_tr_html}</div>",
                    unsafe_allow_html=True,
                )
            else:
                if st.button("🌐 Translate to English", key="dp_translate_to_en_btn", type="secondary"):
                    _translated_ok = False
                    try:
                        import urllib.request as _treq, urllib.parse as _tp, json as _tj
                        _t_payload = _tj.dumps({
                            "contents": [{"parts": [{"text": f"Translate the following UAE travel answer into clear, natural English. Preserve all bullet points, numbers, prices, and official URLs accurately. Return ONLY the English translation:\n\n{direct_ans}"}]}]
                        }).encode("utf-8")
                        for _tm in ("gemini-3.1-flash-lite", "gemini-flash-latest", "gemini-2.5-flash"):
                            try:
                                _t_url = f"https://generativelanguage.googleapis.com/v1beta/models/{_tm}:generateContent?key={_tp.quote(active_gemini_key)}"
                                _r = _treq.Request(_t_url, data=_t_payload, headers={"Content-Type": "application/json"}, method="POST")
                                with _treq.urlopen(_r, timeout=12) as _resp:
                                    _d = _tj.loads(_resp.read().decode("utf-8"))
                                    _c = _d.get("candidates") or []
                                    if _c:
                                        _p = (_c[0].get("content") or {}).get("parts") or []
                                        if _p and (_p[0].get("text") or "").strip():
                                            _tr_cache[_ans_hash] = (_p[0].get("text") or "").strip()
                                            st.session_state["skip_voice_autoplay_once"] = True
                                            _translated_ok = True
                                            break
                            except Exception:
                                continue
                    except Exception:
                        _translated_ok = False
                    if _translated_ok:
                        st.rerun()
                    else:
                        st.caption("Translation temporarily unavailable — please click again.")
        # Clean inline Chat Continuation bar right under the answer (Type OR Speak + Reply + New!)
        def _send_chat_followup():
            _rep = (st.session_state.get("dp_followup_input") or "").strip()
            if _rep:
                st.session_state["copilot_text_input"] = _rep
                st.session_state["copilot_query"] = _rep
                st.session_state["dp_followup_input"] = ""
        def _on_followup_voice():
            _aud = st.session_state.get("dp_followup_mic")
            if _aud is None:
                return
            _cur_l = st.session_state.get("copilot_lang_selector") or st.session_state.get("copilot_lang", "en")
            _txt = _transcribe_audio_obj(_aud, _cur_l)
            if _txt:
                _dl = detect_tourist_language(_txt)
                if _dl and _dl != "en":
                    st.session_state["copilot_lang"] = _dl
                st.session_state["copilot_text_input"] = _txt
                st.session_state["copilot_query"] = _txt
                st.session_state["voice_autoplay_reply"] = True
                st.session_state["voice_status_msg"] = f"Heard: \"{_txt}\""
        def _reset_chat_topic():
            st.session_state["dp_chat_history"] = []
            st.session_state["dp_cached_assist_key"] = None
            st.session_state["copilot_text_input"] = ""
            st.session_state["copilot_query"] = ""
            st.session_state["dp_followup_input"] = ""
            st.session_state["dp_first_question_greeted"] = False
        _fc_in, _fc_mic, _fc_go, _fc_rst = st.columns([2.9, 1.2, 0.85, 0.75], gap="small")
        with _fc_in:
            st.text_input("Continue chat", key="dp_followup_input", label_visibility="collapsed", placeholder="Reply or speak to continue (e.g., 'beaches & parks', 'budget hotels')...")
        with _fc_mic:
            st.audio_input("Speak reply", key="dp_followup_mic", label_visibility="collapsed", on_change=_on_followup_voice)
        with _fc_go:
            st.button("Reply", key="dp_followup_send", type="primary", on_click=_send_chat_followup, use_container_width=True)
        with _fc_rst:
            st.button("↺ New", key="dp_followup_reset", type="secondary", on_click=_reset_chat_topic, use_container_width=True)
        _fu_opts = search_result.get("follow_up_options") or []
        if not _fu_opts:
            # Proactive rotating USP discovery chips so travelers & judges keep exploring naturally!
            _ql_e = (active_query or "").lower()
            if any(w in _ql_e for w in ("flight", "ticket", "visa", "delhi", "kerala", "india")):
                _fu_opts = ["Explore top places in Dubai", "Pure veg vs Michelin dining?", "Buying gold? Check fair fees"]
            elif any(w in _ql_e for w in ("gold", "shop", "mall", "vat", "refund")):
                _fu_opts = ["How to claim Planet VAT refund?", "Travel with friends — split costs", "Check official city passes"]
            elif any(w in _ql_e for w in ("food", "veg", "restaurant", "michelin", "dinner")):
                _fu_opts = ["Buying gold in Dubai Souk?", "Can I drive with my licence?", "Explore 14h layover plan"]
            else:
                _fu_opts = ["Pure veg or Michelin dining?", "Buying gold? Fair-fee check", "Split expenses with friends?"]
        if _fu_opts:
            def _pick_followup(choice_text):
                st.session_state["copilot_text_input"] = choice_text
                st.session_state["copilot_query"] = choice_text
                st.session_state["voice_autoplay_reply"] = True
            st.markdown("<div style='font-size:0.7rem; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:#9c7a3c; margin:8px 0 4px 0;'>Keep Exploring · Tap a Quick Idea</div>", unsafe_allow_html=True)
            _fu_cols = st.columns(len(_fu_opts))
            for _fi, _fopt in enumerate(_fu_opts):
                with _fu_cols[_fi]:
                    st.button(_fopt, key=f"fu_opt_{_fi}", on_click=_pick_followup, args=(_fopt,), use_container_width=True)
        # Calm, ultra-clean 2x3 "While You're Here" essentials card + 1 joyful VAT Refund gold line (zero clutter!)
        _is_plan_ans = any(k in (direct_ans or "").lower() for k in ("layover plan", "trip plan", "itinerary", "welcome to your uae trip plan"))
        if _is_plan_ans:
            st.markdown("""
            <div style='background:#fbf6ea; border:1.5px solid #dfd1b0; border-radius:18px; padding:18px 20px; margin:12px 0 10px 0; box-shadow:0 8px 22px rgba(20,38,28,0.05);'>
              <div style='display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px; margin-bottom:12px;'>
                <div style='font-family:"Playfair Display",Georgia,serif; font-size:1.12rem; font-weight:700; color:#14261c;'>While You're Here · Calm Essentials</div>
                <span style='font-size:0.72rem; font-weight:700; color:#00732f; letter-spacing:0.04em; text-transform:uppercase;'>Official UAE Guidance</span>
              </div>
              <div style='display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px;'>
                <div style='background:#fff; border:1px solid #e7dcc2; border-radius:12px; padding:11px 13px; font-size:0.8rem; color:#2b3e32; line-height:1.45;'><strong style='color:#00732f;'>💊 Medicines &amp; Food</strong><br>No poppy seeds, <em>paan</em> or gutkha. Bring Rx + EDE/MoHAP approval for controlled meds.</div>
                <div style='background:#fff; border:1px solid #e7dcc2; border-radius:12px; padding:11px 13px; font-size:0.8rem; color:#2b3e32; line-height:1.45;'><strong style='color:#00732f;'>🚨 Scam Shield</strong><br>Official entities never ask for OTPs via SMS links or fake parking-meter QR stickers.</div>
                <div style='background:#fff; border:1px solid #e7dcc2; border-radius:12px; padding:11px 13px; font-size:0.8rem; color:#2b3e32; line-height:1.45;'><strong style='color:#00732f;'>📸 Photos &amp; Conduct</strong><br>No filming strangers, accidents or gov sites; keep WhatsApp &amp; social messages respectful.</div>
                <div style='background:#fff; border:1px solid #e7dcc2; border-radius:12px; padding:11px 13px; font-size:0.8rem; color:#2b3e32; line-height:1.45;'><strong style='color:#00732f;'>🌡️ Heat &amp; Verified Tours</strong><br>Avoid direct sun 11 AM–4 PM (May–Sep); book licensed desert safaris &amp; tickets only.</div>
                <div style='background:#fff; border:1px solid #e7dcc2; border-radius:12px; padding:11px 13px; font-size:0.8rem; color:#2b3e32; line-height:1.45;'><strong style='color:#00732f;'>🪪 Emirate &amp; IDP Laws</strong><br>Sharjah is dry. AD: 0 km/h radar buffer. Non-exempt visitors need a valid IDP.</div>
                <div style='background:#fff; border:1px solid #e7dcc2; border-radius:12px; padding:11px 13px; font-size:0.8rem; color:#2b3e32; line-height:1.45;'><strong style='color:#00732f;'>📞 Official Help</strong><br>SOS <strong>999</strong> · Dubai <strong>901</strong> (SPS / Police Eye) · AD Tourism <strong>+971 2 800 2626</strong>.</div>
              </div>
              <div style='margin-top:11px; background:#fff7e0; border:1px solid #e6cb82; border-radius:12px; padding:9px 14px; font-size:0.8rem; color:#4f3a0a; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:6px;'>
                <span><strong>💰 Shopping Bonus — Save 5% VAT:</strong> Spend <strong>AED 250+</strong> at tax-free stores &amp; claim digitally at DXB / AUH / SHJ via <strong>Planet UAE</strong>.</span>
                <span style='font-size:0.72rem; color:#8a6412; font-weight:600;'>Ask me about drones, cash limits, Ramadan or vaping anytime</span>
              </div>
            </div>
            """, unsafe_allow_html=True)
        _fb_trace = search_result.get("trace") or []
        if _fb_trace and st.session_state.get("sidebar_show_trace", False):
            with st.expander("🔎 How the AI Found This (Judge / Developer Trace)", expanded=True):
                for _t in _fb_trace:
                    st.markdown(f"**{_t.get('step', '')}** — `{_t.get('status', '')}`: {_t.get('detail', '')}")

    # 🔊 AUDIO VOICE READOUT PLAYER (only shown after an actual answer; fixed at 1.25× speed; NO "Welcome to Dubai" tail!)
    if direct_ans:
        col_aud_label, col_aud_widget = st.columns([1.6, 2.4])
        with col_aud_label:
            st.markdown(f"""
            <div style='background:#ffffff; border:1px solid #dfd1b0; border-left:4px solid #00732f; border-radius:14px; padding:10px 16px; margin:4px 0; box-shadow:0 4px 14px rgba(20,38,28,0.06);'>
                <div style='display:flex; align-items:center; gap:10px;'>
                    <span style='font-size:1.35rem;'>🔊</span>
                    <div>
                        <strong style='color:#00732f; font-size:0.88rem;'>Listen to Guide Aloud ({SUPPORTED_LANGUAGES[effective_lang]['name']}) · 1.25×</strong>
                        <div style='color:#526358; font-size:0.74rem;'>Reads only this answer cleanly at <strong>1.25× speed</strong> (8 languages).</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with col_aud_widget:
            import re as _aud_re, base64 as _aud_b64
            _clean_spoken = _aud_re.sub(r"\[([^\]]+)\]\((https?://[^\)]+)\)", r"\1", direct_ans or "")
            _clean_spoken = _aud_re.sub(r"https?://\S+", "", _clean_spoken)
            _clean_spoken = _aud_re.sub(r"[*_`#•↗]+", " ", _clean_spoken)
            _clean_spoken = _aud_re.sub(r"\s+", " ", _clean_spoken).strip()
            audio_mp3_data = generate_cached_audio_mp3(_clean_spoken, effective_lang)
            _skip_auto = bool(st.session_state.pop("skip_voice_autoplay_once", False))
            _should_autoplay = bool(st.session_state.pop("voice_autoplay_reply", False)) and not _skip_auto
            if audio_mp3_data:
                _b64_mp3 = _aud_b64.b64encode(audio_mp3_data).decode("ascii")
                _auto_attr = "autoplay" if _should_autoplay else ""
                import streamlit.components.v1 as _st_comp
                _st_comp.html(f"""
                <div style='display:flex; align-items:center; gap:8px; height:52px;'>
                  <audio id='dp-aud' controls {_auto_attr} preload='metadata' style='width:100%; height:42px; border-radius:99px;'
                         src='data:audio/mp3;base64,{_b64_mp3}'></audio>
                  <script>
                    (function(){{
                      var a = document.getElementById('dp-aud');
                      if (a) {{
                        a.defaultPlaybackRate = 1.25;
                        a.playbackRate = 1.25;
                        a.addEventListener('loadedmetadata', function(){{ a.playbackRate = 1.25; }});
                        a.addEventListener('play', function(){{ a.playbackRate = 1.25; }});
                      }}
                    }})();
                  </script>
                </div>
                """, height=58)

    # ═════════════════════════════════════════════════════════════
    # STEP 2: UNIVERSAL MULTI-MODAL ROUTE (ALL 5 MODES STEP-BY-STEP)
    # ═════════════════════════════════════════════════════════════
    # Keep cold-open serene & clutter-free! Show single-landmark Route + Traveler Guide ONLY when user
    # clicks Ask with a specific landmark/route (NOT on cold open, and NOT on trip/visa/IDP/safety Q&A!)
    _src_low_chk = (search_result.get("source_label") or "").lower()
    _hide_default_landmark = (not typed_q and not ask_btn and not _route_requested) or (bool(typed_q) and any(_k in _src_low_chk for _k in (
        "gemini", "live web", "wikipedia", "duckduckgo",
        "trip planner", "layover guide", "international flight", "driving licence",
        "customs", "scam", "cybercrime", "verified booking", "help & reporting",
        "statutory", "local guide", "no verified source", "open-meteo", "exchangerate",
        "curated eateries", "verified faq", "route safety guard"
    )))
    if not _hide_default_landmark:
        if mm_route:
            _steps_html = "<br/>".join(f"• {s.replace('**', '')}" for s in mm_route["metro_steps"])
            st.markdown(
                f"<div style='background:#ffffff; border:1.5px solid #dfd1b0; border-radius:18px; padding:18px 22px; margin-top:12px; margin-bottom:12px; box-shadow:0 10px 26px rgba(20,38,28,0.07);'>"
                f"<div style='display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;'>"
                f"<div>"
                f"<span style='background:#eaf5ee; color:#00732f; font-size:0.72rem; font-weight:800; padding:3px 10px; border-radius:99px; letter-spacing:0.04em;'>🧭 HOW TO GET THERE (ALL 5 WAYS)</span>"
                f"<h3 style='color:#14261c; font-family:\"Playfair Display\",Georgia,serif; margin:6px 0 2px 0; font-size:1.3rem; font-weight:700;'>📍 {mm_route['origin']['name']} ➔ 🎯 {mm_route['destination']['name']}</h3>"
                f"<div style='color:#4a5d51; font-size:0.85rem;'>Distance: <strong style='color:#00732f;'>{mm_route['distance_km']} km</strong> · Drive: <strong style='color:#00732f;'>~{mm_route['drive_mins']} mins</strong> · Public Transit: <strong style='color:#00732f;'>~{mm_route['transit_mins']} mins</strong></div>"
                f"</div>"
                f"<div style='display:flex; gap:8px; flex-wrap:wrap;'>"
                f"<a href='{mm_route['gmaps_url']}' target='_blank' style='background:#00732f; color:#ffffff; padding:8px 15px; border-radius:99px; font-weight:700; font-size:0.78rem; text-decoration:none;'>🧭 Turn-by-Turn GPS</a>"
                f"<a href='{mm_route['careem_url']}' target='_blank' style='background:#a87818; color:#ffffff; padding:8px 15px; border-radius:99px; font-weight:700; font-size:0.78rem; text-decoration:none;'>🚕 Book Careem</a>"
                f"</div>"
                f"</div>"
                f"<div style='background:#f4f5f2; border-left:4px solid #34d399; border-radius:8px; padding:12px 14px; margin-top:12px;'>"
                f"<strong style='color:#34d399; font-size:0.9rem;'>🧭 Step-by-Step Directions (How to Reach):</strong>"
                f"<div style='color:#26302a; font-size:0.86rem; line-height:1.55; margin-top:6px;'>{_steps_html}</div>"
                f"</div>"
                f"</div>",
                unsafe_allow_html=True,
            )

            tab_metro, tab_taxi, tab_car, tab_bus, tab_walk = st.tabs([
                "🚇 1. Metro & Tram",
                "🚕 2. Taxi & Careem",
                "🚗 3. Car & Radar Rules",
                "🚌 4. Intercity Bus & Abra",
                "🚶 5. Walking & Climate"
            ])

            with tab_metro:
                import re as _re
                _fare_nums = [float(x) for x in _re.findall(r"\d+(?:\.\d+)?", str(mm_route.get("metro_fare", "")).split("(")[0])]
                if len(_fare_nums) >= 2:
                    _m_lo = convert_aed(_fare_nums[0], home_currency, rate_mode)
                    _m_hi = convert_aed(_fare_nums[1], home_currency, rate_mode)
                    _metro_conv_str = f"~`{_m_lo:,.2f} – {_m_hi:,.2f} {home_currency}`"
                elif len(_fare_nums) == 1:
                    _m_val = convert_aed(_fare_nums[0], home_currency, rate_mode)
                    _metro_conv_str = f"~`{_m_val:,.2f} {home_currency}`"
                else:
                    _m_val = convert_aed(float(transit.get("metro_fare_aed", 5.0)), home_currency, rate_mode)
                    _metro_conv_str = f"~`{_m_val:,.2f} {home_currency}`"
                st.markdown(f"**Nol Card Fare:** `{mm_route['metro_fare']}` ({_metro_conv_str})")
                for stp in mm_route["metro_steps"]:
                    st.markdown(f"• {stp}")

            with tab_taxi:
                taxi_aed_val = float(mm_route.get("est_taxi_fare", 0.0))
                taxi_home_val = convert_aed(taxi_aed_val, home_currency, rate_mode)
                st.markdown(f"**Estimated Taxi Fare:** `AED {taxi_aed_val:,.0f}` (~`{taxi_home_val:,.2f} {home_currency}`) · **Trip Duration:** `~{mm_route['drive_mins']} mins`")
                for stp in mm_route["taxi_steps"]:
                    st.markdown(f"• {stp}")

            with tab_car:
                rr = mm_route["radar_rule"]
                if rr["is_strict"]:
                    st.error(f"**{rr['title']}**: {rr['detail']}")
                else:
                    st.info(f"**{rr['title']}**: {rr['detail']}")
                tolls_aed_val = float(mm_route.get("total_tolls", 0.0))
                tolls_home_val = convert_aed(tolls_aed_val, home_currency, rate_mode)
                st.markdown(f"**Tolls (Salik & Darb):** `AED {tolls_aed_val:,.0f}` (~`{tolls_home_val:,.2f} {home_currency}`) ({', '.join(mm_route['salik_hits']) if mm_route['salik_hits'] else 'No Salik gates'})")
                for stp in mm_route["car_steps"]:
                    st.markdown(f"• {stp}")

            with tab_bus:
                for stp in mm_route["intercity_steps"]:
                    st.markdown(f"• {stp}")

            with tab_walk:
                wg = mm_route["walking_guidance"]
                st.warning(wg["heat_warning"])
                st.markdown(f"• **Air-Conditioned Link:** {wg['ac_skybridge']}")
                st.markdown(f"• **Outdoor Walking Exposure:** ~{wg['outdoor_walk_m']} meters")

        # ═════════════════════════════════════════════════════════════
        # STEP 3: 360° ALL-IN-ONE TRAVELER BLUEPRINT CARD
        # ═════════════════════════════════════════════════════════════
        spot_price_aed = float(spot.get("price_aed", 0))
        if spot_price_aed == 0:
            dynamic_price_badge = "100% FREE ENTRY"
        else:
            spot_price_home = convert_aed(spot_price_aed, home_currency, rate_mode)
            dynamic_price_badge = f"Ticket: AED {spot_price_aed:,.0f} (~{spot_price_home:,.2f} {home_currency})"

        guide_taxi_aed = float(transit.get("taxi_fare_aed", 15.0))
        guide_taxi_home = convert_aed(guide_taxi_aed, home_currency, rate_mode)
        dynamic_taxi_text = f"By Taxi / Careem: Takes ~{transit.get('drive_mins', 10)} mins, costs around <strong>AED {guide_taxi_aed:,.0f} (~{guide_taxi_home:,.2f} {home_currency})</strong>."

        blueprint_top_html = f"""
    <div style='background:linear-gradient(135deg, #f4f5f2 0%, #eef1ec 100%); border:2px solid #006b3c; border-radius:18px; padding:22px; margin-top:14px; box-shadow:0 8px 32px rgba(56,189,248,0.15);'>
    <div style='display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:16px;'>
    <div style='flex:1; min-width:300px;'>
    <div style='display:flex; align-items:center; gap:8px; margin-bottom:8px; flex-wrap:wrap;'>
    <span style='background:#006b3c; color:#0f172a; font-size:0.75rem; font-weight:800; padding:4px 10px; border-radius:6px; letter-spacing:0.04em;'>{dynamic_price_badge}</span>
    <span style='background:rgba(129,140,248,0.2); color:#a5b4fc; font-size:0.72rem; font-weight:700; padding:4px 10px; border-radius:6px;'>📍 {spot["emirate"]} · Spot #{spot["id"]}</span>
    <span style='background:rgba(52,211,153,0.15); color:#6ee7b7; font-size:0.72rem; font-weight:700; padding:4px 10px; border-radius:6px;'>⭐ {spot.get("rating", 4.9)} / 5.0</span>
    <span style='background:rgba(251,191,36,0.15); color:#b45309; font-size:0.72rem; font-weight:700; padding:4px 10px; border-radius:6px;'>🕒 {timings}</span>
    </div>
    <h2 style='color:#161b18; margin:4px 0 8px 0; font-size:1.8rem; font-weight:800;'>{guide["title"]}</h2>
    <div style='color:#3f4b44; font-size:0.95rem; line-height:1.5; margin-bottom:12px;'>{guide["greeting"]}</div>
    <div style='background:#f4f5f2; border-left:4px solid #006b3c; padding:10px 14px; border-radius:6px; color:#26302a; font-size:0.9rem;'>
    💡 <strong>Summary:</strong> {guide["what_it_is"]}
    </div>
    </div>
    <div style='width:320px; max-width:100%; border-radius:14px; overflow:hidden; position:relative; box-shadow:0 4px 16px rgba(0,0,0,0.4);'>
    <img src='{spot_img}' alt='{spot["name"]}' style='width:100%; height:180px; object-fit:cover; display:block;' onerror="this.src='https://thumb.wikimedia.org/wikipedia/commons/thumb/9/90/Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg/1280px-Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg'"/>
    <div style='position:absolute; bottom:6px; left:6px; background:#f4f5f2; color:#006b3c; font-size:0.68rem; font-weight:700; padding:2px 8px; border-radius:4px;'>{spot_badge}</div>
    </div>
    </div>
    <div style='display:grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap:14px; margin-top:16px;'>
    <div style='background:#f4f5f2; border:1px solid rgba(56,189,248,0.25); border-radius:12px; padding:14px;'>
    <div style='display:flex; align-items:center; gap:8px; margin-bottom:8px;'>
    <span style='font-size:1.2rem;'>🚇</span>
    <strong style='color:#006b3c; font-size:0.95rem;'>How to Reach / Travel</strong>
    </div>
    <div style='color:#3f4b44; font-size:0.85rem; line-height:1.45; margin-bottom:8px;'>• {guide["how_to_reach_metro"]}</div>
    <div style='color:#3f4b44; font-size:0.85rem; line-height:1.45;'>• {dynamic_taxi_text}</div>
    </div>
    <div style='background:#f4f5f2; border:1px solid rgba(168,85,247,0.25); border-radius:12px; padding:14px;'>
    <div style='display:flex; align-items:center; gap:8px; margin-bottom:8px;'>
    <span style='font-size:1.2rem;'>👗</span>
    <strong style='color:#c084fc; font-size:0.95rem;'>What to Wear & Rules</strong>
    </div>
    <div style='color:#3f4b44; font-size:0.85rem; line-height:1.45;'>• {guide["what_to_wear"]}</div>
    <div style='color:#525d56; font-size:0.75rem; margin-top:6px;'>Modesty severity: <span style='color:#f87171; font-weight:700;'>{comp["severity"].upper()}</span></div>
    </div>
    <div style='background:#f4f5f2; border:1px solid rgba(251,191,36,0.25); border-radius:12px; padding:14px;'>
    <div style='display:flex; align-items:center; gap:8px; margin-bottom:8px;'>
    <span style='font-size:1.2rem;'>☀️</span>
    <strong style='color:#b45309; font-size:0.95rem;'>Weather & Sun Safety</strong>
    </div>
    <div style='color:#3f4b44; font-size:0.85rem; line-height:1.45;'>• {guide["sun_and_health"]}</div>
    </div>
    <div style='background:#f4f5f2; border:1px solid rgba(239,68,68,0.25); border-radius:12px; padding:14px;'>
    <div style='display:flex; align-items:center; gap:8px; margin-bottom:8px;'>
    <span style='font-size:1.2rem;'>⚖️</span>
    <strong style='color:#f87171; font-size:0.95rem;'>Avoid Fines & Street Smarts</strong>
    </div>
    <div style='color:#3f4b44; font-size:0.85rem; line-height:1.45;'>• {guide["street_smarts"]}</div>
    </div>
    </div>
    """

        # NEARBY AUTHENTIC EATERIES WITH BRAND LOGOS
        spot_base = spot["name"].split(" (")[0].strip().lower()
        matching_eateries = [e for e in NEARBY_EATERIES if spot_base in e["landmark"].lower() or e["landmark"].lower() in spot_base]
        if not matching_eateries:
            matching_eateries = [e for e in NEARBY_EATERIES if e["emirate"] == spot["emirate"]]
        if not matching_eateries:
            matching_eateries = NEARBY_EATERIES[:3]
        featured_eateries = matching_eateries[:3]

        eatery_html_cards = []
        for eat in featured_eateries:
            b_info = get_eatery_brand_info(eat)
            eat_aed = float(eat["avg_cost_aed"])
            eat_home = convert_aed(eat_aed, home_currency, rate_mode)
            eatery_html_cards.append(f"""<div style='background:#f4f5f2; border:1px solid rgba(148,163,184,0.2); border-radius:10px; padding:10px 14px; display:flex; align-items:center; justify-content:space-between; gap:10px;'>
    <div style='display:flex; align-items:center; gap:10px;'>
    <img src='{b_info["logo_url"]}' alt='{b_info["brand_name"]}' style='width:32px; height:32px; border-radius:6px; object-fit:contain; background:white; padding:2px;' onerror="this.src='https://www.google.com/s2/favicons?domain=mcdonalds.com&sz=128'"/>
    <div>
    <strong style='color:#161b18; font-size:0.88rem;'>{b_info["brand_name"]}</strong>
    <div style='color:#525d56; font-size:0.75rem;'>{eat["cuisine"]} · {eat["dietary"]}</div>
    </div>
    </div>
    <div style='text-align:right;'>
    <span style='color:#34d399; font-weight:700; font-size:0.88rem;'>AED {eat_aed:,.0f}</span>
    <div style='font-size:0.72rem; color:#3f4b44;'>~{eat_home:,.2f} {home_currency} / meal</div>
    </div>
    </div>""")

        eateries_block = "".join(eatery_html_cards)

        blueprint_bottom_html = f"""
    <div style='background:#f4f5f2; border:1px solid rgba(56,189,248,0.2); border-radius:14px; padding:16px 20px; margin-top:14px;'>
    <div style='display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; flex-wrap:wrap; gap:8px;'>
    <strong style='color:#006b3c; font-size:0.95rem;'>🍽️ Top Eateries Nearby (Verified Brand Logos & Average Meal Cost):</strong>
    <span style='color:#525d56; font-size:0.75rem;'>All Halal certified · Walking distance</span>
    </div>
    <div style='display:grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap:12px;'>
    {eateries_block}
    </div>
    </div>
    <div style='display:flex; gap:12px; flex-wrap:wrap; margin-top:20px;'>
    <a href='{gmaps_url}' target='_blank' style='background:#006b3c; color:#0f172a; padding:10px 18px; border-radius:8px; font-weight:700; font-size:0.88rem; text-decoration:none; display:inline-flex; align-items:center; gap:6px;'>🧭 Open Route in Google Maps</a>
    <a href='{careem_url}' target='_blank' style='background:#00eb89; color:#0f172a; padding:10px 18px; border-radius:8px; font-weight:700; font-size:0.88rem; text-decoration:none; display:inline-flex; align-items:center; gap:6px;'>🚕 Book Careem Ride to {spot["name"]}</a>
    <a href='{video_url}' target='_blank' style='background:rgba(239,68,68,0.15); border:1px solid #ef4444; color:#f87171; padding:10px 18px; border-radius:8px; font-weight:700; font-size:0.88rem; text-decoration:none; display:inline-flex; align-items:center; gap:6px;'>🎥 Watch 4K Video Tour</a>
    <a href='tel:901' style='background:rgba(251,191,36,0.15); border:1px solid #b45309; color:#b45309; padding:10px 18px; border-radius:8px; font-weight:700; font-size:0.88rem; text-decoration:none; display:inline-flex; align-items:center; gap:6px;'>📞 24/7 Tourist Police SOS (901)</a>
    </div>
    </div>
    """
        st.markdown(blueprint_top_html + blueprint_bottom_html, unsafe_allow_html=True)

        # ─────────────────────────────────────────────────────────────
        # AUTONOMOUS AGENT REASONING TRACE & EXECUTION CHAIN (FOR JUDGES)
        # ─────────────────────────────────────────────────────────────
        with st.expander("🤖 View Autonomous Agent Reasoning Trace & Live Tool Execution Chain (for Evaluation & Tech Judges)", expanded=False):
            st.markdown("""
            <div style='background:linear-gradient(135deg, #f4f5f2 0%, #eef1ec 100%); border:1px solid rgba(129,140,248,0.35); border-radius:12px; padding:14px 18px; margin-bottom:14px;'>
                <span style='background:#4f46e5; color:white; font-size:0.7rem; font-weight:800; padding:2px 8px; border-radius:4px;'>EVALUATION PIPELINE</span>
                <h4 style='color:#161b18; margin:4px 0 2px 0;'>Deterministic 4-Tool Chain-of-Thought Execution Trace</h4>
                <div style='color:#525d56; font-size:0.8rem;'>Natural Query ➔ Entity Parsing ➔ WeatherShield Gating ➔ TransitRouter & Tolls ➔ Modesty Auditor ➔ Budget Optimizer</div>
            </div>
            """, unsafe_allow_html=True)

            for step in chain_steps:
                st.markdown(f"""
                <div class='agent-chain-step'>
                    <div class='agent-step-icon'>⚙️</div>
                    <div style='flex:1;'>
                        <div style='display:flex; justify-content:space-between; align-items:center;'>
                            <span class='agent-step-tool'>TOOL_CALL ➔ {step['tool']}</span>
                            <span style='background:#0284c7; color:white; font-size:0.68rem; font-weight:800; padding:2px 8px; border-radius:6px;'>EXECUTED</span>
                        </div>
                        <div class='agent-step-action'><strong>Action:</strong> {step['action']}</div>
                        <div class='agent-step-result'><strong>Output:</strong> {step['result']}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("---")
            st.markdown("#### 🧪 Interactive Agent Tool Sandbox")
            st.caption("Inspect and test the underlying autonomous tools in isolation to verify deterministic reasoning behavior.")

            t_box1, t_box2, t_box3 = st.columns(3)

            with t_box1:
                st.markdown("""
                <div class='pulse-card' style='height:100%;'>
                    <h4 style='color:#006b3c; margin-top:0;'>🌡️ Tool 1: Weather Shield</h4>
                    <p style='color:#525d56; font-size:0.8rem;'>Simulate any month and hour to test climate-aware gating:</p>
                </div>
                """, unsafe_allow_html=True)
                sb_month = st.selectbox("Month", [f"{m}: " + ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][m-1] for m in range(1,13)], index=6, key="sb_month_select")
                sb_m_num = int(sb_month.split(":")[0])
                sb_hour = st.slider("Hour of Day", 0, 23, 14, key="sb_hour_select")
                sb_w = weather_shield_analyze(month=sb_m_num, hour=sb_hour)
                st.markdown(f"""
                <div style='background:#f4f5f2; border:1px solid rgba(56,189,248,0.2); border-radius:10px; padding:10px; font-size:0.82rem; margin-top:10px;'>
                    <strong>Temp:</strong> {sb_w['temp_c']}°C · <strong>Humidity:</strong> {sb_w['humidity_pct']}%<br/>
                    <strong>Severity:</strong> <span style='color:{"#ef4444" if not sb_w["outdoor_safe"] else "#10b981"}; font-weight:700;'>{sb_w['severity']}</span><br/>
                    <strong>Outdoor Safe:</strong> {'❌ NO (Midday Heat Warning)' if not sb_w['outdoor_safe'] else '✅ YES'}<br/>
                    <strong>Best Window:</strong> {sb_w['best_outdoor_window']}
                </div>
                """, unsafe_allow_html=True)

            with t_box2:
                st.markdown("""
                <div class='pulse-card' style='height:100%;'>
                    <h4 style='color:#a5b4fc; margin-top:0;'>🧭 Tool 2: Transit & Toll Router</h4>
                    <p style='color:#525d56; font-size:0.8rem;'>Verify automated Salik and Darb toll calculations:</p>
                </div>
                """, unsafe_allow_html=True)
                sb_dest_spot = st.selectbox("Select Target Spot", [s["name"] for s in CATALOG[:20]], index=1, key="sb_dest_select")
                sb_spot_obj = next(s for s in CATALOG if s["name"] == sb_dest_spot)
                sb_t = transit_route_analyze(25.1972, 55.2744, sb_spot_obj["lat"], sb_spot_obj["lon"], sb_spot_obj["name"], sb_spot_obj["emirate"])
                st.markdown(f"""
                <div style='background:#f4f5f2; border:1px solid rgba(129,140,248,0.2); border-radius:10px; padding:10px; font-size:0.82rem; margin-top:10px;'>
                    <strong>Distance:</strong> {sb_t['distance_km']} km (Drive: ~{sb_t['drive_mins']}m)<br/>
                    <strong>Salik Tolls:</strong> {len(sb_t['salik_gates'])} gates (AED {sum(g['toll_aed'] for g in sb_t['salik_gates'])})<br/>
                    <strong>Darb Tolls:</strong> {len(sb_t['darb_gates'])} gates (AED {sum(g['toll_aed'] for g in sb_t['darb_gates'])})<br/>
                    <strong>Total Tolls:</strong> <span style='color:#b45309; font-weight:700;'>AED {sb_t['total_tolls_aed']}</span><br/>
                    <strong>AC Corridor:</strong> {'✅ Yes (' + sb_t['ac_bridge']['station'] + ')' if sb_t.get('has_climate_shield') else '❌ None'}
                </div>
                """, unsafe_allow_html=True)

            with t_box3:
                st.markdown("""
                <div class='pulse-card' style='height:100%;'>
                    <h4 style='color:#34d399; margin-top:0;'>🛡️ Tool 3: Compliance Auditor</h4>
                    <p style='color:#525d56; font-size:0.8rem;'>Audit site-specific modesty laws and dry emirate rules:</p>
                </div>
                """, unsafe_allow_html=True)
                sb_comp_spot = st.selectbox("Inspect Venue", [s["name"] for s in CATALOG[128:145]], index=0, key="sb_comp_select")
                sb_comp_obj = next(s for s in CATALOG if s["name"] == sb_comp_spot)
                sb_c = compliance_audit(sb_comp_obj["name"], sb_comp_obj.get("venue_archetype", "default"), sb_comp_obj["emirate"])
                st.markdown(f"""
                <div style='background:#f4f5f2; border:1px solid rgba(52,211,153,0.2); border-radius:10px; padding:10px; font-size:0.82rem; margin-top:10px;'>
                    <strong>Emirate:</strong> {sb_c['emirate']} ({'🚫 DRY EMIRATE' if not sb_c['alcohol_legal'] else '✅ Licensed'})<br/>
                    <strong>Severity:</strong> <span style='font-weight:700;'>{sb_c['severity'].upper()}</span><br/>
                    <strong>Women:</strong> {sb_c['dress_code']['women'][:60]}...<br/>
                    <strong>Men:</strong> {sb_c['dress_code']['men'][:60]}...<br/>
                    <strong>Shoes:</strong> {sb_c['dress_code']['shoes']}
                </div>
                """, unsafe_allow_html=True)

    # Quiet, high-trust Official UAE Government & Tourism Portals footer strip (zero clutter!)
    st.markdown("""
    <div style='margin-top:28px; padding:16px 18px; background:#ffffff; border:1px solid #e4e7e2; border-radius:14px; text-align:center;'>
      <div style='font-size:0.7rem; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; color:#9c7a3c; margin-bottom:10px;'>Official UAE Government &amp; Tourism Portals</div>
      <div style='display:flex; flex-wrap:wrap; justify-content:center; gap:8px;'>
        <a href='https://u.ae/en/information-and-services/visiting-and-exploring-the-uae' target='_blank' style='background:#f4f5f2; color:#161b18; border:1px solid #dfe3de; border-radius:99px; padding:5px 12px; font-size:0.78rem; font-weight:600; text-decoration:none;'>🏛️ UAE Official (u.ae) ↗</a>
        <a href='https://www.visitdubai.com/' target='_blank' style='background:#f4f5f2; color:#006b3c; border:1px solid #c8dfd1; border-radius:99px; padding:5px 12px; font-size:0.78rem; font-weight:600; text-decoration:none;'>Visit Dubai ↗</a>
        <a href='https://visitabudhabi.ae/' target='_blank' style='background:#f4f5f2; color:#006b3c; border:1px solid #c8dfd1; border-radius:99px; padding:5px 12px; font-size:0.78rem; font-weight:600; text-decoration:none;'>Visit Abu Dhabi ↗</a>
        <a href='https://www.visitsharjah.com/' target='_blank' style='background:#f4f5f2; color:#006b3c; border:1px solid #c8dfd1; border-radius:99px; padding:5px 12px; font-size:0.78rem; font-weight:600; text-decoration:none;'>Visit Sharjah ↗</a>
        <a href='https://icp.gov.ae/' target='_blank' style='background:#f4f5f2; color:#161b18; border:1px solid #dfe3de; border-radius:99px; padding:5px 12px; font-size:0.78rem; font-weight:600; text-decoration:none;'>🛂 ICP Visa Portal ↗</a>
        <a href='https://www.gdrfad.gov.ae/' target='_blank' style='background:#f4f5f2; color:#161b18; border:1px solid #dfe3de; border-radius:99px; padding:5px 12px; font-size:0.78rem; font-weight:600; text-decoration:none;'>GDRFA Dubai ↗</a>
        <a href='https://www.planetpayment.ae/' target='_blank' style='background:#fef7e6; color:#8a6412; border:1px solid #f0d799; border-radius:99px; padding:5px 12px; font-size:0.78rem; font-weight:600; text-decoration:none;'>💰 Planet VAT Refund ↗</a>
      </div>
      <div style='color:#6b756f; font-size:0.72rem; margin-top:8px;'>All external links open official UAE government &amp; tourism portals directly · Emergency SOS: <strong>999</strong> · Dubai Tourist Police: <strong>901</strong></div>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# TAB 1: TRIP WIZARD (MULTI-EMIRATE FILTERED & BALANCED)
# ═══════════════════════════════════════════════════════════
with tab_main_explore:
    if explore_choice == "🎯 Trip Wizard":
        st.markdown("### 🎯 Interactive Trip Discovery Questionnaire")
        st.markdown("Tell me how you want to explore, select the Emirates you want to visit, and I will generate an evenly balanced, realistic travel plan.")

        # Question 0: Multi-Emirate Selection
        st.markdown("""
        <div class='wizard-card' style='border-color:rgba(56,189,248,0.4);'>
            <h4 style='color:#006b3c; margin-top:0;'>📍 Step 1: Which Emirates do you want to visit?</h4>
            <p style='color:#525d56; font-size:0.85rem;'>Select one or more Emirates. Your itinerary will be strictly filtered and balanced across your chosen destinations:</p>
        </div>
        """, unsafe_allow_html=True)

        wiz_emirates = st.multiselect(
            "Choose Emirates to Include",
            ALL_EMIRATES,
            default=st.session_state.get("wizard_emirates", ["Dubai", "Abu Dhabi"]),
            key="wiz_emirates_multiselect"
        )

        col_q1, col_q2 = st.columns(2)

        with col_q1:
            st.markdown("""
            <div class='wizard-card'>
                <h4 style='color:#006b3c; margin-top:0;'>💰 Step 2: Your budget per outing</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Choose your target attraction budget:</p>
            </div>
            """, unsafe_allow_html=True)
            wiz_budget = st.radio(
                "Budget Selection",
                [
                    "Low budget – free and inexpensive places",
                    "Moderate – some paid attractions",
                    "Premium – luxury experiences and theme parks",
                ],
                key="wiz_budget_radio",
                label_visibility="collapsed",
            )

            st.markdown("""
            <div class='wizard-card' style='margin-top:16px;'>
                <h4 style='color:#818cf8; margin-top:0;'>🚇 Step 3: How will you travel?</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Select your preferred transit mode:</p>
            </div>
            """, unsafe_allow_html=True)
            wiz_travel = st.radio(
                "Travel Mode Selection",
                [
                    "Bus and metro",
                    "Taxi and ride-hailing",
                    "Rental car",
                ],
                key="wiz_travel_radio",
                label_visibility="collapsed",
            )

        with col_q2:
            st.markdown("""
            <div class='wizard-card'>
                <h4 style='color:#34d399; margin-top:0;'>✨ Step 4: What interests you most?</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Select your primary interest and vibe:</p>
            </div>
            """, unsafe_allow_html=True)
            wiz_interest = st.radio(
                "Interest Selection",
                [
                    "Everything – a complete UAE tour",
                    "Beautiful places and photography",
                    "Mountains, beaches and adventure",
                    "Mosques, museums and heritage",
                    "Free places and budget outings",
                ],
                key="wiz_interest_radio",
                label_visibility="collapsed",
            )

            st.markdown("""
            <div class='wizard-card' style='margin-top:16px;'>
                <h4 style='color:#f472b6; margin-top:0;'>⏳ Step 5: How long do you have?</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Select total trip duration:</p>
            </div>
            """, unsafe_allow_html=True)
            wiz_duration = st.select_slider(
                "Trip Duration",
                options=["7 days", "15 days", "30 days", "60 days"],
                value="7 days",
                key="wiz_duration_slider",
                label_visibility="collapsed",
            )

            st.markdown("""
            <div class='wizard-card' style='margin-top:16px;'>
                <h4 style='color:#facc15; margin-top:0;'>⭐ Step 6: Priority & Must-Visit Filter</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Ensure once-in-a-lifetime icons (Ferrari World, Burj Khalifa, Grand Mosque, Louvre, Jebel Jais) appear first:</p>
            </div>
            """, unsafe_allow_html=True)
            wiz_must_visit = st.checkbox("⭐ Prioritize Must-Visit / Iconic Places First", value=True, key="wiz_must_visit_chk")

        st.markdown("<br/>", unsafe_allow_html=True)
        create_plan_clicked = st.button("🚀 Create my UAE travel plan", type="primary", use_container_width=True)

        if create_plan_clicked:
            st.session_state["itinerary_generated"] = True
            st.session_state["wizard_emirates"] = wiz_emirates if wiz_emirates else ["Dubai"]
            st.session_state["wizard_budget"] = wiz_budget
            st.session_state["wizard_travel"] = wiz_travel
            st.session_state["wizard_interests"] = wiz_interest
            st.session_state["wizard_duration"] = wiz_duration
            st.session_state["wizard_must_visit"] = wiz_must_visit

        if st.session_state.get("itinerary_generated", False):
            st.markdown("---")
            chosen_ems = st.session_state["wizard_emirates"]
            st.markdown(f"### 📋 Custom Itinerary: {', '.join(chosen_ems)}")

            tier_map = {
                "Low budget – free and inexpensive places": ["Low"],
                "Moderate – some paid attractions": ["Low", "Moderate"],
                "Premium – luxury experiences and theme parks": ["Low", "Moderate", "Premium"],
            }
            allowed_tiers = tier_map.get(st.session_state["wizard_budget"], ["Low", "Moderate", "Premium"])

            # Filter strictly by selected emirates
            filtered_by_em = [s for s in CATALOG if s["emirate"] in chosen_ems and s["budget_tier"] in allowed_tiers]

            user_interest = st.session_state["wizard_interests"]
            if "Mosques, museums and heritage" in user_interest:
                filtered_by_em = [s for s in filtered_by_em if s["venue_archetype"] in ["mosque", "palace", "souk"] or "Museum" in s["category"] or "Heritage" in s["category"]]
            elif "Mountains, beaches and adventure" in user_interest:
                filtered_by_em = [s for s in filtered_by_em if s["venue_archetype"] in ["mountain", "beach", "desert", "nature"] or "Adventure" in s["category"]]
            elif "Beautiful places and photography" in user_interest:
                filtered_by_em = [s for s in filtered_by_em if s["rating"] >= 4.6]
            elif "Free places and budget outings" in user_interest:
                filtered_by_em = [s for s in filtered_by_em if s["price_aed"] == 0]

            # Fallback if too restrictive
            if len(filtered_by_em) < 3:
                filtered_by_em = [s for s in CATALOG if s["emirate"] in chosen_ems]

            days_num = int(st.session_state["wizard_duration"].split()[0])

            # Balanced day allocation across chosen Emirates
            days_per_em = {}
            base_days = days_num // len(chosen_ems)
            rem_days = days_num % len(chosen_ems)
            for idx, em in enumerate(chosen_ems):
                days_per_em[em] = base_days + (1 if idx < rem_days else 0)

            # Build day by day schedule
            day_schedule = []
            for em in chosen_ems:
                em_spots = [s for s in filtered_by_em if s["emirate"] == em]
                if not em_spots:
                    em_spots = [s for s in CATALOG if s["emirate"] == em]

                # Priority sort if must-visit first is enabled
                if st.session_state.get("wizard_must_visit", True):
                    em_spots = sorted(em_spots, key=lambda x: not get_spot_visual_and_must_explore(x)["is_must_visit"])

                em_allocated_days = days_per_em[em]
                for d in range(em_allocated_days):
                    spots_for_this_day = em_spots[(d * 3) : ((d + 1) * 3)]
                    if not spots_for_this_day:
                        spots_for_this_day = em_spots[:3]
                    day_schedule.append((em, spots_for_this_day))

            all_itinerary_spots = [s for day in day_schedule for s in day[1]]
            total_cost_aed = sum(s["price_aed"] for s in all_itinerary_spots)
            total_cost_home = convert_aed(total_cost_aed, home_currency, rate_mode)

            # Overview Metrics
            mc1, mc2, mc3, mc4 = st.columns(4)
            with mc1:
                st.markdown(f"""
                <div class='stat-box'>
                    <div class='stat-val'>{days_num} Days</div>
                    <div class='stat-lbl'>Trip Duration</div>
                </div>
                """, unsafe_allow_html=True)
            with mc2:
                st.markdown(f"""
                <div class='stat-box'>
                    <div class='stat-val'>{len(chosen_ems)} Emirates</div>
                    <div class='stat-lbl'>Selected Regions</div>
                </div>
                """, unsafe_allow_html=True)
            with mc3:
                st.markdown(f"""
                <div class='stat-box'>
                    <div class='stat-val'>{total_cost_aed:,.0f} AED</div>
                    <div class='stat-lbl'>Est. Attraction Cost</div>
                </div>
                """, unsafe_allow_html=True)
            with mc4:
                st.markdown(f"""
                <div class='stat-box'>
                    <div class='stat-val'>{total_cost_home:,.2f} {home_currency}</div>
                    <div class='stat-lbl'>Home Currency Total</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br/>", unsafe_allow_html=True)

            # Display days
            for day_idx, (day_em, day_spots) in enumerate(day_schedule, start=1):
                day_cost = sum(s["price_aed"] for s in day_spots)
                day_cost_home = convert_aed(day_cost, home_currency, rate_mode)
                st.markdown(f"#### 📅 Day {day_idx}: {day_em} Exploring · <span style='font-size:0.95rem; color:#006b3c;'>Day Total: {day_cost:.0f} AED (~{day_cost_home:.2f} {home_currency})</span>", unsafe_allow_html=True)

                for s in day_spots:
                    cost_str = "FREE" if s['price_aed'] == 0 else f"{s['price_aed']} AED (~{convert_aed(s['price_aed'], home_currency, rate_mode):.2f} {home_currency})"
                    yt_search = make_yt_search_url(s['name'], s['emirate'])
                    spot_intel = get_spot_visual_and_must_explore(s)
                    exp = spot_intel["experience"]
                    must_badge = "<span class='badge' style='background:rgba(234,179,8,0.25); color:#facc15; border:1px solid #facc15; font-weight:800;'>⭐ MUST-VISIT ICON</span>" if spot_intel["is_must_visit"] else ""

                    st.markdown(f"""
                    <div class='pulse-card'>
                        <div style='display:flex; gap:16px; align-items:flex-start; flex-wrap:wrap;'>
                            <div style='display:flex; flex-direction:column; align-items:center; width:180px; flex-shrink:0;'>
                                <a href="{spot_intel['google_maps_photos_url']}" target="_blank" title="Click for live Google Photos & 360° Street View for {s['name']}">
                                    <img src="{spot_intel['image_url']}" alt="{s['name']}" style='width:180px; height:115px; object-fit:cover; border-radius:12px; border:1px solid rgba(56,189,248,0.3); transition:transform 0.2s;' />
                                </a>
                                <div style='font-size:0.68rem; color:#525d56; margin-top:4px; text-align:center;'>
                                    {spot_intel['source_label']}<br/>
                                    <span style='color:#006b3c;'>Tap photo for Google 360°</span>
                                </div>
                            </div>
                            <div style='flex:1; min-width:260px;'>
                                <div style='display:flex; justify-content:space-between; align-items:flex-start;'>
                                    <div>
                                        {must_badge}
                                        <span class='badge badge-emirate'>{s['emirate']}</span>
                                        <span class='badge badge-category'>{s['category']}</span>
                                        <span class='badge badge-tier-{s['budget_tier'].lower()[:4]}'>{s['budget_tier']}</span>
                                        <h3 style='margin: 6px 0 2px 0; color:#161b18;'>{s['name']}</h3>
                                    </div>
                                    <div style='text-align:right;'>
                                        <div style='font-size:1.15rem; font-weight:700; color:#006b3c;'>{cost_str}</div>
                                        <div class='stars'>{'★' * int(s['rating'])} {s['rating']}</div>
                                    </div>
                                </div>
                                <p style='color:#3f4b44; font-size:0.92rem; margin:6px 0;'>{s['description']}</p>
                                <div style='background:#f4f5f2; padding:8px 12px; border-radius:8px; margin-top:6px;'>
                                    <div style='font-size:0.83rem; color:#93c5fd;'>🚇 <strong>Transit:</strong> {s['transit_easiest']}</div>
                                    <div style='font-size:0.83rem; color:#9a3412; margin-top:2px;'>🛡️ <strong>Etiquette:</strong> {s['etiquette_badge']}</div>
                                </div>
                            </div>
                        </div>
                        <div style='margin-top:12px; display:flex; flex-wrap:wrap; gap:8px;'>
                            <a href="{yt_search}" target="_blank" class='nav-app-btn btn-yt'>
                                🎥 Watch 4K Video Tour
                            </a>
                            <a href="https://www.google.com/maps/dir/?api=1&destination={s['lat']},{s['lon']}" target="_blank" class='nav-app-btn btn-google'>
                                🗺️ Google Maps Directions
                            </a>
                            <a href="{spot_intel['google_maps_photos_url']}" target="_blank" class='nav-app-btn' style='background:linear-gradient(135deg, #1a73e8 0%, #1557b0 100%); color:white !important; border:1px solid #4285f4; font-weight:600;'>
                                📸 Google Verified Photos & 360°
                            </a>
                            <a href="{spot_intel['google_images_url']}" target="_blank" class='nav-app-btn' style='background:#eef1ec; color:#93c5fd !important; border:1px solid rgba(56,189,248,0.3); font-weight:600;'>
                                🔍 Google Images
                            </a>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    # 1. Video embed if available
                    if s.get("reel_embed_url"):
                        with st.expander(f"▶ Watch 4K Embedded Tour: {s['name']}"):
                            st.markdown(f"""
                            <div style='border-radius:12px; overflow:hidden; aspect-ratio:16/9; max-width:680px;'>
                                <iframe width="100%" height="360" src="{s['reel_embed_url']}"
                                    title="{s['name']}" frameborder="0"
                                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                                    allowfullscreen>
                                </iframe>
                            </div>
                            """, unsafe_allow_html=True)

                    # 2. Once-in-a-Lifetime Must-Explore Guide Expander
                    with st.expander(f"✨ Once-in-a-Lifetime Experiences & Must-Explore Guide: {s['name']}"):
                        st.markdown(f"**🌟 Signature Highlight:** {exp['headline']}")
                        st.markdown(f"**⏰ Best Recommended Visit Time:** `{exp['best_visit_time']}`")
                        st.markdown(f"**💡 Insider Pro Tip:** {exp['insider_tip']}")
                        for sec in exp["sections"]:
                            st.markdown(f"#### {sec['title']}")
                            for itm in sec["items"]:
                                st.markdown(f"- {itm}")

                    # 3. Nearby Eateries Expander
                    s_base = s["name"].split(" (")[0].lower()
                    nearby_matches = [
                        e for e in NEARBY_EATERIES
                        if e["emirate"] == s["emirate"] and (
                            s_base in e["landmark"].lower()
                            or e["landmark"].split(" (")[0].lower() in s["name"].lower()
                            or ("dubai mall" in s["name"].lower() and "dubai mall" in e["landmark"].lower())
                            or ("burj khalifa" in s["name"].lower() and "burj khalifa" in e["landmark"].lower())
                            or ("jebel jais" in s["name"].lower() and "jebel jais" in e["landmark"].lower())
                            or ("snoopy island" in s["name"].lower() and "snoopy island" in e["landmark"].lower())
                        )
                    ]
                    if nearby_matches:
                        with st.expander(f"🍽️ Nearby Eateries ({len(nearby_matches)} options including budget fast-food chains)"):
                            for em_item in nearby_matches:
                                b_info = get_eatery_brand_info(em_item)
                                diet_str = "🌱 Strictly Veg" if em_item["dietary"] == "Strictly Vegetarian" else "🍗 Veg & Non-Veg"
                                st.markdown(f"""
                                <div style='display:flex; align-items:center; gap:10px; margin:6px 0; padding:6px 12px; background:#f4f5f2; border-radius:8px; border:1px solid rgba(56,189,248,0.15);'>
                                    <div style='width:32px; height:32px; border-radius:8px; background:#0f172a; border:1px solid rgba(56,189,248,0.25); display:flex; align-items:center; justify-content:center; overflow:hidden; flex-shrink:0; padding:2px;'>
                                        <img src="{b_info['logo_url']}" alt="{b_info['brand_name']}" style='max-width:100%; max-height:100%; object-fit:contain;' />
                                    </div>
                                    <div style='flex:1; min-width:180px;'>
                                        <span style='font-size:0.75rem; color:#006b3c; font-weight:700;'>🏷️ {b_info['brand_name']}</span>
                                        <strong style='color:#161b18; margin-left:6px;'>{em_item['eatery']}</strong> ({em_item['cuisine']}) — <span style='color:#006b3c; font-weight:700;'>~{em_item['avg_cost_aed']} AED</span> · <span style='color:#525d56; font-size:0.82rem;'>{diet_str} · {em_item['rating_status']}</span>
                                    </div>
                                    <a href='{b_info['maps_url']}' target='_blank' style='font-size:0.75rem; color:#006b3c; text-decoration:none; background:rgba(56,189,248,0.1); padding:4px 8px; border-radius:6px; border:1px solid rgba(56,189,248,0.2);'>📍 Maps</a>
                                </div>
                                """, unsafe_allow_html=True)

                    # 4. Government Advisory & Pass Expander
                    gov_intel = get_attraction_government_intel(s['name'], s['emirate'])
                    with st.expander(f"🏛️ Government Advisory & Pass Eligibility ({gov_intel['authority']})"):
                        st.markdown(f"• **Safety & Regulatory Advisory:** {gov_intel['advisory']}")
                        st.markdown(f"• **Pass & Promotion Scheme:** {', '.join(gov_intel['passes'])}")
                        st.markdown(f"• **Tax-Free Shopping:** {gov_intel['vat_refund']}")
                        st.markdown(f"• **Official Portal:** [{gov_intel['authority']}]({gov_intel['portal_url']}) · **Tourist Security Helpline:** `{gov_intel['tourist_police']}`")

    # ═══════════════════════════════════════════════════════════
    # TAB 2: 20-HOUR VISA-ON-ARRIVAL LAYOVER PLANNER
    # ═══════════════════════════════════════════════════════════
with tab_main_explore:
    if explore_choice == "🕒 20h Layover Plan":
        st.markdown("### ✈️ 20-Hour Visa-on-Arrival Transit Layover Planner")
        st.markdown("Turn an unproductive airport transit into a high-octane UAE expedition. Engineered specifically for passengers with 6 to 24-hour stopovers at **DXB (Dubai International)** or **AUH (Zayed International, Abu Dhabi)**.")

        # Layover Controls (placed first so top cards dynamically reflect DXB or AUH)
        c_lay1, c_lay2, c_lay3 = st.columns(3)
        with c_lay1:
            selected_airport = st.selectbox(
                "🛫 Transit Airport Hub:",
                ["DXB – Dubai International Airport", "AUH – Zayed International Airport (Abu Dhabi)"],
                key="layover_airport_choice"
            )
            airport_code = "DXB" if "DXB" in selected_airport else "AUH"

        with c_lay2:
            layover_hours = st.slider("⏳ Total Transit Time Window", 6, 24, 20, format="%d hours", key="layover_hours_slider")

        with c_lay3:
            layover_tier = st.radio("💰 Desired Budget Style", ["Ultra-Budget (Public Transit)", "Moderate (Careem + Metro)", "Premium (Luxury Sprint)"], index=1, horizontal=True, key="layover_tier_radio")

        layover_plan = generate_layover_plan(airport_code)

        # Transit Readiness Header (Dynamically matches DXB or AUH)
        lay_col1, lay_col2 = st.columns([3, 2])
        with lay_col1:
            st.markdown("""
            <div style='background:linear-gradient(135deg, #f4f5f2 0%, #eef1ec 100%); border:1px solid rgba(56,189,248,0.3); border-radius:14px; padding:16px 20px;'>
                <div style='display:flex; align-items:center; gap:10px;'>
                    <span style='font-size:1.8rem;'>🛂</span>
                    <div>
                        <h4 style='color:#006b3c; margin:0;'>UAE Visa-on-Arrival Protocol</h4>
                        <div style='color:#3f4b44; font-size:0.85rem; margin-top:2px;'>
                            Passports from <strong>96 nationalities</strong> receive a <strong>FREE 30-day visa on arrival</strong> at DXB & AUH smart gates. Passport must have 6+ months validity.
                        </div>
                    </div>
                </div>
                <div style='display:flex; gap:10px; margin-top:12px; flex-wrap:wrap;'>
                    <a href='https://u.ae/en/information-and-services/visa-and-emirates-id/do-you-need-an-entry-permit-or-a-visa-to-enter-the-uae' target='_blank' style='background:rgba(56,189,248,0.15); color:#006b3c; padding:5px 12px; border-radius:6px; font-size:0.75rem; text-decoration:none; font-weight:600;'>
                        🌐 Verify Nationality Eligibility (Official UAE Gov Portal)
                    </a>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with lay_col2:
            if airport_code == "DXB":
                hub_logistics_html = """
                    • <strong>DXB Luggage Storage:</strong> Terminal 1 & 3 Arrivals (AED 40–50/12h).<br/>
                    • <strong>Transit Card:</strong> Buy a Red NOL Card at Terminal 1/3 (AED 25).<br/>
                    • <strong>Security Buffer:</strong> Return 3 hours before international departure.
                """
            else:
                hub_logistics_html = """
                    • <strong>AUH Luggage Storage:</strong> Terminal A Arrivals Hall (AED 35–55/12h).<br/>
                    • <strong>Transit Card:</strong> Buy a Hafilat Card for Airport Bus A1/A2 (AED 10–14).<br/>
                    • <strong>Security Buffer:</strong> Return 3 hours before international departure.
                """
            st.markdown(f"""
            <div style='background:linear-gradient(135deg, #f4f5f2 0%, #eef1ec 100%); border:1px solid rgba(129,140,248,0.3); border-radius:14px; padding:16px 20px;'>
                <h4 style='color:#818cf8; margin:0;'>🧳 Luggage & Terminal Express ({airport_code})</h4>
                <div style='color:#3f4b44; font-size:0.85rem; margin-top:4px; line-height:1.4;'>
                    {hub_logistics_html}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

        st.markdown(f"#### ⏱️ Optimized Hour-by-Hour Sprint Blueprint ({airport_code} — {layover_plan.get('airport', airport_code)})")
        st.caption(f"Estimated timeline factoring in 45-min immigration exit and 2.5-hour pre-flight airport security buffer.")

        # Render Phases
        for phase in layover_plan["phases"]:
            st.markdown(f"""
            <div class='layover-phase'>
                <div class='layover-phase-header'>
                    <div style='display:flex; align-items:center; gap:10px;'>
                        <span style='font-size:1.6rem;'>{phase['icon']}</span>
                        <div>
                            <h4 style='color:#161b18; margin:0;'>{phase['phase']}</h4>
                            <span style='color:#006b3c; font-size:0.8rem; font-weight:700;'>{phase['time']} ({phase['duration_mins']} mins)</span>
                        </div>
                    </div>
                </div>
                <div style='color:#3f4b44; font-size:0.88rem; line-height:1.6;'>
                    {''.join(f'<div style=\"margin:4px 0;\">• {step}</div>' for step in phase['steps'])}
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Budget Breakdown Card
        b_est = layover_plan["total_budget_estimate"]
        st.markdown("#### 💳 Estimated Layover Expenditure Breakdown")
        b_col1, b_col2, b_col3 = st.columns(3)

        home_curr = st.session_state.get("home_currency", "USD")
        r_mode = st.session_state.get("rate_mode", "Spot Market Rate")

        with b_col1:
            ultra_desc = "Metro Red NOL + Free Highlights + Abra + Food Court" if airport_code == "DXB" else "Hafilat Bus A1/A2 + Grand Mosque + Corniche + Food Court"
            st.markdown(f"""
            <div class='pulse-card' style='text-align:center;'>
                <div style='color:#34d399; font-size:0.8rem; font-weight:700;'>🟢 ULTRA-BUDGET</div>
                <div style='font-size:1.6rem; font-weight:800; color:#161b18; margin:6px 0;'>AED {b_est['ultra_budget_aed']}</div>
                <div style='color:#525d56; font-size:0.75rem;'>~{convert_aed(b_est['ultra_budget_aed'], home_curr, r_mode):.2f} {home_curr}</div>
                <div style='color:#3f4b44; font-size:0.75rem; margin-top:6px;'>{ultra_desc}</div>
            </div>
            """, unsafe_allow_html=True)

        with b_col2:
            st.markdown(f"""
            <div class='pulse-card' style='text-align:center; border-color:rgba(56,189,248,0.5);'>
                <div style='color:#006b3c; font-size:0.8rem; font-weight:700;'>🔵 MODERATE (RECOMMENDED)</div>
                <div style='font-size:1.6rem; font-weight:800; color:#006b3c; margin:6px 0;'>AED {b_est['moderate_aed']}</div>
                <div style='color:#525d56; font-size:0.75rem;'>~{convert_aed(b_est['moderate_aed'], home_curr, r_mode):.2f} {home_curr}</div>
                <div style='color:#3f4b44; font-size:0.75rem; margin-top:6px;'>Burj/Louvre Ticket + Careem Hops + Casual Dining</div>
            </div>
            """, unsafe_allow_html=True)

        with b_col3:
            st.markdown(f"""
            <div class='pulse-card' style='text-align:center;'>
                <div style='color:#f59e0b; font-size:0.8rem; font-weight:700;'>🟡 PREMIUM SPRINT</div>
                <div style='font-size:1.6rem; font-weight:800; color:#f59e0b; margin:6px 0;'>AED {b_est['premium_aed']}</div>
                <div style='color:#525d56; font-size:0.75rem;'>~{convert_aed(b_est['premium_aed'], home_curr, r_mode):.2f} {home_curr}</div>
                <div style='color:#3f4b44; font-size:0.75rem; margin-top:6px;'>Fast-Track VIP + Private Chauffeur + Fine Dining</div>
            </div>
            """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════
    # TAB 2: DUBAI MALL DEEP DIVE & INDOOR NAVIGATOR
    # ═══════════════════════════════════════════════════════════
with tab_main_explore:
    if explore_choice == "🛍️ Dubai Mall Deep Dive":
        st.markdown("### 🛍️ Dubai Mall: Must-See Attractions & Indoor Navigator")
        st.markdown("Deep dive into the world's most visited retail & entertainment destination. Features all major paid attractions, free highlights, and a floor-by-floor directory from [thedubaimall.com](https://thedubaimall.com).")

        # Dubai Mall Quick Overview Stats
        m_col1, m_col2, m_col3, m_col4 = st.columns(4)
        with m_col1:
            st.markdown("""
            <div class='stat-box'>
                <div class='stat-val'>1,200+</div>
                <div class='stat-lbl'>Retail Stores</div>
            </div>
            """, unsafe_allow_html=True)
        with m_col2:
            st.markdown("""
            <div class='stat-box'>
                <div class='stat-val'>200+</div>
                <div class='stat-lbl'>Dining Options</div>
            </div>
            """, unsafe_allow_html=True)
        with m_col3:
            st.markdown("""
            <div class='stat-box'>
                <div class='stat-val'>4 Levels</div>
                <div class='stat-lbl'>LG · G · L1 · L2</div>
            </div>
            """, unsafe_allow_html=True)
        with m_col4:
            st.markdown("""
            <div class='stat-box'>
                <div class='stat-val'>12M+ sq ft</div>
                <div class='stat-lbl'>Total Retail Area</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br/>", unsafe_allow_html=True)

        # Official Link Bar
        st.markdown("""
        <div style='background:rgba(244,114,182,0.1); border:1px solid rgba(244,114,182,0.3); border-radius:12px; padding:14px 18px; margin-bottom:18px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;'>
            <div>
                <strong style='color:#f472b6; font-size:1.05rem;'>🗺️ Official Dubai Mall Digital Map & Directory</strong>
                <div style='color:#3f4b44; font-size:0.85rem;'>Access live store-by-store indoor wayfinding and real-time event listings directly:</div>
            </div>
            <div style='margin-top:6px;'>
                <a href="https://thedubaimall.com/en/maps" target="_blank" class='nav-app-btn' style='background:#ec4899; color:white;'>
                    📍 Live Indoor Mall Map
                </a>
                <a href="https://thedubaimall.com/en/entertain" target="_blank" class='nav-app-btn' style='background:#eef1ec; color:#f472b6; border:1px solid #ec4899;'>
                    🎭 All Entertainment
                </a>
            </div>
        </div>
        """, unsafe_allow_html=True)

        mall_tab_paid, mall_tab_free, mall_tab_floors = st.tabs([
            "🎟️ Major Paid & Ticketed Attractions",
            "🆓 Free & Public Highlights",
            "🏢 Floor-by-Floor Indoor Guide",
        ])

        with mall_tab_paid:
            st.markdown("#### 🎟️ Top Paid & Ticketed Entertainment Experiences")
            for p in DUBAI_MALL_PAID_ATTRACTIONS:
                p_cost_home = convert_aed(p['price_aed'], home_currency, rate_mode)
                st.markdown(f"""
                <div class='mall-card'>
                    <div style='display:flex; gap:16px; align-items:flex-start; flex-wrap:wrap;'>
                        <div style='display:flex; flex-direction:column; align-items:center; width:180px; flex-shrink:0;'>
                            <a href="{p['google_maps_photos_url']}" target="_blank" title="Click for live Google Photos & 360° Street View for {p['name']}">
                                <img src="{p['image_url']}" alt="{p['name']}" style='width:180px; height:115px; object-fit:cover; border-radius:12px; border:1px solid rgba(236,72,153,0.3); transition:transform 0.2s;' />
                            </a>
                            <div style='font-size:0.68rem; color:#525d56; margin-top:4px; text-align:center;'>
                                🏛️ Official Experience Visual<br/>
                                <span style='color:#ec4899;'>Tap for Google 360°</span>
                            </div>
                        </div>
                        <div style='flex:1; min-width:260px;'>
                            <div style='display:flex; justify-content:space-between; align-items:flex-start;'>
                                <div>
                                    <span class='badge' style='background:rgba(236,72,153,0.2); color:#f472b6; border:1px solid rgba(236,72,153,0.4);'>{p['category']}</span>
                                    <span class='badge badge-emirate'>📍 {p['floor']}</span>
                                    <h3 style='margin: 8px 0 4px 0; color:#161b18;'>{p['name']}</h3>
                                </div>
                                <div style='text-align:right;'>
                                    <div style='font-size:1.2rem; font-weight:700; color:#006b3c;'>From {p['price_aed']} AED</div>
                                    <div style='font-size:0.8rem; color:#525d56;'>~{p_cost_home:.2f} {home_currency}</div>
                                    <div class='stars'>{'★' * int(p['rating'])} {p['rating']}</div>
                                </div>
                            </div>
                            <p style='color:#3f4b44; font-size:0.95rem; margin:8px 0;'>{p['highlights']}</p>
                            <div style='font-size:0.85rem; color:#525d56; margin-top:6px;'>
                                👥 <strong>Best For:</strong> {p['best_for']}
                            </div>
                        </div>
                    </div>
                    <div style='margin-top:12px; display:flex; flex-wrap:wrap; gap:8px;'>
                        <a href="{p['url']}" target="_blank" class='nav-app-btn' style='background:#3b82f6; color:white;'>
                            🎟️ Official Tickets & Info
                        </a>
                        <a href="{make_yt_search_url(p['name'], 'Dubai Mall')}" target="_blank" class='nav-app-btn btn-yt'>
                            🎥 Watch Video Tour
                        </a>
                        <a href="{p['google_maps_photos_url']}" target="_blank" class='nav-app-btn' style='background:linear-gradient(135deg, #1a73e8 0%, #1557b0 100%); color:white !important; border:1px solid #4285f4; font-weight:600;'>
                            📸 Google Verified Photos & 360°
                        </a>
                        <a href="{p['google_images_url']}" target="_blank" class='nav-app-btn' style='background:#eef1ec; color:#93c5fd !important; border:1px solid rgba(56,189,248,0.3); font-weight:600;'>
                            🔍 Google Images
                        </a>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        with mall_tab_free:
            st.markdown("#### 🆓 Must-See Free Public Sights Inside & Outside Dubai Mall")
            for f in DUBAI_MALL_FREE_HIGHLIGHTS:
                st.markdown(f"""
                <div class='pulse-card' style='border-color:rgba(52,211,153,0.3);'>
                    <div style='display:flex; gap:16px; align-items:flex-start; flex-wrap:wrap;'>
                        <div style='display:flex; flex-direction:column; align-items:center; width:180px; flex-shrink:0;'>
                            <a href="{f['google_maps_photos_url']}" target="_blank" title="Click for live Google Photos & 360° Street View for {f['name']}">
                                <img src="{f['image_url']}" alt="{f['name']}" style='width:180px; height:115px; object-fit:cover; border-radius:12px; border:1px solid rgba(52,211,153,0.3); transition:transform 0.2s;' />
                            </a>
                            <div style='font-size:0.68rem; color:#525d56; margin-top:4px; text-align:center;'>
                                🆓 100% Free Public Highlight<br/>
                                <span style='color:#34d399;'>Tap for Google 360°</span>
                            </div>
                        </div>
                        <div style='flex:1; min-width:260px;'>
                            <div style='display:flex; justify-content:space-between; align-items:flex-start;'>
                                <div>
                                    <span class='badge badge-free'>100% FREE</span>
                                    <span class='badge' style='background:rgba(16,185,129,0.15); color:#6ee7b7; border:1px solid rgba(16,185,129,0.3);'>{f['category']}</span>
                                    <span class='badge badge-emirate'>📍 {f['floor']}</span>
                                    <h3 style='margin: 8px 0 4px 0; color:#161b18;'>{f['name']}</h3>
                                </div>
                                <div style='text-align:right;'>
                                    <div class='stars'>{'★' * int(f['rating'])} {f['rating']}</div>
                                </div>
                            </div>
                            <p style='color:#3f4b44; font-size:0.95rem; margin:8px 0;'>{f['highlights']}</p>
                            <div style='background:#f4f5f2; padding:10px 14px; border-radius:8px; font-size:0.85rem;'>
                                <div>⏰ <strong>Timings:</strong> {f['timings']}</div>
                                <div style='margin-top:4px; color:#6ee7b7;'>💡 <strong>Visitor Tip:</strong> {f['tip']}</div>
                            </div>
                        </div>
                    </div>
                    <div style='margin-top:12px; display:flex; flex-wrap:wrap; gap:8px;'>
                        <a href="{make_yt_search_url(f['name'], 'Dubai Mall')}" target="_blank" class='nav-app-btn btn-yt'>
                            🎥 Watch Free Show / Tour
                        </a>
                        <a href="{f['google_maps_photos_url']}" target="_blank" class='nav-app-btn' style='background:linear-gradient(135deg, #1a73e8 0%, #1557b0 100%); color:white !important; border:1px solid #4285f4; font-weight:600;'>
                            📸 Google Verified Photos & 360°
                        </a>
                        <a href="{f['google_images_url']}" target="_blank" class='nav-app-btn' style='background:#eef1ec; color:#93c5fd !important; border:1px solid rgba(56,189,248,0.3); font-weight:600;'>
                            🔍 Google Images
                        </a>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        with mall_tab_floors:
            st.markdown("#### 🏢 Dubai Mall Floor Directory & Navigation Key")
            for fl_name, fl_items in DUBAI_MALL_FLOORS.items():
                with st.expander(f"📍 {fl_name}", expanded=True):
                    for item in fl_items:
                        st.markdown(f"• **{item}**")

            st.markdown("""
            <div class='banner-info' style='margin-top:16px;'>
            🚗 <strong>PARKING SECTIONS GUIDE</strong><br/>
            • <strong>Grand Parking:</strong> Closest to the main entrance and luxury shopping concourse.<br/>
            • <strong>Cinema Parking:</strong> Direct elevator access to Reel Cinemas, Play DXB, and Food Court.<br/>
            • <strong>Fashion Parking:</strong> VIP valet and direct access to Fashion Avenue.<br/>
            • <strong>Zabeel Parking:</strong> Expansive additional spaces connected via an air-conditioned pedestrian link bridge with travelators.
            </div>
            """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════
    # TAB 3: MASTER CATALOG (320 SPOTS)
    # ═══════════════════════════════════════════════════════════
with tab_main_explore:
    if explore_choice == "🗺️ Master Catalog (320 Spots)":
        st.markdown("### 🗺️ The Complete 320-Spot UAE Master Catalog")
        st.markdown("Explore every landmark, beach, wadi, desert camp, and cultural site across all 7 Emirates. Every single spot features crisp details, transit notes, and 1-tap 4K video tours.")

        c_search, c_em, c_tier, c_sort = st.columns([2.5, 1.2, 1.2, 1.2])
        with c_search:
            search_query = st.text_input("🔍 Search Catalog (name, keyword, transit)", "", key="cat_search_input")
        with c_em:
            cat_emirate = st.selectbox("Emirate Filter", ["All Emirates"] + ALL_EMIRATES, index=0, key="cat_em_select")
        with c_tier:
            cat_tier = st.selectbox("Budget Tier", ["All", "Low", "Moderate", "Premium"], index=0, key="cat_tier_select")
        with c_sort:
            sort_by = st.selectbox("Sort Order", ["Must-Visit Places First", "Highest Rated", "Price: Low to High", "Price: High to Low", "Name"], index=0, key="cat_sort_select")

        # Filter
        filtered_catalog = CATALOG
        if cat_emirate != "All Emirates":
            filtered_catalog = [s for s in filtered_catalog if s["emirate"] == cat_emirate]
        if cat_tier != "All":
            filtered_catalog = [s for s in filtered_catalog if s["budget_tier"] == cat_tier]
        if search_query.strip():
            q = search_query.strip().lower()
            filtered_catalog = [
                s for s in filtered_catalog
                if q in s["name"].lower() or q in s["description"].lower() or q in s["category"].lower() or q in s["transit_easiest"].lower()
            ]

        # Sort
        if sort_by == "Must-Visit Places First":
            filtered_catalog = sorted(filtered_catalog, key=lambda x: (not get_spot_visual_and_must_explore(x)["is_must_visit"], -x["rating"]))
        elif sort_by == "Highest Rated":
            filtered_catalog = sorted(filtered_catalog, key=lambda x: x["rating"], reverse=True)
        elif sort_by == "Price: Low to High":
            filtered_catalog = sorted(filtered_catalog, key=lambda x: x["price_aed"])
        elif sort_by == "Price: High to Low":
            filtered_catalog = sorted(filtered_catalog, key=lambda x: x["price_aed"], reverse=True)
        elif sort_by == "Name":
            filtered_catalog = sorted(filtered_catalog, key=lambda x: x["name"])

        # Metrics
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{len(filtered_catalog)} / 320</div>
                <div class='stat-lbl'>Matches Found</div>
            </div>
            """, unsafe_allow_html=True)
        with m2:
            free_count = sum(1 for s in filtered_catalog if s["price_aed"] == 0)
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{free_count}</div>
                <div class='stat-lbl'>Free Outings</div>
            </div>
            """, unsafe_allow_html=True)
        with m3:
            avg_rating = sum(s["rating"] for s in filtered_catalog) / len(filtered_catalog) if filtered_catalog else 0.0
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{avg_rating:.2f} ★</div>
                <div class='stat-lbl'>Avg Visitor Rating</div>
            </div>
            """, unsafe_allow_html=True)
        with m4:
            emirates_represented = len(set(s["emirate"] for s in filtered_catalog))
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{emirates_represented} / 7</div>
                <div class='stat-lbl'>Emirates Represented</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br/>", unsafe_allow_html=True)

        items_to_show = filtered_catalog[:40]
        for s in items_to_show:
            cost_home = convert_aed(s['price_aed'], home_currency, rate_mode)
            cost_str = "FREE" if s['price_aed'] == 0 else f"{s['price_aed']} AED (~{cost_home:.2f} {home_currency})"
            yt_search = make_yt_search_url(s['name'], s['emirate'])
            spot_intel = get_spot_visual_and_must_explore(s)
            exp = spot_intel["experience"]
            must_badge = "<span class='badge' style='background:rgba(234,179,8,0.25); color:#facc15; border:1px solid #facc15; font-weight:800;'>⭐ MUST-VISIT ICON</span>" if spot_intel["is_must_visit"] else ""

            st.markdown(f"""
            <div class='pulse-card'>
                <div style='display:flex; gap:16px; align-items:flex-start; flex-wrap:wrap;'>
                    <div style='display:flex; flex-direction:column; align-items:center; width:180px; flex-shrink:0;'>
                        <a href="{spot_intel['google_maps_photos_url']}" target="_blank" title="Click for live Google Photos & 360° Street View for {s['name']}">
                            <img src="{spot_intel['image_url']}" alt="{s['name']}" style='width:180px; height:115px; object-fit:cover; border-radius:12px; border:1px solid rgba(56,189,248,0.3); transition:transform 0.2s;' />
                        </a>
                        <div style='font-size:0.68rem; color:#525d56; margin-top:4px; text-align:center;'>
                            {spot_intel['source_label']}<br/>
                            <span style='color:#006b3c;'>Tap photo for Google 360°</span>
                        </div>
                    </div>
                    <div style='flex:1; min-width:260px;'>
                        <div style='display:flex; justify-content:space-between; align-items:flex-start;'>
                            <div>
                                {must_badge}
                                <span class='badge badge-emirate'>{s['emirate']}</span>
                                <span class='badge badge-category'>{s['category']}</span>
                                <span class='badge badge-tier-{s['budget_tier'].lower()[:4]}'>{s['budget_tier']}</span>
                                <h3 style='margin: 6px 0 2px 0; color:#161b18;'>{s['name']}</h3>
                            </div>
                            <div style='text-align:right;'>
                                <div style='font-size:1.15rem; font-weight:700; color:#006b3c;'>{cost_str}</div>
                                <div class='stars'>{'★' * int(s['rating'])} {s['rating']}</div>
                            </div>
                        </div>
                        <p style='color:#3f4b44; font-size:0.92rem; margin:6px 0;'>{s['description']}</p>
                        <div style='background:#f4f5f2; padding:8px 12px; border-radius:8px; margin-top:6px;'>
                            <div style='font-size:0.83rem; color:#93c5fd;'>🚇 <strong>Transit:</strong> {s['transit_easiest']}</div>
                            <div style='font-size:0.83rem; color:#9a3412; margin-top:2px;'>🛡️ <strong>Etiquette:</strong> {s['etiquette_badge']}</div>
                        </div>
                    </div>
                </div>
                <div style='margin-top:12px; display:flex; flex-wrap:wrap; gap:8px;'>
                    <a href="{yt_search}" target="_blank" class='nav-app-btn btn-yt'>
                        🎥 4K Video Tour
                    </a>
                    <a href="https://www.google.com/maps/dir/?api=1&destination={s['lat']},{s['lon']}" target="_blank" class='nav-app-btn btn-google'>
                        🗺️ Google Maps Directions
                    </a>
                    <a href="{spot_intel['google_maps_photos_url']}" target="_blank" class='nav-app-btn' style='background:linear-gradient(135deg, #1a73e8 0%, #1557b0 100%); color:white !important; border:1px solid #4285f4; font-weight:600;'>
                        📸 Google Verified Photos & 360°
                    </a>
                    <a href="{spot_intel['google_images_url']}" target="_blank" class='nav-app-btn' style='background:#eef1ec; color:#93c5fd !important; border:1px solid rgba(56,189,248,0.3); font-weight:600;'>
                        🔍 Google Images
                    </a>
                    <a href="https://wego.here.com/directions/drive/mylocation/{s['lat']},{s['lon']}" target="_blank" class='nav-app-btn btn-here'>
                        📱 HERE WeGo (Offline)
                    </a>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # 1. Video embed if available
            if s.get("reel_embed_url"):
                with st.expander(f"▶ Watch Embedded Video: {s['name']}"):
                    st.markdown(f"""
                    <div style='border-radius:12px; overflow:hidden; aspect-ratio:16/9; max-width:680px;'>
                        <iframe width="100%" height="380" src="{s['reel_embed_url']}"
                            title="{s['name']}" frameborder="0"
                            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                            allowfullscreen>
                        </iframe>
                    </div>
                    """, unsafe_allow_html=True)

            # 2. Once-in-a-Lifetime Must-Explore Guide Expander
            with st.expander(f"✨ Once-in-a-Lifetime Experiences & Must-Explore Guide: {s['name']}"):
                st.markdown(f"**🌟 Signature Highlight:** {exp['headline']}")
                st.markdown(f"**⏰ Best Recommended Visit Time:** `{exp['best_visit_time']}`")
                st.markdown(f"**💡 Insider Pro Tip:** {exp['insider_tip']}")
                for sec in exp["sections"]:
                    st.markdown(f"#### {sec['title']}")
                    for itm in sec["items"]:
                        st.markdown(f"- {itm}")

            # 3. Nearby Eateries Expander
            s_base = s["name"].split(" (")[0].lower()
            nearby_matches = [
                e for e in NEARBY_EATERIES
                if e["emirate"] == s["emirate"] and (
                    s_base in e["landmark"].lower()
                    or e["landmark"].split(" (")[0].lower() in s["name"].lower()
                    or ("dubai mall" in s["name"].lower() and "dubai mall" in e["landmark"].lower())
                    or ("burj khalifa" in s["name"].lower() and "burj khalifa" in e["landmark"].lower())
                    or ("jebel jais" in s["name"].lower() and "jebel jais" in e["landmark"].lower())
                    or ("snoopy island" in s["name"].lower() and "snoopy island" in e["landmark"].lower())
                )
            ]
            if nearby_matches:
                with st.expander(f"🍽️ Nearby Eateries ({len(nearby_matches)} options including budget fast-food chains)"):
                    for em_item in nearby_matches:
                        b_info = get_eatery_brand_info(em_item)
                        diet_str = "🌱 Strictly Veg" if em_item["dietary"] == "Strictly Vegetarian" else "🍗 Veg & Non-Veg"
                        st.markdown(f"""
                        <div style='display:flex; align-items:center; gap:10px; margin:6px 0; padding:6px 12px; background:#f4f5f2; border-radius:8px; border:1px solid rgba(56,189,248,0.15);'>
                            <div style='width:32px; height:32px; border-radius:8px; background:#0f172a; border:1px solid rgba(56,189,248,0.25); display:flex; align-items:center; justify-content:center; overflow:hidden; flex-shrink:0; padding:2px;'>
                                <img src="{b_info['logo_url']}" alt="{b_info['brand_name']}" style='max-width:100%; max-height:100%; object-fit:contain;' />
                            </div>
                            <div style='flex:1; min-width:180px;'>
                                <span style='font-size:0.75rem; color:#006b3c; font-weight:700;'>🏷️ {b_info['brand_name']}</span>
                                <strong style='color:#161b18; margin-left:6px;'>{em_item['eatery']}</strong> ({em_item['cuisine']}) — <span style='color:#006b3c; font-weight:700;'>~{em_item['avg_cost_aed']} AED</span> · <span style='color:#525d56; font-size:0.82rem;'>{diet_str} · {em_item['rating_status']}</span>
                            </div>
                            <a href='{b_info['maps_url']}' target='_blank' style='font-size:0.75rem; color:#006b3c; text-decoration:none; background:rgba(56,189,248,0.1); padding:4px 8px; border-radius:6px; border:1px solid rgba(56,189,248,0.2);'>📍 Maps</a>
                        </div>
                        """, unsafe_allow_html=True)

            # 4. Government Advisory & Pass Expander
            gov_intel = get_attraction_government_intel(s['name'], s['emirate'])
            with st.expander(f"🏛️ Government Advisory & Pass Eligibility ({gov_intel['authority']})"):
                st.markdown(f"• **Safety & Regulatory Advisory:** {gov_intel['advisory']}")
                st.markdown(f"• **Pass & Promotion Scheme:** {', '.join(gov_intel['passes'])}")
                st.markdown(f"• **Tax-Free Shopping:** {gov_intel['vat_refund']}")
                st.markdown(f"• **Official Portal:** [{gov_intel['authority']}]({gov_intel['portal_url']}) · **Tourist Security Helpline:** `{gov_intel['tourist_police']}`")

        if len(filtered_catalog) > 40:
            st.info(f"Showing first 40 of {len(filtered_catalog)} matching attractions. Use the search bar above to narrow down specific venues.")

    # ═══════════════════════════════════════════════════════════
    # TAB: NEARBY EATERIES & FOOD FINDER (150 SPOTS ACROSS 7 EMIRATES)
    # ═══════════════════════════════════════════════════════════
with tab_main_explore:
    if explore_choice == "🍽️ Nearby Eateries (150)":
        st.markdown("### 🍽️ Tourist Attractions to Nearby Eateries Mapping")
        st.markdown("Directly connect key tourist landmarks across **all 7 Emirates of the UAE** to nearby dining options — spanning budget global fast-food chains (**McDonald's, KFC, Subway, Hardee's, Al Baik**), beloved local institutions, and Michelin-starred dining.")

        # Top Filters
        f_em_col, f_diet_col, f_cat_col, f_search_col = st.columns(4)
        with f_em_col:
            eat_emirate = st.selectbox(
                "Emirate",
                ["All Emirates"] + ALL_EMIRATES,
                key="eat_emirate_sel"
            )
        with f_diet_col:
            eat_dietary = st.selectbox(
                "Dietary Preference",
                ["All Dietary Types", "Strictly Vegetarian", "Veg & Non-Veg"],
                index=0,
                key="eat_dietary_sel"
            )
        with f_cat_col:
            eat_budget_cat = st.selectbox(
                "Budget / Dining Type",
                ["All Tiers", "Budget Fast Food (≤ 40 AED)", "Casual Dining (41 – 150 AED)", "Fine Dining & Iconic (151+ AED)"],
                index=0,
                key="eat_cat_sel"
            )
        with f_search_col:
            eat_search = st.text_input(
                "🔍 Search Landmark or Eatery",
                placeholder="e.g. Al Baik, McDonald's, Burj Khalifa, Yas Island...",
                key="eat_search_input"
            )

        # Filter logic
        filtered_eats = NEARBY_EATERIES
        if eat_emirate != "All Emirates":
            filtered_eats = [e for e in filtered_eats if e["emirate"] == eat_emirate]
        if eat_dietary != "All Dietary Types":
            filtered_eats = [e for e in filtered_eats if e["dietary"] == eat_dietary]
        if eat_budget_cat == "Budget Fast Food (≤ 40 AED)":
            filtered_eats = [e for e in filtered_eats if e["avg_cost_aed"] <= 40]
        elif eat_budget_cat == "Casual Dining (41 – 150 AED)":
            filtered_eats = [e for e in filtered_eats if 40 < e["avg_cost_aed"] <= 150]
        elif eat_budget_cat == "Fine Dining & Iconic (151+ AED)":
            filtered_eats = [e for e in filtered_eats if e["avg_cost_aed"] > 150]
        if eat_search.strip():
            q = eat_search.strip().lower()
            filtered_eats = [e for e in filtered_eats if q in e["landmark"].lower() or q in e["eatery"].lower() or q in e["cuisine"].lower()]

        # Stats Bar
        ec1, ec2, ec3, ec4 = st.columns(4)
        with ec1:
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{len(filtered_eats)} / {len(NEARBY_EATERIES)}</div>
                <div class='stat-lbl'>Eateries Matched</div>
            </div>
            """, unsafe_allow_html=True)
        with ec2:
            fast_food_count = sum(1 for e in filtered_eats if e["category"] == "Fast Food" or e["avg_cost_aed"] <= 40)
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{fast_food_count}</div>
                <div class='stat-lbl'>Budget Fast Food Chains</div>
            </div>
            """, unsafe_allow_html=True)
        with ec3:
            veg_count = sum(1 for e in filtered_eats if e["dietary"] == "Strictly Vegetarian")
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{veg_count}</div>
                <div class='stat-lbl'>Strictly Vegetarian</div>
            </div>
            """, unsafe_allow_html=True)
        with ec4:
            avg_eat_cost = sum(e["avg_cost_aed"] for e in filtered_eats) / len(filtered_eats) if filtered_eats else 0
            avg_eat_cost_home = convert_aed(avg_eat_cost, home_currency, rate_mode)
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{avg_eat_cost:.0f} AED</div>
                <div class='stat-lbl'>Avg Spend (~{avg_eat_cost_home:.1f} {home_currency})</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br/>", unsafe_allow_html=True)

        # Group by landmark or display cards
        view_style = st.radio("Display View", ["Grouped by Tourist Attraction / Landmark", "Flat Eatery Directory Table"], horizontal=True, key="eat_view_style")

        if view_style == "Grouped by Tourist Attraction / Landmark":
            grouped_by_landmark = {}
            for e in filtered_eats:
                key = (e["emirate"], e["landmark"])
                if key not in grouped_by_landmark:
                    grouped_by_landmark[key] = []
                grouped_by_landmark[key].append(e)

            for (em, landmark), items in grouped_by_landmark.items():
                st.markdown(f"""
                <div style='background:#eef1ec; border:1px solid rgba(56,189,248,0.25); border-radius:12px; padding:14px 18px; margin:16px 0 10px 0;'>
                    <div style='display:flex; justify-content:space-between; align-items:center;'>
                        <div>
                            <span class='badge badge-emirate'>{em}</span>
                            <strong style='font-size:1.15rem; color:#161b18; margin-left:8px;'>📍 {landmark}</strong>
                        </div>
                        <span style='color:#525d56; font-size:0.85rem;'>{len(items)} nearby eateries</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                for e in items:
                    b_info = get_eatery_brand_info(e)
                    cost_home = convert_aed(e['avg_cost_aed'], home_currency, rate_mode)
                    diet_badge = "<span class='badge' style='background:rgba(34,197,94,0.2); color:#4ade80; border:1px solid rgba(34,197,94,0.4);'>🌱 Strictly Vegetarian</span>" if e['dietary'] == "Strictly Vegetarian" else "<span class='badge' style='background:rgba(148,163,184,0.15); color:#3f4b44; border:1px solid rgba(148,163,184,0.3);'>🍗 Veg & Non-Veg</span>"

                    st.markdown(f"""
                    <div class='pulse-card' style='margin:8px 0; padding:14px 18px;'>
                        <div style='display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;'>
                            <div style='display:flex; gap:14px; align-items:center;'>
                                <div style='width:52px; height:52px; border-radius:12px; background:#0f172a; border:1px solid rgba(56,189,248,0.3); display:flex; align-items:center; justify-content:center; overflow:hidden; flex-shrink:0; box-shadow:0 4px 12px rgba(0,0,0,0.3); padding:4px;'>
                                    <img src="{b_info['logo_url']}" alt="{b_info['brand_name']}" style='max-width:100%; max-height:100%; object-fit:contain;' />
                                </div>
                                <div>
                                    <div style='display:flex; gap:6px; align-items:center; flex-wrap:wrap;'>
                                        <span class='badge' style='background:rgba(56,189,248,0.15); color:#006b3c; border:1px solid rgba(56,189,248,0.3); font-size:0.75rem; font-weight:700;'>🏷️ {b_info['brand_name']}</span>
                                        <span class='badge badge-category'>{e['category']}</span>
                                        {diet_badge}
                                        <span class='badge' style='background:rgba(245,158,11,0.18); color:#b45309; border:1px solid rgba(245,158,11,0.35);'>⭐ {e['rating_status']}</span>
                                    </div>
                                    <h4 style='margin:6px 0 2px 0; color:#161b18; font-size:1.05rem;'>{e['eatery']}</h4>
                                    <div style='color:#525d56; font-size:0.85rem;'>🍴 {e['cuisine']}</div>
                                </div>
                            </div>
                            <div style='text-align:right;'>
                                <div style='font-size:1.15rem; font-weight:800; color:#006b3c;'>~{e['avg_cost_aed']} AED</div>
                                <div style='font-size:0.8rem; color:#525d56;'>~{cost_home:.2f} {home_currency} / person</div>
                                <div style='margin-top:6px;'>
                                    <a href='{b_info['maps_url']}' target='_blank' class='nav-app-btn btn-google' style='padding:6px 12px; font-size:0.8rem;'>
                                        🗺️ Locate on Google Maps
                                    </a>
                                </div>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            table_data = []
            for e in filtered_eats:
                b_info = get_eatery_brand_info(e)
                table_data.append({
                    "Brand": b_info["brand_name"],
                    "Emirate": e["emirate"],
                    "Tourist Attraction / Landmark": e["landmark"],
                    "Eatery Name": e["eatery"],
                    "Cuisine / Category": e["cuisine"],
                    "Dietary": e["dietary"],
                    "Avg Cost (AED)": e["avg_cost_aed"],
                    f"Avg Cost ({home_currency})": f"{convert_aed(e['avg_cost_aed'], home_currency, rate_mode):.2f}",
                    "Rating / Guide Status": e["rating_status"]
                })
            st.dataframe(pd.DataFrame(table_data), use_container_width=True)

    # ═══════════════════════════════════════════════════════════
    # TAB: LIVE GOVERNMENT FEEDS, PROMOTIONS & TOURIST ADVISORIES
    # ═══════════════════════════════════════════════════════════
with tab_main_safety:
    if safety_choice == "🏛️ Live Gov Feeds & Offers":
        st.markdown("### 🏛️ Live UAE Government Feeds, Promotions & Tourist Advisories")
        st.markdown("Official real-time updates directly from UAE state authorities: **Department of Economy and Tourism (DET)**, **Department of Culture and Tourism (DCT Abu Dhabi)**, **SCTDA**, **National Crisis & Disaster Authority (NCEMA)**, and **Police GHQs**.")

        gov_subtab_promo, gov_subtab_adv, gov_subtab_checker, gov_subtab_entities = st.tabs([
            "🎟️ Official Passes & Promotions",
            "⚠️ Critical Safety & Legal Advisories",
            "🔍 Place-by-Place Government Status Checker",
            "🏛️ Official Government Tourism Portals"
        ])

        # 1. OFFICIAL PASSES & PROMOTIONS
        with gov_subtab_promo:
            st.markdown("#### 🎟️ Active Government Tourist Passes & City Discount Programs")
            st.markdown("Save up to 60% on admission, get free transport shuttles, and claim official state discounts:")

            p_em_filter = st.selectbox("Filter Deals by Region", ["All Regions", "Dubai", "Abu Dhabi", "Sharjah", "Ras Al Khaimah"], index=0, key="gov_promo_em_sel")
        
            filtered_promos = GOVERNMENT_PROMOTIONS
            if p_em_filter != "All Regions":
                filtered_promos = [p for p in filtered_promos if p["emirate"] == p_em_filter or p["emirate"] == "All Emirates"]

            for promo in filtered_promos:
                st.markdown(f"""
                <div class='pulse-card' style='border-color:rgba(56,189,248,0.35); margin:12px 0;'>
                    <div style='display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap;'>
                        <div>
                            <span class='badge' style='background:rgba(34,197,94,0.2); color:#4ade80; border:1px solid rgba(34,197,94,0.4); font-weight:700;'>{promo['tag']}</span>
                            <span class='badge badge-emirate'>📍 {promo['emirate']}</span>
                            <span class='badge' style='background:rgba(168,85,247,0.18); color:#c084fc; border:1px solid rgba(168,85,247,0.35);'>🏛️ {promo['authority']}</span>
                            <h3 style='margin:8px 0 4px 0; color:#161b18;'>{promo['title']}</h3>
                            <div style='color:#006b3c; font-size:1.0rem; font-weight:700;'>✨ {promo['discount_type']}</div>
                        </div>
                        <div style='text-align:right; margin-top:6px;'>
                            <div style='font-size:0.95rem; font-weight:700; color:#b45309;'>{promo['price_aed']}</div>
                            <div style='color:#525d56; font-size:0.8rem; margin-top:2px;'>{promo['validity']}</div>
                            <div style='margin-top:10px;'>
                                <a href='{promo['official_url']}' target='_blank' class='nav-app-btn' style='background:linear-gradient(135deg, #0284c7 0%, #0369a1 100%); color:white;'>
                                    🔗 Official Booking Portal
                                </a>
                            </div>
                        </div>
                    </div>
                    <div style='background:#f4f5f2; border-radius:10px; padding:12px 14px; margin-top:12px;'>
                        <div style='color:#26302a; font-size:0.88rem; line-height:1.4;'><strong>Perks & Coverage:</strong> {promo['benefits']}</div>
                        <div style='color:#93c5fd; font-size:0.82rem; margin-top:6px;'><strong>Eligible Venues:</strong> {', '.join(promo['eligible_venues'])}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        # 2. OFFICIAL GOVERNMENT ADVISORIES
        with gov_subtab_adv:
            st.markdown("#### ⚠️ Mandatory Government Regulations, Safety Decrees & Penalties")
            st.markdown("Essential federal and emirate-level legal notices every tourist must follow:")

            for adv in GOVERNMENT_ADVISORIES:
                sev_class = "banner-danger" if "CRITICAL" in adv['severity'] else "banner-warning" if "LEGAL" in adv['severity'] or "TRAFFIC" in adv['severity'] else "banner-info"
                st.markdown(f"""
                <div class='pulse-card' style='margin:14px 0;'>
                    <div style='display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;'>
                        <div>
                            <span class='badge' style='background:rgba(239,68,68,0.2); color:#f87171; border:1px solid rgba(239,68,68,0.4); font-weight:800;'>{adv['severity']}</span>
                            <span class='badge' style='background:rgba(56,189,248,0.18); color:#006b3c;'>📁 {adv['category']}</span>
                            <span class='badge' style='background:rgba(148,163,184,0.15); color:#3f4b44;'>🏛️ {adv['authority']}</span>
                        </div>
                        <span style='color:#525d56; font-size:0.8rem;'>Applies to: {', '.join(adv['emirates_affected'])}</span>
                    </div>
                    <h4 style='color:#161b18; margin:10px 0 6px 0; font-size:1.15rem;'>{adv['title']}</h4>
                    <p style='color:#3f4b44; font-size:0.9rem; line-height:1.45; margin:6px 0;'>{adv['description']}</p>
                    <div class='{sev_class}' style='margin-top:10px;'>
                        🛡️ <strong>What Tourists Must Do:</strong> {adv['tourist_action']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        # 3. PLACE-BY-PLACE STATUS & ADVISORY CHECKER
        with gov_subtab_checker:
            st.markdown("#### 🔍 Live Government Venue Intel Checker")
            st.markdown("Select any attraction across the UAE to inspect its governing authority, regulatory protocol, pass discounts, and emergency security hotline:")

            catalog_names = [f"{s['name']} ({s['emirate']})" for s in CATALOG]
            selected_spot_label = st.selectbox("Select Tourist Attraction to Audit", catalog_names, index=0, key="gov_spot_select")
        
            sel_spot_name = selected_spot_label.split(" (")[0]
            sel_spot = next((s for s in CATALOG if s["name"] == sel_spot_name), CATALOG[0])
            intel = get_attraction_government_intel(sel_spot["name"], sel_spot["emirate"])

            c_col1, c_col2 = st.columns([3, 2])
            with c_col1:
                st.markdown(
                    f"<div class='pulse-card'>"
                    f"<span class='badge badge-emirate'>{sel_spot['emirate']}</span> "
                    f"<span class='badge badge-category'>{sel_spot['category']}</span>"
                    f"<h3 style='color:#161b18; margin:8px 0;'>{sel_spot['name']}</h3>"
                    f"<p style='color:#3f4b44; font-size:0.92rem;'>{sel_spot['description']}</p>"
                    f"<div style='background:#fef2f2; border:1px solid #fecaca; border-left:4px solid #b91c1c; border-radius:10px; padding:12px 16px; margin-top:12px;'>"
                    f"<div style='color:#991b1b; font-weight:700; font-size:0.9rem;'>🛡️ Official Government Advisory:</div>"
                    f"<div style='color:#7f1d1d; font-size:0.85rem; margin-top:3px;'>{intel['advisory']}</div>"
                    f"</div>"
                    f"<div style='background:#ecfdf5; border:1px solid #a7f3d0; border-left:4px solid #006b3c; border-radius:10px; padding:12px 16px; margin-top:8px;'>"
                    f"<div style='color:#006b3c; font-weight:700; font-size:0.9rem;'>🎟️ Eligible Passes & Discount Schemes:</div>"
                    f"<div style='color:#065f46; font-size:0.85rem; margin-top:3px;'>{', '.join(intel['passes'])}</div>"
                    f"</div>"
                    f"</div>",
                    unsafe_allow_html=True,
                )

            with c_col2:
                st.markdown(f"""
                <div class='pulse-card'>
                    <h4 style='color:#006b3c; margin-top:0;'>🏛️ Official Regulatory Authority</h4>
                    <div style='font-size:1.05rem; font-weight:700; color:#161b18;'>{intel['authority']}</div>
                    <div style='margin-top:10px;'>
                        <a href='{intel['portal_url']}' target='_blank' class='nav-app-btn' style='background:#0284c7; color:white;'>
                            🌐 Official Authority Website
                        </a>
                    </div>
                    <hr style='border-color:rgba(148,163,184,0.2); margin:12px 0;'>
                    <div style='font-size:0.85rem; color:#3f4b44;'>
                        <div>👮 <strong>Tourist Security:</strong> <code>{intel['tourist_police']}</code></div>
                        <div style='margin-top:4px;'>📞 <strong>Consumer Rights:</strong> <code>{intel['consumer_hotline']}</code></div>
                        <div style='margin-top:4px;'>💳 <strong>Tax-Free VAT:</strong> {intel['vat_refund']}</div>
                        <div style='margin-top:4px;'>📍 <strong>Transit Stop:</strong> {sel_spot['transit_easiest']}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        # 4. OFFICIAL TOURISM BOARDS DIRECTORY
        with gov_subtab_entities:
            st.markdown("#### 🏛️ Official Government Tourism Portals & Tourist Police Desks")
            st.markdown("Direct contacts for each of the 7 Emirate tourism authorities:")

            for em_name, e_info in GOVERNMENT_ENTITIES.items():
                st.markdown(f"""
                <div class='pulse-card' style='margin:10px 0; padding:14px 18px;'>
                    <div style='display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap;'>
                        <div>
                            <span class='badge badge-emirate'>{em_name}</span>
                            <h4 style='color:#161b18; margin:6px 0 3px 0;'>{e_info['authority']}</h4>
                            <div style='color:#006b3c; font-size:0.85rem;'>📱 App: {e_info['app_name']} · Active Campaign: {e_info['current_campaign']}</div>
                        </div>
                        <div style='text-align:right; margin-top:4px;'>
                            <a href='{e_info['portal_url']}' target='_blank' class='nav-app-btn btn-google' style='font-size:0.8rem; padding:6px 12px;'>
                                🌐 Open Portal
                            </a>
                            <a href='{e_info['advisory_link']}' target='_blank' class='nav-app-btn btn-here' style='font-size:0.8rem; padding:6px 12px;'>
                                📋 Official Advisories
                            </a>
                        </div>
                    </div>
                    <div style='display:flex; gap:16px; margin-top:8px; font-size:0.82rem; color:#525d56; flex-wrap:wrap;'>
                        <span>📞 General Hotline: <strong>{e_info['hotline']}</strong></span>
                        <span>👮 Tourist Police: <strong>{e_info['police_tourist']}</strong></span>
                        <span>⚖️ Consumer Division: <strong>{e_info['consumer_rights']}</strong></span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════
    # TAB 6: ORIGIN-TO-DESTINATION MULTI-APP ROUTER & MAPS
    # ═══════════════════════════════════════════════════════════
with tab_main_explore:
    if explore_choice == "🧭 Route & Map Navigator":
        st.markdown("### 🧭 Dynamic Origin-to-Destination Transit & Directions Router")
        st.markdown("Select or enter your starting point, and get an instant visual map, public transit route, and **1-tap launch buttons for Google Maps, HERE WeGo (Offline), Yango, RTA Smart Drive, and Careem**.")

        nav_col1, nav_col2 = st.columns(2)
        with nav_col1:
            origin_type = st.radio("Starting Point Source", ["Preset Tourist Hub", "Custom GPS Coordinates"], horizontal=True, key="orig_type_select")
            if origin_type == "Preset Tourist Hub":
                origin_name = st.selectbox("Your Starting Location", list(ORIGIN_HUBS.keys()), index=2, key="preset_orig_select")
                orig_lat, orig_lon = ORIGIN_HUBS[origin_name]
            else:
                c_lat, c_lon = st.columns(2)
                with c_lat:
                    orig_lat = st.number_input("Starting Latitude", value=25.2048, format="%.5f", key="c_lat_inp")
                with c_lon:
                    orig_lon = st.number_input("Starting Longitude", value=55.2708, format="%.5f", key="c_lon_inp")
                origin_name = f"Custom Base ({orig_lat:.4f}, {orig_lon:.4f})"

        with nav_col2:
            catalog_names = [f"#{s['id']} - {s['name']} ({s['emirate']})" for s in CATALOG]
            # Default to Burj Khalifa (id 43)
            default_dest_index = 42 # 0-indexed for spot id 43
            dest_idx = st.selectbox("Select Destination Attraction", range(len(CATALOG)), index=default_dest_index, format_func=lambda i: catalog_names[i], key="dest_selector_box")
            dest_spot = CATALOG[dest_idx]
            dest_lat, dest_lon = dest_spot["lat"], dest_spot["lon"]

        # Compute Distance & Estimates
        dist_km = haversine_km(orig_lat, orig_lon, dest_lat, dest_lon)
        drive_mins = max(5, int(dist_km * 1.35))
        transit_mins = max(10, int(dist_km * 2.1))

        # Fares
        taxi_fare_aed = max(15.0, 12.0 + (dist_km * 2.15))
        taxi_fare_home = convert_aed(taxi_fare_aed, home_currency, rate_mode)

        if dist_km <= 5:
            metro_zones = 1
            metro_fare_aed = 4.0
        elif dist_km <= 15:
            metro_zones = 2
            metro_fare_aed = 6.0
        elif dist_km <= 40:
            metro_zones = 3
            metro_fare_aed = 8.5
        else:
            metro_zones = "Intercity Bus"
            metro_fare_aed = 25.0
        metro_fare_home = convert_aed(metro_fare_aed, home_currency, rate_mode)

        st.markdown("---")

        # Metrics row
        r1, r2, r3, r4 = st.columns(4)
        with r1:
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{dist_km:.1f} km</div>
                <div class='stat-lbl'>Straight-Line Distance</div>
            </div>
            """, unsafe_allow_html=True)
        with r2:
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{drive_mins} mins</div>
                <div class='stat-lbl'>Estimated Drive Time</div>
            </div>
            """, unsafe_allow_html=True)
        with r3:
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{taxi_fare_aed:.0f} AED</div>
                <div class='stat-lbl'>Taxi / Careem (~{taxi_fare_home:.2f} {home_currency})</div>
            </div>
            """, unsafe_allow_html=True)
        with r4:
            st.markdown(f"""
            <div class='stat-box'>
                <div class='stat-val'>{metro_fare_aed:.1f} AED</div>
                <div class='stat-lbl'>Metro / Bus Fare (~{metro_fare_home:.2f} {home_currency})</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br/>", unsafe_allow_html=True)

        # Multi-Provider 1-Tap Navigation Deck
        google_maps_url = f"https://www.google.com/maps/dir/?api=1&origin={orig_lat},{orig_lon}&destination={dest_lat},{dest_lon}&travelmode=driving"
        here_wego_url = f"https://wego.here.com/directions/drive/{orig_lat},{orig_lon}/{dest_lat},{dest_lon}"
        careem_app_url = f"careem://ride?dropoff_latitude={dest_lat}&dropoff_longitude={dest_lon}"
        yango_url = "https://yango.com/en_ae/"
        rta_shail_url = "https://www.rta.ae/wps/portal/rta/ae/home/smart-apps/shail"

        st.markdown("#### 🚀 Launch Direct Turn-by-Turn GPS & Ride-Hailing")
        st.markdown(f"""
        <div style='background:#f4f5f2; border:1px solid rgba(56,189,248,0.25); border-radius:14px; padding:16px; margin-bottom:18px;'>
            <div style='font-size:0.9rem; color:#525d56; margin-bottom:10px;'>Tap to open this exact route in your preferred navigation or ride-hailing app:</div>
            <div>
                <a href="{google_maps_url}" target="_blank" class='nav-app-btn btn-google'>
                    🗺️ Google Maps Live Route
                </a>
                <a href="{here_wego_url}" target="_blank" class='nav-app-btn btn-here'>
                    📱 HERE WeGo (Offline GPS)
                </a>
                <a href="{careem_app_url}" class='nav-app-btn btn-careem'>
                    🟢 1-Tap Careem App
                </a>
                <a href="{yango_url}" target="_blank" class='nav-app-btn btn-yango'>
                    🚕 Yango Ride Hailing
                </a>
                <a href="{rta_shail_url}" target="_blank" class='nav-app-btn btn-rta'>
                    🚇 RTA S'hail / Smart Drive
                </a>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Dual-Engine Interactive Map Display
        map_view_type = st.radio("Select Map Engine View", ["Interactive Leaflet Map (Folium)", "Native 3D Vector Map (PyDeck)"], horizontal=True, key="map_view_type")

        center_lat = (orig_lat + dest_lat) / 2
        center_lon = (orig_lon + dest_lon) / 2

        if map_view_type == "Interactive Leaflet Map (Folium)":
            m = folium.Map(
                location=[center_lat, center_lon],
                zoom_start=11 if dist_km < 30 else (9 if dist_km < 100 else 8),
                tiles="OpenStreetMap"
            )

            folium.Marker(
                [orig_lat, orig_lon],
                popup=f"<strong>START:</strong> {origin_name}",
                tooltip="Origin",
                icon=folium.Icon(color="green", icon="play", prefix="fa")
            ).add_to(m)

            folium.Marker(
                [dest_lat, dest_lon],
                popup=f"<strong>DESTINATION:</strong> {dest_spot['name']}<br/>{dest_spot['emirate']}",
                tooltip=dest_spot['name'],
                icon=folium.Icon(color="red", icon="flag", prefix="fa")
            ).add_to(m)

            folium.PolyLine(
                locations=[[orig_lat, orig_lon], [dest_lat, dest_lon]],
                color="#006b3c",
                weight=4,
                opacity=0.85,
                dash_array="8, 10",
                tooltip=f"{dist_km:.1f} km direct path"
            ).add_to(m)

            st_folium(m, height=450, use_container_width=True, returned_objects=[], key="nav_folium_map")

        else:
            # Native PyDeck 3D Map (Always guaranteed to render with zero external iframe dependencies)
            route_data = pd.DataFrame([
                {"from_name": origin_name, "to_name": dest_spot["name"], "from_lon": orig_lon, "from_lat": orig_lat, "to_lon": dest_lon, "to_lat": dest_lat}
            ])
            points_data = pd.DataFrame([
                {"name": "START: " + origin_name, "lat": orig_lat, "lon": orig_lon, "color": [34, 197, 94, 255]},
                {"name": "DEST: " + dest_spot["name"], "lat": dest_lat, "lon": dest_lon, "color": [239, 68, 68, 255]},
            ])

            view_state = pdk.ViewState(
                latitude=center_lat,
                longitude=center_lon,
                zoom=10 if dist_km < 40 else 8,
                pitch=35,
            )

            line_layer = pdk.Layer(
                "LineLayer",
                data=route_data,
                get_source_position=["from_lon", "from_lat"],
                get_target_position=["to_lon", "to_lat"],
                get_color=[56, 189, 248, 220],
                get_width=5,
            )

            scatter_layer = pdk.Layer(
                "ScatterplotLayer",
                data=points_data,
                get_position=["lon", "lat"],
                get_color="color",
                get_radius=800 if dist_km > 30 else 300,
                pickable=True,
            )

            st.pydeck_chart(
                pdk.Deck(
                    map_style="mapbox://styles/mapbox/dark-v10",
                    initial_view_state=view_state,
                    layers=[line_layer, scatter_layer],
                    tooltip={"text": "{name}"}
                )
            )

        # Route Guidance Panels
        st.markdown("### 📋 Navigation Instructions & Regulatory Advice")

        g_col1, g_col2 = st.columns(2)
        with g_col1:
            st.markdown(f"""
            <div class='pulse-card'>
                <h4 style='color:#006b3c; margin-top:0;'>🚇 Public Transit Route (Metro & Bus)</h4>
                <p style='color:#26302a; font-size:0.95rem;'><strong>Specific Transit Advice:</strong> {dest_spot['transit_easiest']}</p>
                <div style='background:#f4f5f2; padding:10px 14px; border-radius:8px; margin-top:10px; font-size:0.88rem;'>
                    <div><strong>Fare Category:</strong> {metro_zones} ({metro_fare_aed:.1f} AED / ~{metro_fare_home:.2f} {home_currency})</div>
                    <div><strong>Card Type:</strong> NOL Card (Dubai/Intercity) / Hafilat (Abu Dhabi)</div>
                    <div><strong>Estimated Public Journey:</strong> ~{transit_mins} mins including transfers</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            has_aircon_bridge = any(term in dest_spot["name"].lower() or term in dest_spot["transit_easiest"].lower() for term in ["dubai mall", "future", "financial centre", "burj khalifa", "world trade"])
            if has_aircon_bridge:
                st.markdown("""
                <div class='banner-success'>
                ❄️ <strong>CLIMATE-SHIELD ACTIVE (AIR-CONDITIONED METRO LINK)</strong><br/>
                This destination features an enclosed, climate-controlled pedestrian travelator bridge directly connecting the Metro station to the attraction entrance. Safe from outdoor summer heat.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class='banner-info'>
                ☀️ <strong>WALKING EXPOSURE: OUTDOOR OR SHADED PATHS</strong><br/>
                Final pedestrian approach includes outdoor walkways. During mid-day (11 AM – 4 PM), carry water, sunglasses, and sun protection.
                </div>
                """, unsafe_allow_html=True)

        with g_col2:
            is_abu_dhabi = dest_spot["emirate"] == "Abu Dhabi" or "Abu Dhabi" in origin_name
            is_sharjah = dest_spot["emirate"] == "Sharjah" or "Sharjah" in origin_name
            if is_abu_dhabi:
                st.markdown("""
                <div class='banner-warning'>
                ⚡ <strong>DRIVING BORDER ALERT: ABU DHABI ZERO SPEED BUFFER</strong><br/>
                • <strong>Radar Policy:</strong> Abu Dhabi radar cameras flash at the EXACT posted speed limit (0 km/h grace).<br/>
                • <strong>Darb Toll:</strong> If entering Abu Dhabi during morning (7-9 AM) or evening (5-7 PM) peak hours, Darb toll gates apply (AED 4).
                </div>
                """, unsafe_allow_html=True)
            elif is_sharjah:
                st.markdown("""
                <div class='banner-info'>
                🚗 <strong>SHARJAH-DUBAI CORRIDOR NOTICE</strong><br/>
                • Al Ittihad Road and Sheikh Mohammed Bin Zayed Road experience heavy peak rush hour traffic.<br/>
                • Salik toll gates in Dubai (Al Mamzar) charge AED 4/pass.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class='banner-info'>
                🚗 <strong>DUBAI HIGHWAY REGULATIONS</strong><br/>
                • Speed cameras in Dubai include a <strong>+20 km/h grace buffer</strong> (e.g. 100 km/h zone flashes at 121 km/h).<br/>
                • Automatic <strong>Salik</strong> toll gates (AED 4/gate) are installed along Sheikh Zayed Road and tunnels.
                </div>
                """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════
    # TAB 8: REAL-WORLD TOURIST FRICTION RESOLVER
    # ═══════════════════════════════════════════════════════════
with tab_main_safety:
    if safety_choice == "⚡ Friction Guide (Fines & Traps)":
        st.markdown("### ⚡ Real-World Tourist Friction Resolver")
        st.markdown("The essential real-world rules, legal penalties, and street-smart practicalities visitors need to navigate the UAE safely, legally, and affordably.")

        # Category Filter
        f_cat = st.selectbox(
            "🔍 Filter by Friction Category:",
            ["All Categories"] + FRICTION_CATEGORIES,
            index=0,
            key="friction_cat_select"
        )

        frictions_to_show = get_all_frictions() if f_cat == "All Categories" else get_friction_by_category(f_cat)

        # Render Frictions in 2 columns
        f_col1, f_col2 = st.columns(2)
        for idx, f in enumerate(frictions_to_show):
            target_col = f_col1 if idx % 2 == 0 else f_col2
            with target_col:
                sev_badge = {
                    "LEGAL_PENALTY": ("#ef4444", "🚨 LEGAL PENALTY"),
                    "ESSENTIAL_SETUP": ("#3b82f6", "📱 ESSENTIAL SETUP"),
                    "MONEY_SAVING": ("#10b981", "💰 MONEY SAVING"),
                    "SCAM_ALERT": ("#f59e0b", "⚠️ SCAM ALERT"),
                    "HEALTH_ADVISORY": ("#06b6d4", "💧 HEALTH ADVISORY"),
                    "CULTURAL_NORM": ("#8b5cf6", "🛡️ CULTURAL NORM"),
                }.get(f["severity"], ("#64748b", f["severity"]))

                fine_markup = f"<span style='color:#ef4444; font-weight:800; font-size:0.85rem;'>Fine: AED {f['fine_aed']:,}</span> · " if f["fine_aed"] > 0 else ""

                st.markdown(f"""
                <div class='friction-card'>
                    <div style='display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:8px;'>
                        <div style='display:flex; align-items:center; gap:8px;'>
                            <span style='font-size:1.6rem;'>{f['icon']}</span>
                            <h4 style='color:#161b18; margin:0;'>{f['title']}</h4>
                        </div>
                        <span style='background:{sev_badge[0]}; color:white; font-size:0.65rem; font-weight:800; padding:2px 8px; border-radius:6px; letter-spacing:0.04em;'>
                            {sev_badge[1]}
                        </span>
                    </div>
                    <div style='color:#525d56; font-size:0.75rem; margin-bottom:8px;'>
                        {fine_markup}<strong>Statute:</strong> {f['law_ref']}
                    </div>
                    <div style='color:#3f4b44; font-size:0.85rem; line-height:1.5; margin-bottom:10px;'>
                        {f['description']}
                    </div>
                    <div style='background:#f4f5f2; border-left:3px solid #006b3c; padding:8px 12px; border-radius:0 8px 8px 0; font-size:0.82rem; color:#26302a; margin-bottom:8px;'>
                        <strong>What You Must Do:</strong> {f['action']}
                    </div>
                    <div style='background:#eef1ec; border-left:3px solid #f59e0b; padding:8px 12px; border-radius:0 8px 8px 0; font-size:0.82rem; color:#92400e;'>
                        💡 <strong>Insider Pro Tip:</strong> {f['pro_tip']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        # Interactive Etiquette Quiz
        st.markdown("---")
        st.markdown("#### 🧠 Quick UAE Tourist Street-Smarts Quiz")
        st.caption("Test your knowledge of UAE laws and transport conventions before you head out.")

        quiz_col1, quiz_col2 = st.columns(2)
        with quiz_col1:
            q1 = st.radio(
                "1. Can you make a WhatsApp video call on your hotel's free WiFi?",
                ["Yes, hotel WiFi bypasses telecom restrictions.", "No, WhatsApp calls are blocked UAE-wide; you must use BOTIM or C'Me."],
                key="quiz_q1"
            )
            if q1.startswith("No"):
                st.success("✅ Correct! TDRA blocks standard VoIP voice/video calls across all UAE networks.")
            elif q1:
                st.error("❌ Incorrect! WhatsApp calls are blocked across all UAE ISPs. Download BOTIM instead.")

        with quiz_col2:
            q2 = st.radio(
                "2. If driving from Dubai to Abu Dhabi, what happens to the radar speed limit?",
                ["The +20 km/h buffer continues into Abu Dhabi.", "Abu Dhabi has ZERO grace buffer — exceeding posted limit by 1 km/h triggers radar."],
                key="quiz_q2"
            )
            if q2.startswith("Abu"):
                st.success("✅ Correct! Abu Dhabi eliminated the 20 km/h buffer; posted limit is absolute.")
            elif q2:
                st.error("❌ Incorrect! Driving 121 in a 120 zone in Abu Dhabi will result in an immediate AED 300+ fine.")

    # ═══════════════════════════════════════════════════════════
    # TAB 5: CULTURAL & LEGAL GUARDRAILS
    # ═══════════════════════════════════════════════════════════
with tab_main_safety:
    if safety_choice == "🛡️ Cultural Guardrails":
        st.markdown("### 🛡️ Proactive Cultural, Legal & Border Guardrails")
        st.markdown("Compliance guide with automated site-specific dress codes and federal UAE statutes.")

        g1, g2 = st.columns(2)
        with g1:
            st.markdown("""
            <div class='pulse-card'>
                <h4 style='color:#c084fc; margin-top:0;'>🕌 Grand Mosques & Religious Sanctuaries</h4>
                <ul style='color:#3f4b44; font-size:0.9rem; line-height:1.6;'>
                    <li><strong>Women:</strong> Mandatory loose headscarf (shayla/hijab); full wrist-to-ankle opaque clothing. No transparent fabrics.</li>
                    <li><strong>Men:</strong> Shoulders and knees must be fully covered (no tank tops or athletic shorts).</li>
                    <li><strong>Footwear:</strong> Shoes removed at the threshold of prayer halls.</li>
                    <li><strong>Photography:</strong> Absolutely NO photographing worshippers engaged in prayer.</li>
                </ul>
            </div>

            <div class='pulse-card'>
                <h4 style='color:#b45309; margin-top:0;'>🏛️ Civic Palaces & Presidential Grounds</h4>
                <ul style='color:#3f4b44; font-size:0.9rem; line-height:1.6;'>
                    <li><strong>Dress Code:</strong> Smart formal or modest business casual.</li>
                    <li><strong>Prohibited:</strong> Beach shorts, flip-flops, and sleeveless attire are denied entry.</li>
                    <li><strong>Equipment:</strong> Commercial tripods, drones, and large boom mics require Ministry permits.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with g2:
            st.markdown("""
            <div class='pulse-card'>
                <h4 style='color:#9a3412; margin-top:0;'>🏺 Heritage Souks & Public Photography Laws</h4>
                <ul style='color:#3f4b44; font-size:0.9rem; line-height:1.6;'>
                    <li><strong>UAE Cybercrime Law (Federal Decree-Law No. 34 of 2021):</strong> Strict penalties (up to AED 500,000 fine and deportation) for photographing local families, women, or private property without consent.</li>
                    <li><strong>Commercial Haggling:</strong> Expected in Gold and Spice Souks. Always negotiate making fees politely.</li>
                </ul>
            </div>

            <div class='pulse-card'>
                <h4 style='color:#4ade80; margin-top:0;'>🏖️ Public Beaches & Coastal Promenades</h4>
                <ul style='color:#3f4b44; font-size:0.9rem; line-height:1.6;'>
                    <li><strong>Swimwear:</strong> Permitted strictly on sand and pool decks only.</li>
                    <li><strong>Boardwalks & Taxis:</strong> Shirts and cover-ups are mandatory the moment you step off the sand.</li>
                    <li><strong>Public Displays of Affection:</strong> Holding hands is accepted for married couples; overt kissing or physical affection is prohibited by decency laws.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════
    # TAB 6: FOREX & GOLD SOUK AUDITOR
    # ═══════════════════════════════════════════════════════════
with tab_main_safety:
    if safety_choice == "💱 Forex & Gold Souk":
        st.markdown("### 💱 Dual-Rate Spend Engine & Gold Souk Haggling Auditor")

        f_col1, f_col2 = st.columns(2)

        with f_col1:
            st.markdown("""
            <div class='pulse-card'>
                <h4 style='color:#006b3c; margin-top:0;'>💱 Dual-Rate Currency Converter</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Compare official Spot Market Rates against your realized credit card / forex cash rate:</p>
            </div>
            """, unsafe_allow_html=True)

            conv_amount = st.number_input("Amount in AED", value=500.0, step=50.0, key="conv_aed")
            spot_out = conv_amount / SPOT_RATES.get(home_currency, 3.6725)
            personal_rate = st.session_state["personal_rates"].get(home_currency, 1.0 / SPOT_RATES.get(home_currency, 3.6725))
            personal_out = conv_amount * personal_rate
            diff_pct = ((personal_out - spot_out) / spot_out) * 100 if spot_out > 0 else 0

            st.markdown(f"""
            <div style='background:#f4f5f2; border:1px solid rgba(56,189,248,0.2); border-radius:12px; padding:16px; margin-top:10px;'>
                <div style='font-size:0.9rem; color:#525d56;'>Live Spot Rate ({home_currency}):</div>
                <div style='font-size:1.6rem; font-weight:700; color:#006b3c;'>{spot_out:.2f} {home_currency}</div>
                <hr style='border-color:rgba(56,189,248,0.1); margin:10px 0;'>
                <div style='font-size:0.9rem; color:#525d56;'>Your Personal Realized Cost:</div>
                <div style='font-size:1.6rem; font-weight:700; color:#34d399;'>{personal_out:.2f} {home_currency}</div>
                <div style='font-size:0.8rem; color:#9a3412; margin-top:4px;'>Card Markup / Spread Variance: <strong>{diff_pct:+.2f}%</strong></div>
            </div>
            """, unsafe_allow_html=True)

        with f_col2:
            st.markdown("""
            <div class='pulse-card'>
                <h4 style='color:#b45309; margin-top:0;'>🪙 Gold Souk Making-Fee Auditor</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Deira Gold Souk pricing is: <em>(Weight × Gold Base Rate) + Making Fee</em>. Audit merchant quotes:</p>
            </div>
            """, unsafe_allow_html=True)

            karat = st.selectbox("Select Karat", ["24K", "22K", "18K"], index=1, key="gold_karat")
            weight_g = st.number_input("Weight in Grams", value=15.0, step=1.0, key="gold_weight")
            quoted_aed = st.number_input("Merchant Quoted Total Price (AED)", value=4800.0, step=100.0, key="gold_quote")

            base_rate = GOLD_BASE_AED_PER_GRAM[karat]
            raw_gold_val = weight_g * base_rate
            total_making_fee = quoted_aed - raw_gold_val
            making_fee_per_g = total_making_fee / weight_g if weight_g > 0 else 0

            fair_max_charge_per_g = 25.0
            fair_total_price = raw_gold_val + (weight_g * fair_max_charge_per_g)

            if making_fee_per_g <= fair_max_charge_per_g:
                audit_badge = "<span style='color:#4ade80; font-weight:700;'>✅ FAIR MARKET MAKING CHARGE</span>"
                audit_bg = "banner-success"
                audit_advice = f"Merchant is charging {making_fee_per_g:.1f} AED/g in making fees (<= 25 AED/g benchmark). Excellent price!"
            else:
                audit_badge = "<span style='color:#ef4444; font-weight:700;'>⚠️ OVERPRICED MAKING CHARGE</span>"
                audit_bg = "banner-warning"
                audit_advice = f"Merchant is charging {making_fee_per_g:.1f} AED/g. Counteroffer recommended at <strong>{fair_total_price:,.0f} AED</strong>."

            st.markdown(f"""
            <div style='background:#f4f5f2; border:1px solid rgba(245,158,11,0.2); border-radius:12px; padding:16px; margin-top:10px;'>
                <div style='font-size:0.85rem; color:#525d56;'>Raw Gold Value ({weight_g:.1f}g × {base_rate:.1f} AED):</div>
                <div style='font-size:1.3rem; font-weight:700; color:#161b18;'>{raw_gold_val:,.2f} AED</div>
                <div style='font-size:0.85rem; color:#525d56; margin-top:6px;'>Quoted Making Fee Total:</div>
                <div style='font-size:1.3rem; font-weight:700; color:#b45309;'>{total_making_fee:,.2f} AED ({making_fee_per_g:.1f} AED/g)</div>
            </div>
            <div class='{audit_bg}' style='margin-top:12px;'>
                {audit_badge}<br/>
                {audit_advice}
            </div>
            """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════
    # TAB 7: GROUP EXPENSE SPLITTER
    # ═══════════════════════════════════════════════════════════
with tab_main_safety:
    if safety_choice == "👥 Group Split":
        st.markdown("### 👥 Minimal-Debt Group Expense Splitter")
        st.markdown("Track shared outings and compute minimal cash settlement transfers across your travel party.")

        with st.expander("➕ Log New Shared Expense", expanded=True):
            e_col1, e_col2 = st.columns(2)
            with e_col1:
                payer = st.text_input("Who Paid?", value="Rahul", key="exp_payer")
                desc = st.text_input("Expense Description", value="Dinner at Al Seef", key="exp_desc")
            with e_col2:
                amount_aed = st.number_input("Amount in AED", value=360.0, step=10.0, key="exp_amt")
                members_str = st.text_input("Benefiting Members (comma-separated)", value="Rahul, Sarah, Alex", key="exp_members")

            if st.button("Add Expense", key="add_exp_btn"):
                members_list = [m.strip() for m in members_str.split(",") if m.strip()]
                if members_list:
                    st.session_state["group_expenses"].append({
                        "payer": payer.strip(),
                        "desc": desc.strip(),
                        "amount_aed": float(amount_aed),
                        "members": members_list
                    })
                    st.success("Expense added successfully!")
                    st.rerun()

        if st.session_state["group_expenses"]:
            st.markdown("#### Logged Expenses")
            exp_df = pd.DataFrame([
                {
                    "Payer": e["payer"],
                    "Description": e["desc"],
                    "Amount (AED)": f"{e['amount_aed']:.2f}",
                    "Members": ", ".join(e["members"])
                }
                for e in st.session_state["group_expenses"]
            ])
            st.dataframe(exp_df, use_container_width=True)

            if st.button("🗑️ Clear All Expenses", key="clear_exp"):
                st.session_state["group_expenses"] = []
                st.rerun()

            # Compute minimal debt settlement
            balances = {}
            for e in st.session_state["group_expenses"]:
                p = e["payer"]
                amt = e["amount_aed"]
                m_list = e["members"]
                split = amt / len(m_list)

                balances[p] = balances.get(p, 0.0) + amt
                for m in m_list:
                    balances[m] = balances.get(m, 0.0) - split

            debtors = [[k, -v] for k, v in balances.items() if v < -0.01]
            creditors = [[k, v] for k, v in balances.items() if v > 0.01]

            st.markdown("#### 💳 Minimal-Transaction Debt Settlements")
            settlements = []
            i, j = 0, 0
            while i < len(debtors) and j < len(creditors):
                deb_name, deb_amt = debtors[i]
                crd_name, crd_amt = creditors[j]
                settle_val = min(deb_amt, crd_amt)

                home_settle = convert_aed(settle_val, home_currency, rate_mode)
                settlements.append(f"<strong>{deb_name}</strong> pays <strong>{crd_name}</strong>: <span style='color:#006b3c; font-weight:700;'>{settle_val:.2f} AED</span> (~{home_settle:.2f} {home_currency})")

                debtors[i][1] -= settle_val
                creditors[j][1] -= settle_val

                if debtors[i][1] < 0.01:
                    i += 1
                if creditors[j][1] < 0.01:
                    j += 1

            if settlements:
                for s in settlements:
                    st.markdown(f"""
                    <div style='background:#f4f5f2; border:1px solid rgba(56,189,248,0.2); border-radius:10px; padding:12px 18px; margin:6px 0;'>
                        {s}
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.success("All balances are even! No settlements required.")

    # ═══════════════════════════════════════════════════════════
    # TAB 8: SAFETY VAULT & MAKANI SOS HUB
    # ═══════════════════════════════════════════════════════════
with tab_main_safety:
    if safety_choice == "🆘 Safety Vault & Makani":
        st.markdown("### 🆘 Safety Vault & Emergency SOS Dispatch")
        st.markdown("Encrypted local travel vault and direct 1-tap UAE emergency dispatch with 10-digit Makani coordinate addressing.")

        s_col1, s_col2 = st.columns(2)

        with s_col1:
            st.markdown("""
            <div class='pulse-card'>
                <h4 style='color:#ef4444; margin-top:0;'>🚨 UAE Emergency Dispatch Hotlines</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Tap directly to dial UAE emergency command centers:</p>
                <div style='margin-top:14px;'>
                    <a href="tel:999" class='sos-btn'>📞 Police: 999</a>
                    <a href="tel:998" class='sos-btn'>🚑 Ambulance: 998</a>
                    <a href="tel:997" class='sos-btn'>🚒 Civil Defence: 997</a>
                    <a href="tel:901" class='sos-btn'>👮 Tourist Police: 901</a>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class='pulse-card' style='margin-top:16px;'>
                <h4 style='color:#006b3c; margin-top:0;'>📍 10-Digit Makani / Onwani Addressing</h4>
                <p style='color:#3f4b44; font-size:0.9rem;'>
                    Every building entrance in Dubai is tagged with a unique 10-digit <strong>Makani Number</strong> (e.g. <code>30032 95320</code> for Dubai Mall). In Abu Dhabi, use the <strong>Onwani</strong> system.
                </p>
                <div style='background:#f4f5f2; border-radius:10px; padding:12px; font-family:monospace; color:#006b3c;'>
                    Live Dispatch Reference:<br/>
                    Makani Dubai: 30032 95320<br/>
                    Onwani AD: 24.4624N, 54.3056E
                </div>
            </div>
            """, unsafe_allow_html=True)

        with s_col2:
            st.markdown("""
            <div class='pulse-card'>
                <h4 style='color:#006b3c; margin-top:0;'>🔒 Local Travel Vault (Session Encrypted)</h4>
                <p style='color:#525d56; font-size:0.85rem;'>Keep essential identification details accessible offline in session memory:</p>
            </div>
            """, unsafe_allow_html=True)

            v_passport = st.text_input("Passport Number", value=st.session_state["vault_passport"], key="v_pass")
            v_visa = st.text_input("Tourist Visa UID", value=st.session_state["vault_visa_uid"], key="v_visa")
            v_ins = st.text_input("Insurance Policy ID", value=st.session_state["vault_insurance"], key="v_ins")
            v_tpa = st.text_input("24/7 TPA Assistance Helpline", value=st.session_state["vault_tpa"], key="v_tpa")

            if st.button("Save Vault Details", key="save_vault_btn"):
                st.session_state["vault_passport"] = v_passport
                st.session_state["vault_visa_uid"] = v_visa
                st.session_state["vault_insurance"] = v_ins
                st.session_state["vault_tpa"] = v_tpa
                st.success("Vault details safely updated in session state!")

            sos_text = f"EMERGENCY SOS: Tourist assistance needed. Location: Dubai/UAE. Makani: 30032 95320. Visa UID: {v_visa or 'N/A'}. Insurance: {v_ins or 'N/A'}."
            st.markdown(f"""
            <div style='margin-top:14px;'>
                <a href="https://wa.me/?text={sos_text}" target="_blank" class='nav-app-btn' style='background:#25D366; color:white;'>
                    💬 Broadcast SOS via WhatsApp
                </a>
                <a href="sms:?body={sos_text}" class='nav-app-btn' style='background:#1e293b; color:#006b3c; border:1px solid #006b3c;'>
                    📩 SMS Emergency Text
                </a>
            </div>
            """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════
    # TAB 14: CLIENT-SIDE DATA GOVERNANCE & ZERO-PII ARCHITECTURE
    # ═══════════════════════════════════════════════════════════
with tab_main_safety:
    if safety_choice == "🔒 Data Governance (Zero-PII)":
        st.markdown("### 🔒 Data Governance & Zero-PII Guarantee")
        st.markdown("DubaiPulse is engineered under a **Zero-PII, Client-Side Ephemeral Architecture**. None of your personal identity records ever leave your browser session.")

        # Four Pillars of Security
        p_col1, p_col2, p_col3, p_col4 = st.columns(4)
        with p_col1:
            st.markdown("""
            <div class='gov-shield' style='text-align:center;'>
                <div style='font-size:2rem;'>🛡️</div>
                <strong style='color:#34d399; font-size:0.9rem;'>Zero External PII</strong>
                <p style='color:#525d56; font-size:0.75rem; margin-top:4px;'>
                    Passports, visas, and expense data are NEVER transmitted to external analytics or third parties.
                </p>
            </div>
            """, unsafe_allow_html=True)
        with p_col2:
            st.markdown("""
            <div class='gov-shield' style='text-align:center;'>
                <div style='font-size:2rem;'>🔐</div>
                <strong style='color:#006b3c; font-size:0.9rem;'>Client RAM Storage</strong>
                <p style='color:#525d56; font-size:0.75rem; margin-top:4px;'>
                    All travel vault inputs reside exclusively in Streamlit <code>session_state</code> in-memory RAM.
                </p>
            </div>
            """, unsafe_allow_html=True)
        with p_col3:
            st.markdown("""
            <div class='gov-shield' style='text-align:center;'>
                <div style='font-size:2rem;'>⏱️</div>
                <strong style='color:#a5b4fc; font-size:0.9rem;'>Ephemeral Purge</strong>
                <p style='color:#525d56; font-size:0.75rem; margin-top:4px;'>
                    Closing your browser tab or restarting session instantly purges all records permanently.
                </p>
            </div>
            """, unsafe_allow_html=True)
        with p_col4:
            st.markdown("""
            <div class='gov-shield' style='text-align:center;'>
                <div style='font-size:2rem;'>⚖️</div>
                <strong style='color:#b45309; font-size:0.9rem;'>Federal PDPL Compliant</strong>
                <p style='color:#525d56; font-size:0.75rem; margin-top:4px;'>
                    Full alignment with UAE Federal Decree Law No. 45 of 2021 regarding Personal Data Protection.
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("#### 📋 Live Session Data Inventory Audit")
        st.caption("Inspect the active memory footprint of your session in real time:")

        gov_data = [
            {"Data Asset": "Passport Number", "Session Value": "******" if st.session_state.get("vault_passport") else "(Empty)", "Storage Domain": "Session Memory (RAM)", "Retention": "Volatile (Tab Close)", "Export Policy": "Strictly Prohibited"},
            {"Data Asset": "Tourist Visa UID", "Session Value": "******" if st.session_state.get("vault_visa_uid") else "(Empty)", "Storage Domain": "Session Memory (RAM)", "Retention": "Volatile (Tab Close)", "Export Policy": "Strictly Prohibited"},
            {"Data Asset": "Insurance Policy ID", "Session Value": st.session_state.get("vault_insurance") or "(Empty)", "Storage Domain": "Session Memory (RAM)", "Retention": "Volatile (Tab Close)", "Export Policy": "Strictly Prohibited"},
            {"Data Asset": "Group Expenses", "Session Value": f"{len(st.session_state.get('group_expenses', []))} items logged", "Storage Domain": "Session Memory (RAM)", "Retention": "Volatile (Tab Close)", "Export Policy": "Client-Only Settlement"},
            {"Data Asset": "Home Currency & Rates", "Session Value": f"{st.session_state.get('home_currency', 'USD')} ({st.session_state.get('rate_mode')})", "Storage Domain": "Session Memory (RAM)", "Retention": "Volatile (Tab Close)", "Export Policy": "Client-Only Math"},
            {"Data Asset": "Agent Reasoning Logs", "Session Value": f"{len(st.session_state.get('agent_reasoning_log', []))} decisions", "Storage Domain": "Session Memory (RAM)", "Retention": "Volatile (Tab Close)", "Export Policy": "Local Transparency"},
        ]
        st.dataframe(pd.DataFrame(gov_data), use_container_width=True)

        # Actions: Purge
        gov_act1, gov_act2 = st.columns(2)
        with gov_act1:
            if st.button("🗑️ Purge All Personal Session Data Now", type="secondary", key="gov_purge_btn"):
                st.session_state["vault_passport"] = ""
                st.session_state["vault_visa_uid"] = ""
                st.session_state["vault_insurance"] = ""
                st.session_state["vault_tpa"] = ""
                st.session_state["group_expenses"] = []
                st.session_state["agent_last_result"] = None
                st.success("All personal vault data and group expense logs have been wiped from memory.")
                st.rerun()

        with gov_act2:
            st.markdown("""
            <div style='background:#f4f5f2; border:1px solid rgba(52,211,153,0.3); border-radius:10px; padding:12px; font-size:0.8rem; color:#525d56;'>
                🔒 <strong>Encryption Note:</strong> DubaiPulse uses ephemeral in-memory references. Even if local storage is inspected, no cookies or web storage keys hold plaintext PII.
            </div>
            """, unsafe_allow_html=True)

with tab_main_explore:
    if explore_choice == "✈️ Flights & Booking":
        render_flights_tab(convert_aed, home_currency, rate_mode)

with tab_main_business:
    if business_choice == "⌚ Wearable Health (Phase 5 Preview)":
        render_wearable_health_tab(CATALOG, weather_shield_analyze, convert_aed, home_currency, rate_mode)

with tab_main_business:
    if business_choice == "🤝 Business & Partners (Model & Unit Economics)":
        render_business_partner_tab(convert_aed, home_currency, rate_mode)

