"""
DubaiPulse — Flights & Booking + Wearable Health Activity Recommender
=====================================================================
Provides:
1. Destination-to-destination flight finder, 1-tap booking links, and
   in-session (zero-PII) Saved Flight Bookings tracker.
2. Wearable health connector (Apple Watch, Garmin, Fitbit, Samsung, Oura/Whoop,
   or local JSON/CSV upload) that cross-checks biometrics with UAE climate
   and recommends chill vs. active UAE activities from the 320-spot catalog.
"""

import json
import urllib.parse
from datetime import date, timedelta
import streamlit as st


AIRPORT_HUBS = {
    "Dubai International (DXB)": {"code": "DXB", "emirate": "Dubai", "region": "UAE"},
    "Abu Dhabi Zayed Intl (AUH)": {"code": "AUH", "emirate": "Abu Dhabi", "region": "UAE"},
    "Sharjah International (SHJ)": {"code": "SHJ", "emirate": "Sharjah", "region": "UAE"},
    "Ras Al Khaimah (RKT)": {"code": "RKT", "emirate": "Ras Al Khaimah", "region": "UAE"},
    "Dubai World Central (DWC)": {"code": "DWC", "emirate": "Dubai", "region": "UAE"},
    "Mumbai (BOM)": {"code": "BOM", "emirate": "India", "region": "INTL"},
    "Delhi (DEL)": {"code": "DEL", "emirate": "India", "region": "INTL"},
    "Kochi (COK)": {"code": "COK", "emirate": "India", "region": "INTL"},
    "London Heathrow (LHR)": {"code": "LHR", "emirate": "UK", "region": "INTL"},
    "New York (JFK)": {"code": "JFK", "emirate": "USA", "region": "INTL"},
    "Singapore (SIN)": {"code": "SIN", "emirate": "Singapore", "region": "INTL"},
    "Riyadh (RUH)": {"code": "RUH", "emirate": "Saudi Arabia", "region": "GCC"},
    "Doha (DOH)": {"code": "DOH", "emirate": "Qatar", "region": "GCC"},
    "Cairo (CAI)": {"code": "CAI", "emirate": "Egypt", "region": "MENA"},
}

ROUTE_PROFILES = {
    ("BOM", "DXB"): [
        {"airline": "Emirates", "flight": "EK 501", "duration": "3h 15m", "stops": "Direct", "terminal": "DXB Terminal 3", "base_aed": 920, "url": "https://www.emirates.com"},
        {"airline": "IndiGo", "flight": "6E 1451", "duration": "3h 20m", "stops": "Direct", "terminal": "DXB Terminal 1", "base_aed": 590, "url": "https://www.goindigo.in"},
        {"airline": "flydubai", "flight": "FZ 446", "duration": "3h 25m", "stops": "Direct", "terminal": "DXB Terminal 2", "base_aed": 640, "url": "https://www.flydubai.com"},
    ],
    ("DEL", "DXB"): [
        {"airline": "Emirates", "flight": "EK 511", "duration": "3h 45m", "stops": "Direct", "terminal": "DXB Terminal 3", "base_aed": 1050, "url": "https://www.emirates.com"},
        {"airline": "Air India", "flight": "AI 995", "duration": "3h 50m", "stops": "Direct", "terminal": "DXB Terminal 1", "base_aed": 720, "url": "https://www.airindia.com"},
    ],
    ("COK", "DXB"): [
        {"airline": "Emirates", "flight": "EK 531", "duration": "4h 05m", "stops": "Direct", "terminal": "DXB Terminal 3", "base_aed": 980, "url": "https://www.emirates.com"},
        {"airline": "Air India Express", "flight": "IX 433", "duration": "4h 10m", "stops": "Direct", "terminal": "DXB Terminal 2", "base_aed": 610, "url": "https://www.airindiaexpress.com"},
    ],
    ("LHR", "DXB"): [
        {"airline": "Emirates", "flight": "EK 002", "duration": "6h 55m", "stops": "Direct", "terminal": "DXB Terminal 3", "base_aed": 2650, "url": "https://www.emirates.com"},
        {"airline": "British Airways", "flight": "BA 107", "duration": "7h 05m", "stops": "Direct", "terminal": "DXB Terminal 1", "base_aed": 2480, "url": "https://www.britishairways.com"},
    ],
    ("JFK", "DXB"): [
        {"airline": "Emirates", "flight": "EK 202", "duration": "12h 40m", "stops": "Direct", "terminal": "DXB Terminal 3", "base_aed": 4200, "url": "https://www.emirates.com"},
    ],
    ("BOM", "AUH"): [
        {"airline": "Etihad Airways", "flight": "EY 205", "duration": "3h 20m", "stops": "Direct", "terminal": "AUH Terminal A", "base_aed": 890, "url": "https://www.etihad.com"},
        {"airline": "IndiGo", "flight": "6E 1403", "duration": "3h 25m", "stops": "Direct", "terminal": "AUH Terminal A", "base_aed": 580, "url": "https://www.goindigo.in"},
    ],
    ("LHR", "AUH"): [
        {"airline": "Etihad Airways", "flight": "EY 012", "duration": "7h 00m", "stops": "Direct", "terminal": "AUH Terminal A", "base_aed": 2590, "url": "https://www.etihad.com"},
    ],
    ("BOM", "SHJ"): [
        {"airline": "Air Arabia", "flight": "G9 402", "duration": "3h 15m", "stops": "Direct", "terminal": "SHJ Main Terminal", "base_aed": 540, "url": "https://www.airarabia.com"},
    ],
}


def _build_flight_options(orig_code: str, dest_code: str, cabin: str) -> list:
    """Returns curated flight options for any origin-destination pair."""
    mult = {"Economy": 1.0, "Premium Economy": 1.65, "Business": 3.4}.get(cabin, 1.0)
    direct = ROUTE_PROFILES.get((orig_code, dest_code)) or ROUTE_PROFILES.get((dest_code, orig_code))
    if direct:
        return [{**f, "est_aed": round(f["base_aed"] * mult)} for f in direct]

    # Inter-UAE / regional smart fallback
    if orig_code in {"DXB", "AUH", "SHJ", "RKT", "DWC"} and dest_code in {"DXB", "AUH", "SHJ", "RKT", "DWC"}:
        return [
            {
                "airline": "Note: UAE Inter-Emirate Travel",
                "flight": "E101 / Car / Helicopter",
                "duration": "45m – 90m by road",
                "stops": "Ground / Helipad",
                "terminal": f"{orig_code} ➔ {dest_code}",
                "est_aed": 25,
                "url": "https://www.rta.ae",
            }
        ]

    # Generic international carrier options
    if dest_code == "AUH" or orig_code == "AUH":
        return [
            {"airline": "Etihad Airways", "flight": "EY Scheduled", "duration": "Varies by origin", "stops": "Direct / 1-Stop", "terminal": "AUH Terminal A", "est_aed": round(1650 * mult), "url": "https://www.etihad.com"},
            {"airline": "Wizz Air Abu Dhabi", "flight": "5W Low-Cost", "duration": "Varies by origin", "stops": "Direct", "terminal": "AUH Terminal A", "est_aed": round(790 * mult), "url": "https://wizzair.com"},
        ]
    if dest_code == "SHJ" or orig_code == "SHJ":
        return [
            {"airline": "Air Arabia", "flight": "G9 Scheduled", "duration": "Varies by origin", "stops": "Direct", "terminal": "SHJ Main Terminal", "est_aed": round(760 * mult), "url": "https://www.airarabia.com"},
        ]
    return [
        {"airline": "Emirates", "flight": "EK Scheduled", "duration": "Varies by origin", "stops": "Direct", "terminal": "DXB Terminal 3", "est_aed": round(1750 * mult), "url": "https://www.emirates.com"},
        {"airline": "flydubai", "flight": "FZ Scheduled", "duration": "Varies by origin", "stops": "Direct", "terminal": "DXB Terminal 2", "est_aed": round(980 * mult), "url": "https://www.flydubai.com"},
    ]


def render_flights_tab(convert_aed, home_currency: str, rate_mode: str):
    """Renders the Flights & Booking tab."""
    if "saved_flights" not in st.session_state:
        st.session_state["saved_flights"] = []

    st.markdown("### ✈️ Flights & Booking — Destination to Destination")
    st.markdown(
        "<span style='color:#cbd5e1; font-size:0.9rem;'>Find flights into or out of the UAE, compare estimated fares in AED & your home currency, jump straight to official airline booking pages, and save your flight itinerary in-session.</span>",
        unsafe_allow_html=True,
    )

    hub_names = list(AIRPORT_HUBS.keys())
    c1, c2, c3, c4 = st.columns([2.2, 2.2, 1.3, 1.1])
    with c1:
        orig_hub = st.selectbox("🛫 Flying From", hub_names, index=hub_names.index("Mumbai (BOM)"), key="flt_orig_hub")
    with c2:
        dest_hub = st.selectbox("🛬 Flying To", hub_names, index=0, key="flt_dest_hub")
    with c3:
        flt_date = st.date_input("📅 Travel Date", value=date.today() + timedelta(days=7), key="flt_date")
    with c4:
        flt_cabin = st.selectbox("💺 Cabin", ["Economy", "Premium Economy", "Business"], index=0, key="flt_cabin")

    pax = st.slider("👥 Travelers", min_value=1, max_value=6, value=1, key="flt_pax")

    orig_code = AIRPORT_HUBS[orig_hub]["code"]
    dest_code = AIRPORT_HUBS[dest_hub]["code"]

    if orig_code == dest_code:
        st.info("Pick two different airports above to view flight options and booking links.")
    else:
        options = _build_flight_options(orig_code, dest_code, flt_cabin)
        gflights_q = urllib.parse.quote_plus(f"Flights from {orig_code} to {dest_code} on {flt_date.isoformat()}")
        gflights_url = f"https://www.google.com/travel/flights?q={gflights_q}"
        skyscanner_url = f"https://www.skyscanner.net/transport/flights/{orig_code.lower()}/{dest_code.lower()}/{flt_date.strftime('%y%m%d')}/"

        st.markdown(f"""
        <div style='background:rgba(15,23,42,0.85); border:1px solid rgba(56,189,248,0.3); border-radius:12px; padding:12px 16px; margin:10px 0; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;'>
            <div>
                <strong style='color:#38bdf8; font-size:1rem;'>{orig_hub} ➔ {dest_hub}</strong>
                <div style='color:#94a3b8; font-size:0.82rem;'>{flt_date.strftime('%d %b %Y')} · {flt_cabin} · {pax} traveler(s)</div>
            </div>
            <div style='display:flex; gap:10px; flex-wrap:wrap;'>
                <a href='{gflights_url}' target='_blank' style='background:#38bdf8; color:#0f172a; padding:7px 14px; border-radius:8px; font-weight:700; font-size:0.82rem; text-decoration:none;'>🔍 Live Prices on Google Flights</a>
                <a href='{skyscanner_url}' target='_blank' style='background:#00a698; color:#fff; padding:7px 14px; border-radius:8px; font-weight:700; font-size:0.82rem; text-decoration:none;'>🌐 Compare on Skyscanner</a>
            </div>
        </div>
        """, unsafe_allow_html=True)

        for idx, opt in enumerate(options):
            total_aed = opt["est_aed"] * pax
            total_home = convert_aed(total_aed, home_currency, rate_mode)
            per_home = convert_aed(opt["est_aed"], home_currency, rate_mode)

            col_info, col_act = st.columns([3.8, 1.4])
            with col_info:
                st.markdown(f"""
                <div style='background:rgba(15,23,42,0.9); border:1px solid rgba(56,189,248,0.22); border-radius:12px; padding:14px 16px; margin-bottom:8px;'>
                    <div style='display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;'>
                        <div>
                            <strong style='color:#f8fafc; font-size:1rem;'>✈️ {opt['airline']}</strong>
                            <span style='background:rgba(56,189,248,0.18); color:#38bdf8; font-size:0.74rem; font-weight:700; padding:2px 8px; border-radius:6px; margin-left:6px;'>{opt['flight']}</span>
                            <span style='background:rgba(52,211,153,0.18); color:#34d399; font-size:0.74rem; font-weight:700; padding:2px 8px; border-radius:6px; margin-left:4px;'>{opt['stops']}</span>
                        </div>
                        <div style='text-align:right;'>
                            <strong style='color:#34d399; font-size:1.05rem;'>AED {total_aed:,.0f}</strong>
                            <div style='color:#cbd5e1; font-size:0.78rem;'>~{total_home:,.2f} {home_currency} total (~{per_home:,.2f} {home_currency}/person)</div>
                        </div>
                    </div>
                    <div style='color:#94a3b8; font-size:0.82rem; margin-top:6px;'>
                        ⏱️ {opt['duration']} · 🏢 {opt['terminal']} · <a href='{opt['url']}' target='_blank' style='color:#38bdf8; font-weight:600;'>Book Direct on {opt['airline']} ↗</a>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            with col_act:
                st.write("")
                if st.button("📌 Save to My Trip", key=f"save_flt_{idx}_{orig_code}_{dest_code}", use_container_width=True):
                    st.session_state["saved_flights"].append({
                        "route": f"{orig_code} ➔ {dest_code}",
                        "airline": opt["airline"],
                        "flight": opt["flight"],
                        "date": flt_date.strftime("%d %b %Y"),
                        "terminal": opt["terminal"],
                        "est_aed": total_aed,
                        "cabin": flt_cabin,
                        "ref": "Pending Airline Booking",
                    })
                    st.success(f"Saved {opt['flight']} to your trip!")

    # Custom / Already-Booked Flight Saver
    with st.expander("➕ Already Have a Ticket? Add Your Booking Details (Stored in Browser RAM Only)", expanded=False):
        with st.form("custom_flight_form", clear_on_submit=True):
            cf1, cf2, cf3 = st.columns(3)
            with cf1:
                c_airline = st.text_input("Airline", placeholder="e.g. Emirates")
                c_flight = st.text_input("Flight Number", placeholder="e.g. EK 501")
            with cf2:
                c_route = st.text_input("Route", placeholder="e.g. BOM ➔ DXB")
                c_terminal = st.text_input("Arrival Terminal", placeholder="e.g. DXB Terminal 3")
            with cf3:
                c_date = st.date_input("Flight Date", value=date.today() + timedelta(days=3))
                c_ref = st.text_input("Booking Ref / Note (Optional)", placeholder="e.g. Seat 24A")
            if st.form_submit_button("💾 Save My Flight Booking"):
                if c_airline.strip() and c_flight.strip():
                    st.session_state["saved_flights"].append({
                        "route": c_route.strip() or f"{orig_code} ➔ {dest_code}",
                        "airline": c_airline.strip(),
                        "flight": c_flight.strip(),
                        "date": c_date.strftime("%d %b %Y"),
                        "terminal": c_terminal.strip() or "Check Airline App",
                        "est_aed": 0,
                        "cabin": flt_cabin,
                        "ref": c_ref.strip() or "Confirmed",
                    })
                    st.success("Flight booking saved to your session!")

    # Display Saved Flights
    st.markdown("#### 🎫 My Saved Flight Bookings")
    if not st.session_state["saved_flights"]:
        st.info("No flights saved yet. Click **📌 Save to My Trip** on any option above or add your existing ticket.")
    else:
        for i, sf in enumerate(st.session_state["saved_flights"]):
            col_sf, col_del = st.columns([5, 1])
            with col_sf:
                price_note = f" · Est. AED {sf['est_aed']:,.0f} (~{convert_aed(sf['est_aed'], home_currency, rate_mode):,.2f} {home_currency})" if sf["est_aed"] > 0 else ""
                st.markdown(f"""
                <div style='background:rgba(16,185,129,0.1); border:1px solid rgba(52,211,153,0.35); border-radius:10px; padding:10px 14px; margin-bottom:6px;'>
                    <strong style='color:#34d399;'>✈️ {sf['route']}</strong> · <strong style='color:#f8fafc;'>{sf['airline']} ({sf['flight']})</strong>
                    <div style='color:#cbd5e1; font-size:0.82rem; margin-top:2px;'>📅 {sf['date']} · 🏢 {sf['terminal']} · 💺 {sf['cabin']} · 🔖 {sf['ref']}{price_note}</div>
                </div>
                """, unsafe_allow_html=True)
            with col_del:
                if st.button("🗑️ Remove", key=f"del_flt_{i}"):
                    st.session_state["saved_flights"].pop(i)
                    st.rerun()


def render_wearable_health_tab(catalog: list, weather_shield_fn, convert_aed, home_currency: str, rate_mode: str):
    """Renders the Wearable Health & Activity Recommender tab."""
    st.markdown("### ⌚ Wearable Health Sync & Chill Activity Advisor")
    st.markdown(
        "<span style='color:#cbd5e1; font-size:0.9rem;'>Connect your smartwatch/fitness band metrics (or pick a quick mood preset) so DubaiPulse checks your body readiness + UAE heat and suggests the most comfortable activities for you today.</span>",
        unsafe_allow_html=True,
    )

    # Device & Preset Selector
    w_col1, w_col2 = st.columns([1.8, 2.2])
    with w_col1:
        device_brand = st.selectbox(
            "⌚ Wearable Device",
            ["Apple Watch (Apple Health)", "Garmin Connect", "Fitbit", "Samsung Galaxy Watch", "Whoop / Oura Ring", "Manual / No Wearable"],
            key="wearable_brand",
        )
    with w_col2:
        preset = st.selectbox(
            "🎭 Quick Health State Preset (or adjust sliders below)",
            [
                "Custom / Live Sync",
                "😌 Just Landed (Jet-Lagged & Tired)",
                "💚 Fresh & Energized (Ready to Explore)",
                "💓 High Heart Rate / Need Easy Day",
                "👨‍👩‍👧 Family / Seniors (Low-Walking Comfort)",
            ],
            key="wearable_preset",
        )

    # Default values by preset
    preset_defaults = {
        "😌 Just Landed (Jet-Lagged & Tired)": (88, 42, 2400, 97),
        "💚 Fresh & Energized (Ready to Explore)": (66, 86, 4500, 99),
        "💓 High Heart Rate / Need Easy Day": (104, 38, 9200, 96),
        "👨‍👩‍👧 Family / Seniors (Low-Walking Comfort)": (76, 62, 1800, 98),
    }
    def_hr, def_rec, def_steps, def_spo2 = preset_defaults.get(preset, (74, 72, 4200, 98))

    # Optional local JSON/CSV health export upload
    with st.expander("📤 Optional: Import Apple Health / Garmin / Fitbit JSON or CSV Snapshot (Stays in Browser RAM)", expanded=False):
        uploaded_health = st.file_uploader("Upload a small health export (.json or .csv)", type=["json", "csv"], key="wearable_upload")
        if uploaded_health is not None:
            try:
                raw_txt = uploaded_health.getvalue().decode("utf-8", errors="ignore")
                if uploaded_health.name.endswith(".json"):
                    parsed = json.loads(raw_txt)
                    if isinstance(parsed, dict):
                        def_hr = int(parsed.get("heart_rate", parsed.get("hr", def_hr)))
                        def_rec = int(parsed.get("recovery", parsed.get("sleep_score", def_rec)))
                        def_steps = int(parsed.get("steps", def_steps))
                        def_spo2 = int(parsed.get("spo2", def_spo2))
                        st.success(f"Synced from {uploaded_health.name}: HR {def_hr} bpm, Recovery {def_rec}%, Steps {def_steps:,}")
                else:
                    st.info(f"Loaded {uploaded_health.name}. Adjust sliders below if needed.")
            except Exception:
                st.warning("Could not auto-parse that file — use the sliders below instead.")

    # Interactive Biometric Controls
    s1, s2, s3, s4 = st.columns(4)
    with s1:
        hr_bpm = st.slider("❤️ Heart Rate (bpm)", 45, 140, def_hr, key="wh_hr")
    with s2:
        recovery_pct = st.slider("🔋 Sleep / Recovery (%)", 10, 100, def_rec, key="wh_rec")
    with s3:
        steps_today = st.slider("👟 Steps Today", 0, 20000, def_steps, step=250, key="wh_steps")
    with s4:
        spo2_pct = st.slider("🫁 Blood Oxygen SpO2 (%)", 90, 100, def_spo2, key="wh_spo2")

    # Cross-check with live UAE weather
    wx = weather_shield_fn()
    temp_c = wx["temp_c"]

    # Compute Readiness & Comfort Mode
    readiness = recovery_pct
    if hr_bpm > 98:
        readiness -= 22
    elif hr_bpm > 85:
        readiness -= 10
    if steps_today > 11000:
        readiness -= 15
    if spo2_pct < 95:
        readiness -= 20
    if temp_c >= 36:
        readiness -= 12
    readiness = max(5, min(100, readiness))

    if readiness < 52 or preset in ("😌 Just Landed (Jet-Lagged & Tired)", "💓 High Heart Rate / Need Easy Day", "👨‍👩‍👧 Family / Seniors (Low-Walking Comfort)"):
        mode_title = "🌿 Chill & Air-Conditioned Comfort Mode"
        mode_color = "#38bdf8"
        advice = (
            f"Take it super easy today! With **{device_brand}** showing **{hr_bpm} bpm**, **{recovery_pct}% recovery**, "
            f"and **{temp_c}°C** outside, we recommend **indoor, shaded, low-walking UAE experiences** (museums, aquariums, waterfront lounges, or scenic drives) + ~2.5L water."
        )
        prefer_indoor = True
    elif readiness < 76:
        mode_title = "⚖️ Relaxed & Balanced Mode"
        mode_color = "#34d399"
        advice = (
            f"You're feeling good (**Readiness {readiness}/100**)! Mix cool indoor landmarks with gentle sunset walks along beaches or waterfronts."
        )
        prefer_indoor = False
    else:
        mode_title = "⚡ Active & Outdoor Explorer Mode"
        mode_color = "#fbbf24"
        advice = (
            f"Peak energy (**Readiness {readiness}/100**) and **{wx['best_outdoor_window']}**! You're ready for outdoor adventures like mountain hikes, kayaking, desert safaris, or cycling."
        )
        prefer_indoor = False

    st.markdown(f"""
    <div style='background:linear-gradient(135deg, rgba(15,23,42,0.95) 0%, rgba(30,41,59,0.95) 100%); border:2px solid {mode_color}; border-radius:16px; padding:18px 22px; margin:14px 0;'>
        <div style='display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;'>
            <div>
                <span style='background:{mode_color}; color:#0f172a; font-size:0.75rem; font-weight:800; padding:3px 10px; border-radius:6px;'>READINESS SCORE: {readiness} / 100</span>
                <h3 style='color:#f8fafc; margin:6px 0 4px 0;'>{mode_title}</h3>
            </div>
            <div style='color:#94a3b8; font-size:0.82rem;'>Synced: {device_brand} · UAE Temp: {temp_c}°C</div>
        </div>
        <p style='color:#e2e8f0; font-size:0.95rem; margin:6px 0 0 0; line-height:1.5;'>{advice}</p>
    </div>
    """, unsafe_allow_html=True)

    # Filter catalog for personalized activity picks
    indoor_keywords = ("museum", "mall", "aquarium", "mosque", "palace", "indoor", "spa", "observatory", "frame", "cultural", "souk", "cafe", "dining")
    active_keywords = ("kayak", "zipline", "hike", "mountain", "safari", "beach", "cycling", "waterpark", "adventure", "desert", "park", "island")

    em_list = ["All Emirates"] + sorted(list({s["emirate"] for s in catalog}))
    picked_em = st.selectbox("Filter Activity Suggestions by Emirate", em_list, index=0, key="wh_emirate_filter")

    candidates = [s for s in catalog if picked_em == "All Emirates" or s["emirate"] == picked_em]
    if prefer_indoor:
        scored = [s for s in candidates if any(k in (s["name"] + " " + s.get("category", "")).lower() for k in indoor_keywords)]
    elif readiness >= 76:
        scored = [s for s in candidates if any(k in (s["name"] + " " + s.get("category", "")).lower() for k in active_keywords)]
    else:
        scored = candidates

    if len(scored) < 6:
        scored = candidates
    top_picks = sorted(scored, key=lambda x: x.get("rating", 4.5), reverse=True)[:6]

    st.markdown("#### 🎯 Best UAE Activities for Your Health Right Now")
    grid_cols = st.columns(2)
    for idx, spot in enumerate(top_picks):
        price_aed = float(spot.get("price_aed", 0))
        price_str = "FREE" if price_aed == 0 else f"AED {price_aed:,.0f} (~{convert_aed(price_aed, home_currency, rate_mode):,.2f} {home_currency})"
        vibe_tag = "❄️ Cool & Easy" if prefer_indoor else ("⚡ Active Pick" if readiness >= 76 else "🌴 Chill & Scenic")
        with grid_cols[idx % 2]:
            st.markdown(f"""
            <div style='background:rgba(15,23,42,0.88); border:1px solid rgba(56,189,248,0.25); border-radius:12px; padding:14px; margin-bottom:10px;'>
                <div style='display:flex; justify-content:space-between; align-items:center;'>
                    <strong style='color:#f8fafc; font-size:0.96rem;'>{spot['name']}</strong>
                    <span style='color:#fbbf24; font-size:0.8rem; font-weight:700;'>⭐ {spot.get('rating', 4.7)}</span>
                </div>
                <div style='color:#94a3b8; font-size:0.8rem; margin:4px 0;'>📍 {spot['emirate']} · {spot.get('category', 'Attraction')} · {vibe_tag}</div>
                <div style='color:#34d399; font-size:0.84rem; font-weight:700;'>🎟️ {price_str}</div>
                <div style='color:#cbd5e1; font-size:0.78rem; margin-top:4px;'>🚇 {spot.get('transit_easiest', 'Taxi / Metro accessible')}</div>
            </div>
            """, unsafe_allow_html=True)


BUSINESS_VERTICALS = [
    {
        "icon": "🏨",
        "title": "Hotels, Resorts & Holiday Homes",
        "benefit": "Embed DubaiPulse as a 24/7 digital concierge for guests — boosting local experience bookings, airport transfers, and wearable-matched spa/wellness upsells.",
        "avg_ticket": 450,
    },
    {
        "icon": "🍽️",
        "title": "Restaurants, Cafés & Cloud Kitchens",
        "benefit": "Get discovered right inside landmark Traveler Guides with verified Halal, Vegetarian, and budget tags — driving high-intent walk-in tourists.",
        "avg_ticket": 85,
    },
    {
        "icon": "🏜️",
        "title": "Tour Operators, Safaris & Yachts",
        "benefit": "Receive heat-safe and health-matched bookings (e.g., gentle evening safaris for families/jet-lagged travelers), reducing last-minute cancellations.",
        "avg_ticket": 260,
    },
    {
        "icon": "✈️",
        "title": "Airlines, Airports & Travel Agencies",
        "benefit": "Monetize 6–20 hour layover passengers with ready-to-go DXB/AUH transit sprints, lounge passes, and return-buffer-safe city tours.",
        "avg_ticket": 320,
    },
    {
        "icon": "🛍️",
        "title": "Malls, Souks & Retail Brands",
        "benefit": "Guide shoppers floor-by-floor, surface Planet Tax-Free VAT refund reminders, and build tourist trust with transparent Gold Souk making-fee audits.",
        "avg_ticket": 400,
    },
    {
        "icon": "🚗",
        "title": "Car Rentals, Mobility & Telecoms",
        "benefit": "Cut customer fine disputes with automated Salik/Darb toll & Abu Dhabi radar education, plus 1-tap Careem/RTA & tourist eSIM/BOTIM onboarding.",
        "avg_ticket": 180,
    },
]


def render_business_partner_tab(convert_aed, home_currency: str, rate_mode: str):
    """Renders the Business & Partner Ecosystem Hub across all UAE industries."""
    if "partner_listings" not in st.session_state:
        st.session_state["partner_listings"] = [
            {"name": "Arabian Tea House (Al Fahidi)", "emirate": "Dubai", "vertical": "Restaurants, Cafés & Cloud Kitchens", "offer": "Complimentary Karak Tea with DubaiPulse", "landmark": "Al Fahidi Historical Neighbourhood"},
            {"name": "Desert Breeze Conservation Tours", "emirate": "Dubai", "vertical": "Tour Operators, Safaris & Yachts", "offer": "15% Off Gentle Sunset Safari", "landmark": "Al Marmoom Desert"},
            {"name": "Corniche Smart Mobility Rentals", "emirate": "Abu Dhabi", "vertical": "Car Rentals, Mobility & Telecoms", "offer": "Free Darb & Radar Alert Setup", "landmark": "Abu Dhabi Corniche"},
        ]

    st.markdown("### 🤝 UAE Business & Partner Ecosystem")
    st.markdown(
        "<span style='color:#cbd5e1; font-size:0.9rem;'>DubaiPulse isn't just for tourists — every hospitality, dining, retail, tour, airline, and mobility business across all 7 Emirates can plug in to reach high-intent visitors at the exact moment they plan.</span>",
        unsafe_allow_html=True,
    )

    # 6 Business Vertical Cards (2 rows of 3)
    for row_start in (0, 3):
        cols = st.columns(3)
        for idx, bv in enumerate(BUSINESS_VERTICALS[row_start:row_start + 3]):
            with cols[idx]:
                st.markdown(f"""
                <div style='background:rgba(15,23,42,0.88); border:1px solid rgba(56,189,248,0.25); border-radius:14px; padding:16px; margin-bottom:12px; height:100%;'>
                    <div style='font-size:1.6rem;'>{bv['icon']}</div>
                    <strong style='color:#38bdf8; font-size:0.95rem;'>{bv['title']}</strong>
                    <p style='color:#cbd5e1; font-size:0.82rem; line-height:1.45; margin:8px 0 0 0;'>{bv['benefit']}</p>
                </div>
                """, unsafe_allow_html=True)

    # Interactive Partner ROI Estimator
    st.markdown("#### 📊 Partner Value & Revenue Estimator")
    r1, r2, r3 = st.columns(3)
    with r1:
        picked_vert = st.selectbox("Business Type", [b["title"] for b in BUSINESS_VERTICALS], key="biz_vert_sel")
    with r2:
        monthly_views = st.slider("Monthly Tourist Views on DubaiPulse", 500, 20000, 3000, step=500, key="biz_views")
    with r3:
        conv_pct = st.slider("Visit / Booking Conversion (%)", 1.0, 15.0, 4.5, step=0.5, key="biz_conv")

    default_ticket = next((b["avg_ticket"] for b in BUSINESS_VERTICALS if b["title"] == picked_vert), 150)
    avg_spend_aed = st.number_input("Average Customer Spend (AED)", min_value=10, max_value=10000, value=default_ticket, step=10, key="biz_ticket")

    est_customers = int(monthly_views * (conv_pct / 100.0))
    est_rev_aed = est_customers * avg_spend_aed
    est_rev_home = convert_aed(est_rev_aed, home_currency, rate_mode)

    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{est_customers:,}</div><div class='stat-lbl'>Est. Monthly Tourists</div></div>", unsafe_allow_html=True)
    with m2:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>AED {est_rev_aed:,.0f}</div><div class='stat-lbl'>Est. Monthly Revenue</div></div>", unsafe_allow_html=True)
    with m3:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{est_rev_home:,.0f} {home_currency}</div><div class='stat-lbl'>In {home_currency}</div></div>", unsafe_allow_html=True)

    # Partner Onboarding Form + Directory
    st.markdown("<br/>", unsafe_allow_html=True)
    with st.expander("➕ List Your UAE Business on DubaiPulse (Instant Preview)", expanded=False):
        with st.form("partner_onboard_form", clear_on_submit=True):
            p1, p2 = st.columns(2)
            with p1:
                p_name = st.text_input("Business Name", placeholder="e.g. Creekside Spice Café")
                p_emirate = st.selectbox("Emirate", ["Dubai", "Abu Dhabi", "Sharjah", "Ras Al Khaimah", "Fujairah", "Ajman", "Umm Al Quwain"])
            with p2:
                p_vert = st.selectbox("Category", [b["title"] for b in BUSINESS_VERTICALS])
                p_offer = st.text_input("Tourist Perk / Offer", placeholder="e.g. 10% off or Free Welcome Drink")
            p_landmark = st.text_input("Nearest Landmark", placeholder="e.g. Gold Souk, Burj Khalifa, Yas Island")
            if st.form_submit_button("🚀 Publish Partner Listing"):
                if p_name.strip():
                    st.session_state["partner_listings"].insert(0, {
                        "name": p_name.strip(),
                        "emirate": p_emirate,
                        "vertical": p_vert,
                        "offer": p_offer.strip() or "Verified DubaiPulse Partner",
                        "landmark": p_landmark.strip() or p_emirate,
                    })
                    st.success(f"Added {p_name.strip()} to the Partner Directory!")

    st.markdown("#### 🌟 Active UAE Business Partners")
    for pt in st.session_state["partner_listings"]:
        st.markdown(f"""
        <div style='background:rgba(15,23,42,0.85); border:1px solid rgba(52,211,153,0.28); border-radius:10px; padding:10px 14px; margin-bottom:8px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;'>
            <div>
                <strong style='color:#f8fafc;'>{pt['name']}</strong>
                <span style='background:rgba(56,189,248,0.18); color:#38bdf8; font-size:0.72rem; font-weight:700; padding:2px 8px; border-radius:6px; margin-left:6px;'>{pt['emirate']}</span>
                <div style='color:#94a3b8; font-size:0.8rem;'>{pt['vertical']} · Near {pt['landmark']}</div>
            </div>
            <span style='background:rgba(52,211,153,0.18); color:#34d399; font-size:0.78rem; font-weight:700; padding:4px 10px; border-radius:8px;'>🎁 {pt['offer']}</span>
        </div>
        """, unsafe_allow_html=True)

    # ── MASTERCLASS 3 VENTURE & UNIT ECONOMICS SECTION ──
    st.markdown("---")
    st.markdown("### 💎 Venture Viability & Unit Economics (Championship Model)")
    st.markdown(
        "<span style='color:#cbd5e1; font-size:0.9rem;'>Built around the core venture question: <em>\"Will someone pay enough to keep your agent running?\"</em></span>",
        unsafe_allow_html=True,
    )

    v1, v2, v3 = st.columns(3)
    with v1:
        st.markdown("""
        <div style='background:rgba(15,23,42,0.9); border:1px solid rgba(56,189,248,0.3); border-radius:12px; padding:14px; height:100%;'>
            <strong style='color:#38bdf8;'>1️⃣ Who Pays for DubaiPulse?</strong>
            <ul style='color:#cbd5e1; font-size:0.82rem; padding-left:18px; margin-top:8px; line-height:1.5;'>
                <li><strong>UAE Businesses (B2B):</strong> Featured partner slots & booking commissions (tours, dining, hotels, rentals).</li>
                <li><strong>Airlines / Hotels (Licensing):</strong> White-label layover & guest concierge API.</li>
                <li><strong>Tourists (Freemium):</strong> Free core guide + optional Pro Trip Pass (AED 25).</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with v2:
        st.markdown("""
        <div style='background:rgba(15,23,42,0.9); border:1px solid rgba(52,211,153,0.3); border-radius:12px; padding:14px; height:100%;'>
            <strong style='color:#34d399;'>2️⃣ What Does 1 Task Cost Us?</strong>
            <ul style='color:#cbd5e1; font-size:0.82rem; padding-left:18px; margin-top:8px; line-height:1.5;'>
                <li><strong>Hybrid Cache / Rule Tools:</strong> ~AED 0.001 / task (near zero).</li>
                <li><strong>Live LLM Tool-Call:</strong> ~AED 0.02 / task (fast flash-tier model).</li>
                <li><strong>Voice Audio Readout:</strong> ~AED 0.01 / cached clip.</li>
                <li><strong>Total Cost per Tourist Trip (20 tasks):</strong> &lt; AED 0.50.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with v3:
        st.markdown("""
        <div style='background:rgba(15,23,42,0.9); border:1px solid rgba(251,191,36,0.3); border-radius:12px; padding:14px; height:100%;'>
            <strong style='color:#fbbf24;'>3️⃣ Why Will Tourists Switch?</strong>
            <ul style='color:#cbd5e1; font-size:0.82rem; padding-left:18px; margin-top:8px; line-height:1.5;'>
                <li>Replaces <strong>6 separate apps</strong> (Maps, Careem, Nol, Food, Currency, UAE Law) in one calm screen.</li>
                <li>Prevents expensive fines (AED 400 jaywalking, Abu Dhabi speed cameras, Sharjah rules).</li>
                <li>Works in <strong>8+ languages</strong> with audio readout & wearable health adaptation.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # Interactive Unit Economics Calculator (Fully Loaded Cost per Successful Task)
    st.markdown("#### 🧮 Fully Loaded Unit Economics (Cost per Successful Task)")
    ue1, ue2, ue3, ue4 = st.columns(4)
    with ue1:
        monthly_runs = st.number_input("Monthly AI Runs", min_value=100, max_value=100000, value=1000, step=100, key="ue_runs")
    with ue2:
        success_rate = st.slider("Task Success Rate (%)", 50, 100, 90, key="ue_succ")
    with ue3:
        var_cost_per_run = st.number_input("Variable API Cost / Run (AED)", min_value=0.005, max_value=2.0, value=0.075, step=0.005, format="%.3f", key="ue_var")
    with ue4:
        fixed_human_aed = st.number_input("Hosting + Human Checking (AED/mo)", min_value=0, max_value=5000, value=440, step=20, key="ue_fixed")

    successful_tasks = max(1, int(monthly_runs * (success_rate / 100.0)))
    total_monthly_cost_aed = (monthly_runs * var_cost_per_run) + fixed_human_aed
    cost_per_succ_aed = total_monthly_cost_aed / successful_tasks
    cost_per_succ_home = convert_aed(cost_per_succ_aed, home_currency, rate_mode)

    rev_per_trip_aed = st.number_input("Avg Partner/Pass Revenue per Tourist Trip (~10 tasks, AED)", min_value=1.0, max_value=500.0, value=18.0, step=1.0, key="ue_rev")
    trip_cost_aed = cost_per_succ_aed * 10
    net_margin_aed = rev_per_trip_aed - trip_cost_aed
    margin_pct = (net_margin_aed / rev_per_trip_aed * 100.0) if rev_per_trip_aed > 0 else 0.0
    net_margin_home = convert_aed(net_margin_aed, home_currency, rate_mode)

    u_m1, u_m2, u_m3, u_m4 = st.columns(4)
    with u_m1:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{successful_tasks:,}</div><div class='stat-lbl'>Successful Tasks / Mo</div></div>", unsafe_allow_html=True)
    with u_m2:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>AED {cost_per_succ_aed:.2f}</div><div class='stat-lbl'>Cost / Successful Task (~{cost_per_succ_home:.2f} {home_currency})</div></div>", unsafe_allow_html=True)
    with u_m3:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>AED {net_margin_aed:.2f}</div><div class='stat-lbl'>Net Profit / Trip (~{net_margin_home:.2f} {home_currency})</div></div>", unsafe_allow_html=True)
    with u_m4:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{margin_pct:.1f}%</div><div class='stat-lbl'>Gross Unit Margin</div></div>", unsafe_allow_html=True)

    # AI Agent Connector Schema (Meta Muse / External Agent Discovery Ready)
    with st.expander("🔌 AI Agent Connector Schema (Meta Muse & External Agent Discovery Ready)", expanded=False):
        st.markdown(
            "<span style='color:#cbd5e1; font-size:0.85rem;'>Every verified UAE restaurant, hotel, and tour partner in DubaiPulse can be exposed as a live machine-readable connector — so both DubaiPulse and external personal agents (like Meta Muse) can check hours, dietary tags, offers, and refer tourists seamlessly.</span>",
            unsafe_allow_html=True,
        )
        sample_partner = st.session_state["partner_listings"][0] if st.session_state["partner_listings"] else {
            "name": "Arabian Tea House (Al Fahidi)", "emirate": "Dubai", "vertical": "Restaurants, Cafés & Cloud Kitchens", "offer": "Complimentary Karak Tea", "landmark": "Al Fahidi Historical Neighbourhood"
        }
        connector_payload = {
            "schema": "dubaipulse.partner.connector.v1",
            "business_name": sample_partner["name"],
            "emirate": sample_partner["emirate"],
            "category": sample_partner["vertical"],
            "near_landmark": sample_partner["landmark"],
            "tourist_offer": sample_partner["offer"],
            "human_approval_required": True,
            "halal_certified": True,
            "pilot_status": "Free 2-Week Championship Pilot (AED 99/mo post-launch)",
        }
        st.json(connector_payload)
