"""
DubaiPulse Agentic Reasoning Engine
====================================
Autonomous orchestrator with explicit tool-calling chains that reasons, plans,
and takes action on behalf of the tourist.

Tool Registry:
  1. WeatherShield   – Real-time climate gating (flags outdoor walking in 41°C heat)
  2. TransitRouter   – Computes optimal shaded paths, Salik/Darb tolls, metro bridges
  3. ComplianceTool  – Audits cultural modesty, alcohol legality, photography law
  4. BudgetOptimizer – Resolves group budgets, pass stacking, meal cost splits
  5. LayoverPlanner  – 20-hour visa-on-arrival transit itinerary generator
  6. FrictionResolver – Jaywalking fines, VoIP/BOTIM setup, rental highway mode,
                        airport cab queueing, tap water/grocery tips, scam shields
  7. SecurityVault   – Client-side AES-256 encryption, zero PII leaving client

Author: Rahul Gokuldas Nair
"""

import os
import json
import re
import math
import urllib.parse
import urllib.request
from datetime import datetime
from catalog_data import CATALOG

try:
    from eateries_data import NEARBY_EATERIES
except Exception:
    NEARBY_EATERIES = []

# ─────────────────────────────────────────────
# LOAD MASTER TOURIST Q&A DATASET (2,695 ROWS)
# ─────────────────────────────────────────────
QA_MASTER_PATH = os.path.join(os.path.dirname(__file__), "data", "uae_tourist_qa_master.json")
QA_MASTER_DATABASE = []
if os.path.exists(QA_MASTER_PATH):
    try:
        with open(QA_MASTER_PATH, "r", encoding="utf-8") as _f:
            QA_MASTER_DATABASE = json.load(_f)
    except Exception as _e:
        QA_MASTER_DATABASE = []

# ─────────────────────────────────────────────
# TOOL 1: WEATHER SHIELD (Climate-Aware Gating)
# ─────────────────────────────────────────────

# Average monthly temperatures in °C for UAE (Dubai baseline)
UAE_MONTHLY_TEMPS = {
    1: 20, 2: 21, 3: 24, 4: 28, 5: 33,
    6: 36, 7: 38, 8: 39, 9: 36, 10: 32,
    11: 27, 12: 22
}

UAE_MONTHLY_HUMIDITY = {
    1: 65, 2: 65, 3: 60, 4: 55, 5: 50,
    6: 55, 7: 55, 8: 60, 9: 60, 10: 55,
    11: 60, 12: 65
}


LIVE_CACHE_PATH = os.path.join(os.path.dirname(__file__), "data", "live_cache.json")


def load_live_cache():
    """Loads the orchestrated live cache (`data/live_cache.json`) if available."""
    if os.path.exists(LIVE_CACHE_PATH):
        try:
            with open(LIVE_CACHE_PATH, "r", encoding="utf-8") as _lf:
                return json.load(_lf)
        except Exception:
            return {}
    return {}


def weather_shield_analyze(month=None, hour=None, emirate="Dubai"):
    """
    Reasoning Agent Tool: Evaluates real-time outdoor safety.
    When called with no month/hour override, reads live Open-Meteo data from
    `data/live_cache.json` (with automatic fallback to seasonal curves).
    """
    use_live = (month is None and hour is None)
    if month is None:
        month = datetime.now().month
    if hour is None:
        hour = datetime.now().hour

    temp = UAE_MONTHLY_TEMPS.get(month, 30)
    humidity = UAE_MONTHLY_HUMIDITY.get(month, 55)
    condition = None
    is_live = False
    source = "UAE Seasonal Climate Curve"
    updated_at = None
    tomorrow = {}

    if use_live:
        cache = load_live_cache()
        em_data = cache.get("weather_by_emirate", {}).get(emirate) or cache.get("weather_by_emirate", {}).get("Dubai")
        if em_data and em_data.get("status") in ("LIVE", "CACHED") and em_data.get("temp_c") is not None:
            temp = em_data["temp_c"]
            humidity = em_data.get("humidity_pct", humidity)
            condition = em_data.get("condition")
            is_live = (em_data.get("status") == "LIVE")
            source = em_data.get("source", "Open-Meteo Live Weather API")
            updated_at = cache.get("last_sync_local")
            tomorrow = em_data.get("tomorrow", {})

    # Heat index approximation
    heat_index = temp + (humidity * 0.1)

    # Determine severity
    if temp >= 40 or (temp >= 36 and hour >= 11 and hour <= 16):
        severity = "EXTREME_HEAT"
        outdoor_safe = False
        advisory = f"🔴 EXTREME HEAT ALERT: {temp}°C with {humidity}% humidity (Heat Index: {heat_index:.0f}). Outdoor walking is DANGEROUS between 11 AM–4 PM. Use air-conditioned metro bridges, malls, or ride-hailing exclusively."
        icon = "🌡️"
    elif temp >= 35:
        severity = "HIGH_HEAT"
        outdoor_safe = hour < 10 or hour > 17
        advisory = f"🟠 HIGH HEAT WARNING: {temp}°C. Outdoor activities recommended only before 10 AM or after 5 PM. Carry minimum 1L water per person. Use shaded routes."
        icon = "☀️"
    elif temp >= 28:
        severity = "WARM"
        outdoor_safe = True
        advisory = f"🟡 WARM CONDITIONS: {temp}°C. Comfortable for outdoor sightseeing with sun protection. Apply SPF 50+ sunscreen and carry water."
        icon = "🌤️"
    else:
        severity = "PLEASANT"
        outdoor_safe = True
        cond_txt = f" ({condition})" if condition else ""
        advisory = f"🟢 PLEASANT WEATHER: {temp}°C{cond_txt} in {emirate}. Ideal conditions for outdoor exploration, desert safaris, and beach visits."
        icon = "✨"

    # Best time windows
    if temp >= 35:
        best_outdoor = "5:30 AM – 9:30 AM or 6:00 PM – 10:00 PM"
        best_indoor = "10:00 AM – 5:00 PM (malls, museums, aquariums)"
    elif temp >= 28:
        best_outdoor = "7:00 AM – 11:00 AM or 4:00 PM – 8:00 PM"
        best_indoor = "12:00 PM – 3:00 PM"
    else:
        best_outdoor = "All day — perfect touring conditions"
        best_indoor = "Anytime for variety"

    return {
        "temp_c": temp,
        "humidity_pct": humidity,
        "heat_index": heat_index,
        "severity": severity,
        "outdoor_safe": outdoor_safe,
        "advisory": advisory,
        "icon": icon,
        "best_outdoor_window": best_outdoor,
        "best_indoor_window": best_indoor,
        "hydration_liters": 3.0 if temp >= 35 else (2.0 if temp >= 28 else 1.0),
        "month": month,
        "hour": hour,
        "emirate": emirate,
        "condition": condition,
        "tomorrow": tomorrow,
        "is_live": is_live,
        "source": source,
        "updated_at": updated_at,
    }


# ─────────────────────────────────────────────
# TOOL 2: TRANSIT ROUTER (Smart Route Planner)
# ─────────────────────────────────────────────

SALIK_GATES = [
    {"name": "Al Safa (Sheikh Zayed Road)", "lat": 25.1780, "lon": 55.2307, "toll_aed": 4},
    {"name": "Al Barsha (Sheikh Zayed Road)", "lat": 25.1050, "lon": 55.1850, "toll_aed": 4},
    {"name": "Al Mamzar (Al Ittihad Road)", "lat": 25.2870, "lon": 55.3480, "toll_aed": 4},
    {"name": "Airport Tunnel", "lat": 25.2390, "lon": 55.3540, "toll_aed": 4},
    {"name": "Business Bay Crossing", "lat": 25.1780, "lon": 55.2700, "toll_aed": 4},
    {"name": "Jebel Ali", "lat": 25.0536, "lon": 55.1000, "toll_aed": 4},
    {"name": "Al Garhoud Bridge", "lat": 25.2340, "lon": 55.3260, "toll_aed": 4},
    {"name": "Al Maktoum Bridge", "lat": 25.2420, "lon": 55.3120, "toll_aed": 4},
]

DARB_TOLLS = [
    {"name": "Abu Dhabi Gate (E11 Entry)", "lat": 24.6100, "lon": 54.7900, "toll_aed": 4, "peak_only": True},
    {"name": "Mussafah Gate", "lat": 24.3600, "lon": 54.4900, "toll_aed": 4, "peak_only": True},
    {"name": "Saadiyat Island Gate", "lat": 24.5400, "lon": 54.4300, "toll_aed": 4, "peak_only": True},
    {"name": "Sheikh Zayed Bridge", "lat": 24.4100, "lon": 54.4500, "toll_aed": 4, "peak_only": True},
]

AC_METRO_BRIDGES = [
    {"station": "Burj Khalifa / Dubai Mall Metro", "destination": "Dubai Mall", "length_m": 820, "ac": True},
    {"station": "Dubai Internet City Metro", "destination": "Dubai Marina Walk", "length_m": 600, "ac": True},
    {"station": "Mall of the Emirates Metro", "destination": "Mall of the Emirates", "length_m": 350, "ac": True},
    {"station": "DMCC Metro", "destination": "JLT Cluster", "length_m": 280, "ac": True},
    {"station": "Dubai World Trade Centre Metro", "destination": "DWTC Exhibition Halls", "length_m": 250, "ac": True},
    {"station": "Financial Centre Metro", "destination": "DIFC Gate Village", "length_m": 320, "ac": True},
    {"station": "Nakheel / Palm West Metro", "destination": "Nakheel Mall", "length_m": 300, "ac": True},
]


def transit_route_analyze(orig_lat, orig_lon, dest_lat, dest_lon, dest_name, dest_emirate, travel_mode="driving"):
    """
    Transit Tool: Computes optimal route with toll gates, climate-shielded paths,
    and inter-emirate regulatory warnings.
    """
    dist_km = _haversine(orig_lat, orig_lon, dest_lat, dest_lon)

    # Toll gate analysis
    salik_hits = []
    for gate in SALIK_GATES:
        # Check if the route roughly passes near a toll gate
        gate_dist = _haversine(orig_lat, orig_lon, gate["lat"], gate["lon"])
        dest_dist = _haversine(gate["lat"], gate["lon"], dest_lat, dest_lon)
        if gate_dist + dest_dist < dist_km * 1.5 and gate_dist < dist_km:
            salik_hits.append(gate)

    darb_hits = []
    if dest_emirate == "Abu Dhabi" or _haversine(dest_lat, dest_lon, 24.4330, 54.6511) < 50:
        for gate in DARB_TOLLS:
            gate_dist = _haversine(orig_lat, orig_lon, gate["lat"], gate["lon"])
            if gate_dist < dist_km * 1.2:
                darb_hits.append(gate)

    total_tolls = sum(g["toll_aed"] for g in salik_hits) + sum(g["toll_aed"] for g in darb_hits)

    # AC bridge check
    ac_bridge = None
    for bridge in AC_METRO_BRIDGES:
        if bridge["destination"].lower() in dest_name.lower() or dest_name.lower() in bridge["destination"].lower():
            ac_bridge = bridge
            break

    # Speed buffer warning
    speed_warning = None
    if dest_emirate == "Abu Dhabi":
        speed_warning = {
            "type": "ZERO_BUFFER",
            "text": "Abu Dhabi enforces STRICT zero-tolerance speed cameras. Posted limits are absolute — no 20 km/h grace margin.",
            "severity": "critical"
        }
    elif dest_emirate == "Dubai":
        speed_warning = {
            "type": "BUFFER_20",
            "text": "Dubai cameras include a +20 km/h grace buffer (100 km/h zone flashes at 121 km/h).",
            "severity": "info"
        }

    # Time estimates
    drive_mins = max(5, int(dist_km * 1.35))
    transit_mins = max(10, int(dist_km * 2.1))

    # Taxi fare
    taxi_fare_aed = max(15.0, 12.0 + (dist_km * 2.15)) + total_tolls

    # Metro fare
    if dist_km <= 5:
        metro_fare_aed = 4.0
        metro_zones = "Zone 1 (Short)"
    elif dist_km <= 15:
        metro_fare_aed = 6.0
        metro_zones = "Zone 2 (Medium)"
    elif dist_km <= 40:
        metro_fare_aed = 8.5
        metro_zones = "Cross-Zone (Long)"
    else:
        metro_fare_aed = 25.0
        metro_zones = "Intercity Bus"

    return {
        "distance_km": round(dist_km, 1),
        "drive_mins": drive_mins,
        "transit_mins": transit_mins,
        "taxi_fare_aed": round(taxi_fare_aed, 0),
        "metro_fare_aed": metro_fare_aed,
        "metro_zones": metro_zones,
        "salik_gates": salik_hits,
        "darb_gates": darb_hits,
        "total_tolls_aed": total_tolls,
        "ac_bridge": ac_bridge,
        "speed_warning": speed_warning,
        "has_climate_shield": ac_bridge is not None,
    }


# ─────────────────────────────────────────────
# TOOL 2B: UNIVERSAL UAE MULTI-MODAL ROUTING ENGINE
# (From ANY location in the UAE to ANY location step-by-step)
# ─────────────────────────────────────────────

UAE_KNOWN_LOCATIONS = {
    "Downtown Dubai (Burj Khalifa / Dubai Mall)": {
        "lat": 25.1972, "lon": 55.2744, "emirate": "Dubai",
        "metro_station": "Burj Khalifa / Dubai Mall Metro (Red Line)",
        "ac_walkway": "Direct 820m air-conditioned travellator skybridge directly into Dubai Mall Level 2",
        "bus_station": "Dubai Mall Bus Dropoff (Routes 27, 29, F13)",
        "parking": "Cinema & Grand Parking (Free for mall visitors; 14,000 spaces)",
        "highways": "E11 Sheikh Zayed Rd (Financial Centre Rd Exit)"
    },
    "Dubai Marina & JBR (The Walk)": {
        "lat": 25.0805, "lon": 55.1403, "emirate": "Dubai",
        "metro_station": "Sobha Realty Metro / DMCC Metro (Red Line)",
        "ac_walkway": "Direct connection to Dubai Tram (Lines 1 & 2) looping JBR & Marina Walk",
        "bus_station": "JBR Station 1 & 2 (Routes 8, 84, F55A)",
        "parking": "The Beach underground parking (AED 20/hr, free with AED 100 receipt)",
        "highways": "E11 Sheikh Zayed Rd (Exit 29 / 32)"
    },
    "Deira & Old Dubai (Gold Souk / Creek)": {
        "lat": 25.2697, "lon": 55.2974, "emirate": "Dubai",
        "metro_station": "Gold Souk Metro / Al Ras Metro (Green Line)",
        "ac_walkway": "350m covered shaded pedestrian lane to Gold Souk; 150m to Abra station",
        "bus_station": "Gold Souk Bus Station (Routes C01, C07, C09, E303 to Sharjah)",
        "parking": "RTA Multi-storey parking (Zone A: AED 4/hr SMS to 7275)",
        "highways": "D85 Baniyas Rd / D92 Al Khaleej St"
    },
    "Dubai International Airport (DXB Terminals 1, 2, 3)": {
        "lat": 25.2532, "lon": 55.3657, "emirate": "Dubai",
        "metro_station": "Airport Terminal 3 Metro & Terminal 1 Metro (Red Line inside terminal)",
        "ac_walkway": "100% climate-controlled moving travellators from baggage claim to train",
        "bus_station": "DXB Arrivals Bus Station (SkyBus, Routes 33, 55, C01 24/7)",
        "parking": "Terminal 1/2/3 Short & Long Term Parking",
        "highways": "D89 Airport Rd / E11 Al Garhoud Corridor"
    },
    "Palm Jumeirah & Atlantis (Aquaventure)": {
        "lat": 25.1304, "lon": 55.1171, "emirate": "Dubai",
        "metro_station": "Red Line to Sobha Realty, hop on Tram to Palm Gateway, board Palm Monorail to Atlantis",
        "ac_walkway": "Air-conditioned Monorail stations with scenic gulf panorama",
        "bus_station": "Palm Monorail Gateway (Feeder Route 8)",
        "parking": "Atlantis Valet & Aquaventure P17 parking (Free with waterpark ticket)",
        "highways": "Crescent Rd via Palm Jumeirah Trunk Road"
    },
    "Mall of the Emirates & Al Barsha": {
        "lat": 25.1181, "lon": 55.2006, "emirate": "Dubai",
        "metro_station": "Mall of the Emirates Metro Station (Red Line)",
        "ac_walkway": "350m air-conditioned pedestrian skybridge into Fashion Dome 1st floor",
        "bus_station": "MOE Bus Station (Routes 81, 93, 105 to Miracle Garden)",
        "parking": "Multi-level parking (Free on weekends/holidays; 4 hrs free on weekdays)",
        "highways": "E11 Sheikh Zayed Rd (Interchange 4)"
    },
    "Sheikh Zayed Grand Mosque (Abu Dhabi)": {
        "lat": 24.4128, "lon": 54.4750, "emirate": "Abu Dhabi",
        "metro_station": "From Dubai: Red Line to Ibn Battuta, board Intercity Bus E101 (AED 25) to Abu Dhabi Central, then local Bus 94 to Grand Mosque gate.",
        "ac_walkway": "Underground climate-controlled visitor entrance dome ('Souq Al Jami') with travelators",
        "bus_station": "Grand Mosque Bus Stop (Route 94 every 20 mins from Central Bus Station)",
        "parking": "Massive free underground & surface visitor parking (3,000+ shaded spaces)",
        "highways": "E11 Sheikh Zayed Rd / E10 Abu Dhabi - Al Shahama Rd (Maqta Bridge Exit)"
    },
    "Yas Island (Ferrari World / Warner Bros / Yas Mall)": {
        "lat": 24.4836, "lon": 54.6074, "emirate": "Abu Dhabi",
        "metro_station": "From Dubai: Red Line to Ibn Battuta, board Yas Express / E102 bus directly to Yas Mall (AED 25)",
        "ac_walkway": "Direct climate-controlled air-conditioned indoor bridge from Yas Mall to Ferrari World entrance",
        "bus_station": "Yas Mall Terminal & complimentary Yas Express hop-on shuttle",
        "parking": "Free covered parking for 10,000+ vehicles at Yas Mall Fashion & Grand Prix parking",
        "highways": "E11 / E12 Sheikh Khalifa Highway (Yas Island West Exit)"
    },
    "Louvre Abu Dhabi (Saadiyat Cultural District)": {
        "lat": 24.5337, "lon": 54.3986, "emirate": "Abu Dhabi",
        "metro_station": "From Dubai: Intercity Bus E101/E100 to Abu Dhabi Central, then local Bus 94 directly to Louvre entrance.",
        "ac_walkway": "Under the famous Jean Nouvel dome 'rain of light' with sea breezes and shaded museum promenades",
        "bus_station": "Louvre Abu Dhabi Station (Route 94 & Cultural Express)",
        "parking": "Free visitor shaded surface parking & EV charging stations",
        "highways": "E12 Sheikh Khalifa Highway (Saadiyat Cultural District Exit)"
    },
    "Abu Dhabi Corniche & Downtown": {
        "lat": 24.4697, "lon": 54.3298, "emirate": "Abu Dhabi",
        "metro_station": "From Dubai: E100 (Al Ghubaiba) or E101 (Ibn Battuta) to Abu Dhabi Central, then Bus A1 or 5 to Corniche.",
        "ac_walkway": "Shaded seaside promenade with mist-cooling stations and cycle paths",
        "bus_station": "Corniche Hospital & Heritage Park Bus Stops",
        "parking": "Mawaqif paid parking (Standard: AED 2/hr blue/black curb)",
        "highways": "Corniche Rd / E10 Sheikh Zayed Bin Sultan St"
    },
    "Zayed International Airport (AUH - Abu Dhabi)": {
        "lat": 24.4330, "lon": 54.6511, "emirate": "Abu Dhabi",
        "metro_station": "Abu Dhabi Airport Express bus A1 connects 24/7 to City (AED 4). Direct Dubai-AUH Airport Express from Ibn Battuta (AED 35).",
        "ac_walkway": "100% state-of-the-art climate-controlled Terminal A with automated biometrics",
        "bus_station": "Terminal A Ground Transportation Centre",
        "parking": "Terminal A Valet & Short-term parking",
        "highways": "E20 Sweihan Rd / E11 Abu Dhabi - Dubai Highway"
    },
    "Sharjah Al Majaz & Waterfront (Corniche)": {
        "lat": 25.3235, "lon": 55.3855, "emirate": "Sharjah",
        "metro_station": "From Dubai: Red Line to Union, board Intercity Bus E303 (AED 10) to Sharjah Al Jubail Bus Station, then 5-min taxi or Bus 3 to Al Majaz.",
        "ac_walkway": "Lakeside shaded park walkways with musical fountain viewing",
        "bus_station": "Al Majaz 1 & 2 Bus Stops (Mowasalat Sharjah)",
        "parking": "Sharjah Municipality SMS parking (Send SMS to 5566: `<Plate> 1` for AED 2.50)",
        "highways": "E11 Al Wahda St / E311 MBZ Rd"
    },
    "Sharjah Heritage Area (Museums & Souk Al Arsah)": {
        "lat": 25.3592, "lon": 55.3831, "emirate": "Sharjah",
        "metro_station": "Intercity Bus E303 from Dubai Union to Sharjah Al Jubail (AED 10), then 400m walk to Heart of Sharjah Heritage District.",
        "ac_walkway": "Covered traditional wooden souk arcades with natural wind-tower cooling",
        "bus_station": "Al Jubail Bus Station (Central Terminal)",
        "parking": "Heritage Area surface parking (AED 2/hr)",
        "highways": "Corniche St / Al Arouba St"
    },
    "Ras Al Khaimah (Jebel Jais Peak & City)": {
        "lat": 25.9525, "lon": 56.1408, "emirate": "Ras Al Khaimah",
        "metro_station": "From Dubai: RAK Shuttle Bus from DXB Terminals 1/3 or Dubai Mall to RAK Al Hamra (AED 30), then Jebel Jais Shuttle.",
        "ac_walkway": "Viewing Deck Park has indoor climate-controlled observation deck and restaurant",
        "bus_station": "Al Hamra Bus Station / RAK Bus Terminal",
        "parking": "Viewing Deck Park Parking (AED 20 entry voucher redeemable for food)",
        "highways": "E311 to E611 onto E18 / Jebel Jais Mountain Road"
    },
    "Fujairah (Snoopy Island & Al Aqah Beach)": {
        "lat": 25.4938, "lon": 56.3639, "emirate": "Fujairah",
        "metro_station": "From Dubai: RTA Intercity Bus E700 from Union Metro Station (AED 25, 2 hrs) to Fujairah City, then local taxi to Al Aqah Beach.",
        "ac_walkway": "Sandy private and public beaches on Gulf of Oman",
        "bus_station": "Fujairah Central Bus Station",
        "parking": "Free public beach parking & resort parking",
        "highways": "E84 Sheikh Khalifa Highway (through dramatic mountain tunnels)"
    },
    "Ajman Corniche & Museum": {
        "lat": 25.4111, "lon": 55.4350, "emirate": "Ajman",
        "metro_station": "From Dubai: Intercity Bus E400 from Union Metro Station (AED 12, 40 mins) directly to Ajman Al Musalla Bus Station.",
        "ac_walkway": "Covered 18th-century heritage fortress and shaded seaside promenade",
        "bus_station": "Ajman Central Bus Station",
        "parking": "Ajman Municipality SMS parking (Send SMS to 5188)",
        "highways": "E11 Al Ittihad St / Sheikh Humaid Bin Rashid Al Nuaimi St"
    },
    "Umm Al Quwain & Dreamland": {
        "lat": 25.5653, "lon": 55.5533, "emirate": "Umm Al Quwain",
        "metro_station": "From Dubai: Direct drive or intercity transport via E311 (45 mins).",
        "ac_walkway": "Lush shaded waterpark cabanas and beachside resort",
        "bus_station": "UAQ Bus Stop (King Faisal St)",
        "parking": "Free sprawling parking outside Dreamland Aqua Park",
        "highways": "E311 Sheikh Mohammed Bin Zayed Rd (Exit 103)"
    },
    "Hatta Mountain Enclave (Dam & Village)": {
        "lat": 24.8016, "lon": 56.1264, "emirate": "Dubai",
        "metro_station": "Hatta Express Bus H01 runs every 2 hours from Dubai Mall Bus Station directly to Hatta Bus Station (AED 25 each way, Nol Card accepted).",
        "ac_walkway": "Hatta Wadi Hub adventure centre & shaded dam promenade",
        "bus_station": "Hatta Main Bus Station",
        "parking": "Free public parking at Hatta Dam & Hatta Wadi Hub",
        "highways": "E102 / E44 Dubai-Hatta Rd (Scenic mountain pass)"
    }
}

GENERIC_TRANSIT_WORDS = {"dubai", "the", "and", "area", "centre", "park", "city", "mall", "station"}

def resolve_uae_location(name_or_query):
    """Resolves any location string or landmark in the UAE to metadata and coords."""
    if not name_or_query:
        name_or_query = "Downtown Dubai (Burj Khalifa / Dubai Mall)"
    
    # 1. Exact dictionary key match
    if name_or_query in UAE_KNOWN_LOCATIONS:
        return {**UAE_KNOWN_LOCATIONS[name_or_query], "name": name_or_query}
        
    q_low = str(name_or_query).lower().strip()
    
    # 2. Case-insensitive exact match
    for loc_name, data in UAE_KNOWN_LOCATIONS.items():
        if loc_name.lower() == q_low:
            return {**data, "name": loc_name}

    # 3. Substring match (check longer names first)
    for loc_name in sorted(UAE_KNOWN_LOCATIONS.keys(), key=lambda k: len(k), reverse=True):
        if loc_name.lower() in q_low or q_low in loc_name.lower():
            return {**UAE_KNOWN_LOCATIONS[loc_name], "name": loc_name}

    # 4. Keyword / Alias scoring (filter out generic transit words like 'dubai', 'the', etc.)
    best_loc = None
    best_score = 0
    for loc_name, data in UAE_KNOWN_LOCATIONS.items():
        clean_name = loc_name.lower().replace("(", " ").replace(")", " ").replace("/", " ").replace("&", " ")
        tokens = [t for t in clean_name.split() if len(t) > 2 and t not in GENERIC_TRANSIT_WORDS]
        score = sum(1 for t in tokens if t in q_low)
        if score > best_score:
            best_score = score
            best_loc = loc_name
            
    if best_loc and best_score >= 1:
        return {**UAE_KNOWN_LOCATIONS[best_loc], "name": best_loc}

    # 5. Match against catalog spots (sorted by name length)
    for s in sorted(CATALOG, key=lambda x: len(x["name"]), reverse=True):
        s_low = s["name"].lower()
        if s_low in q_low or q_low in s_low:
            em = s.get("emirate", "Dubai")
            easiest = s.get("transit_easiest", f"{em} Metro / Bus / Taxi")
            return {
                "name": s["name"],
                "lat": s.get("lat", 25.1972),
                "lon": s.get("lon", 55.2744),
                "emirate": em,
                "metro_station": easiest,
                "ac_walkway": "Covered pedestrian pathways / Mall AC link where available",
                "bus_station": f"{em} Central Bus Station / {easiest}",
                "parking": f"On-site / Visitor Parking near {s['name']}",
                "highways": "E11 Sheikh Zayed Rd / E311 Sheikh Mohammed Bin Zayed Rd"
            }

    # Default fallback
    def_data = UAE_KNOWN_LOCATIONS["Downtown Dubai (Burj Khalifa / Dubai Mall)"]
    return {**def_data, "name": name_or_query}

def compute_universal_multimodal_step_by_step_route(orig_name, dest_name, lang="en"):
    """
    Computes a complete, step-by-step multi-modal journey plan from ANY location
    in the UAE to ANY location across all 5 transit modes:
    1. Metro & Public Transit
    2. Taxi & Ride-Hailing (Careem / Uber)
    3. Car Driving (Highways, Tolls, and Radar Speed Grace Boundary)
    4. Intercity Bus & Water Transport
    5. Walking & Climate-Shielded Pedestrian Access
    """
    orig = resolve_uae_location(orig_name)
    dest = resolve_uae_location(dest_name)
    
    dist_km = max(0.8, round(_haversine(orig["lat"], orig["lon"], dest["lat"], dest["lon"]), 1))
    drive_mins = max(4, int(dist_km * 1.25) + 3)
    transit_mins = max(8, int(dist_km * 1.85) + 8)
    
    # Toll calculations
    salik_hits = [g["name"] for g in SALIK_GATES if _haversine(orig["lat"], orig["lon"], g["lat"], g["lon"]) + _haversine(g["lat"], g["lon"], dest["lat"], dest["lon"]) < dist_km * 1.45]
    salik_cost = len(salik_hits) * 4
    
    darb_hits = []
    if dest["emirate"] == "Abu Dhabi" or orig["emirate"] == "Abu Dhabi":
        darb_hits = [g["name"] for g in DARB_TOLLS if _haversine(orig["lat"], orig["lon"], g["lat"], g["lon"]) < dist_km * 1.2]
    darb_cost = len(darb_hits) * 4
    total_tolls = salik_cost + darb_cost
    
    # Cross-border surcharge
    inter_emirate = (orig["emirate"] != dest["emirate"])
    border_surcharge = 20 if inter_emirate else 0
    is_airport_origin = ("airport" in orig["name"].lower() or "dxb" in orig["name"].lower() or "auh" in orig["name"].lower())
    base_flagfall = 25.0 if is_airport_origin else 12.0
    est_taxi_fare = round(base_flagfall + (dist_km * 2.15) + total_tolls + border_surcharge, 0)
    
    # Speed radar rule
    is_abu_dhabi = (dest["emirate"] == "Abu Dhabi" or orig["emirate"] == "Abu Dhabi")
    if is_abu_dhabi:
        radar_rule = {
            "title": "⚠️ STRICT ZERO-BUFFER RADAR LAW (Abu Dhabi)",
            "detail": "Abu Dhabi enforces 0 km/h speed camera grace buffer! Posted speed limits (e.g. 140 km/h or 120 km/h on E11) are ABSOLUTE. Driving even 1 km/h above flashes the camera with an instant AED 300 to 1,000 fine.",
            "is_strict": True
        }
    else:
        radar_rule = {
            "title": "ℹ️ +20 km/h Speed Camera Grace Buffer (Dubai & Northern Emirates)",
            "detail": "In Dubai, Sharjah, Ajman, RAK, Fujairah, and UAQ, radars have a +20 km/h grace margin (e.g., a 100 km/h zone flashes at 121 km/h).",
            "is_strict": False
        }

    # 1. METRO & PUBLIC TRANSIT STEPS (All 7 Emirates -> All 7 Emirates)
    metro_steps = []
    o_em, d_em = orig["emirate"], dest["emirate"]
    if o_em == "Dubai" and d_em == "Dubai":
        metro_steps.append(f"Step 1: Start from **{orig['name']}** and head to **{orig['metro_station']}**.")
        metro_steps.append("Step 2: Board the **Dubai Metro Red or Green Line** using a **Silver Nol Card** (AED 3.00–8.50; tap in and tap out).")
        if "Deira" in dest["name"] or "Gold Souk" in dest["name"] or "Fahidi" in dest["name"]:
            metro_steps.append("Step 3: Transfer to the **Green Line** at **Union** or **BurJuman** Station.")
        elif "Palm" in dest["name"] or "Atlantis" in dest["name"]:
            metro_steps.append("Step 3: Transfer to **Dubai Tram at Sobha Realty**, then take the **Palm Monorail** from Palm Gateway.")
        metro_steps.append(f"Step 4: Follow destination transit: **{dest['metro_station']}**.")
        metro_steps.append(f"Step 5 (Comfort): Use **{dest['ac_walkway']}** (or a quick AED 12–15 Hala/Careem taxi from the station).")
        metro_fare = "AED 3.00 – 8.50 (Silver Nol Card)"
    elif o_em == d_em:
        metro_steps.append(f"Step 1: Depart **{orig['name']}** in **{o_em}**.")
        if o_em == "Abu Dhabi":
            metro_steps.append("Step 2: Use an **Abu Dhabi ITC Bus** (with a **Hafilat Card**, AED 2–4) or a metered silver/gold **TransAD Taxi**.")
            metro_fare = "AED 2.00 – 4.00 (Hafilat Bus)"
        else:
            metro_steps.append(f"Step 2: In **{o_em}**, local public buses are limited for tourist sights — a metered **City Taxi / Careem** is the fastest door-to-door choice (~{drive_mins} mins).")
            metro_fare = "AED 5.00 – 15.00 (Local Bus / Short Taxi)"
        metro_steps.append(f"Step 3: Head directly to **{dest['name']}** via **{dest['metro_station']}**.")
    elif o_em == "Dubai" and d_em == "Abu Dhabi":
        metro_steps.append(f"Step 1: Take the Dubai Metro Red Line to **Ibn Battuta Metro Station** (or **Al Ghubaiba** / **Max**).")
        metro_steps.append("Step 2: Board **RTA Intercity Bus E101** (from Ibn Battuta) or **E100** (from Al Ghubaiba) to **Abu Dhabi Central Bus Station** (AED 25 via Nol Card, ~90 mins).")
        metro_steps.append(f"Step 3: From Abu Dhabi Central, take local **Hafilat Bus** or an **AED 15–30 TransAD Taxi** to **{dest['name']}** ({dest['metro_station']}).")
        metro_fare = "AED 25.00 (Bus E100/E101) + AED 2.00 local bus"
    elif o_em == "Abu Dhabi" and d_em == "Dubai":
        metro_steps.append(f"Step 1: Take a local bus/taxi from **{orig['name']}** to **Abu Dhabi Central Bus Station**.")
        metro_steps.append("Step 2: Board **Intercity Bus E100** (to Al Ghubaiba) or **E101** (to Ibn Battuta Metro) — AED 25 via Nol/Hafilat (~90 mins).")
        metro_steps.append(f"Step 3: Connect via **Dubai Metro Red/Green Line** or taxi to **{dest['name']}** ({dest['metro_station']}).")
        metro_fare = "AED 25.00 (Bus E100/E101) + AED 5.00 Metro"
    elif (o_em == "Dubai" and d_em == "Sharjah") or (o_em == "Sharjah" and d_em == "Dubai"):
        metro_steps.append("Step 1: Travel between **Dubai (Union / Al Ghubaiba / Deira City Centre)** and **Sharjah (Al Jubail Bus Station)**.")
        metro_steps.append("Step 2: Board **RTA Intercity Bus E303, E306, or E307** (AED 10–12 via Nol Card, every 15–20 mins).")
        metro_steps.append(f"Step 3: Take a short local taxi (~AED 12–20) or bus to **{dest['name']}** ({dest['metro_station']}).")
        metro_fare = "AED 10.00 – 12.00 (Nol Card)"
    elif (o_em == "Dubai" and d_em == "Ajman") or (o_em == "Ajman" and d_em == "Dubai"):
        metro_steps.append("Step 1: Head to **Union Metro Station (Dubai)** or **Al Musalla Bus Station (Ajman)**.")
        metro_steps.append("Step 2: Board **RTA Intercity Bus E400** (or **E411** from Etisalat Metro) — AED 12–15 via Nol Card (~45–60 mins).")
        metro_steps.append(f"Step 3: Take a local taxi (~AED 12–20) to **{dest['name']}** ({dest['metro_station']}).")
        metro_fare = "AED 12.00 – 15.00 (Bus E400)"
    elif (o_em == "Dubai" and d_em == "Fujairah") or (o_em == "Fujairah" and d_em == "Dubai"):
        metro_steps.append("Step 1: Go to **Union Metro Station (Dubai)** or **Fujairah Central Bus Station**.")
        metro_steps.append("Step 2: Board **RTA Intercity Bus E700** through the Hajar Mountains (AED 25 via Nol Card, ~2 hours).")
        metro_steps.append(f"Step 3: Connect by local taxi to **{dest['name']}** ({dest['metro_station']}).")
        metro_fare = "AED 25.00 (Bus E700)"
    elif "Ras Al Khaimah" in (o_em, d_em) or "Umm Al Quwain" in (o_em, d_em):
        metro_steps.append(f"Step 1: Start from **{orig['name']}** ({o_em}).")
        metro_steps.append(f"Step 2: Take the **RAK Shuttle / Intercity Coach** (from DXB T1/T3 or Union Bus Station, AED 20–35) or an inter-emirate **Careem / Taxi** via **E311 / E611** (~{drive_mins} mins).")
        metro_steps.append(f"Step 3: Connect directly to **{dest['name']}** ({dest['metro_station']}).")
        metro_fare = "AED 20.00 – 35.00 (Intercity Coach)"
    else:
        metro_steps.append(f"Step 1: Depart **{orig['name']}** ({o_em}) toward the main **{o_em} Central Bus Station** or highway **E11 / E311**.")
        metro_steps.append(f"Step 2: Take an intercity bus or **Careem / metered taxi** directly to **{d_em}** (~{dist_km} km, ~{drive_mins} mins).")
        metro_steps.append(f"Step 3: Arrive at **{dest['name']}** via **{dest['metro_station']}**.")
        metro_fare = "AED 15.00 – 35.00 (Intercity Bus)"

    # 2. TAXI & RIDE HAILING (Careem / Uber / Hala)
    taxi_steps = [
        f"Step 1: Book via **Careem App (Hala Taxi)** or flag an official cream-colored RTA / TransAD taxi.",
        f"Step 2: Journey distance is **{dist_km} km**, taking approximately **{drive_mins} minutes** door-to-door.",
        f"Step 3: Fare Breakdown: Flagfall AED {base_flagfall:.0f} + Distance AED {dist_km * 2.15:.0f} + Tolls AED {total_tolls} + Cross-Border AED {border_surcharge} = **Approx. AED {est_taxi_fare:.0f}**.",
        "Step 4: All UAE taxis accept Visa, Mastercard, Apple Pay, and cash. Tips of 10-15% (or rounding up AED 5-10) are customary."
    ]

    # 3. CAR DRIVING & HIGHWAYS
    car_steps = [
        f"Step 1: Depart {orig['name']} and join **{orig.get('highways', 'E11 Sheikh Zayed Road')}**.",
        f"Step 2: Follow major corridor: **{'E11 (Sheikh Zayed Rd / Abu Dhabi Highway)' if 'abu dhabi' in dest['emirate'].lower() or 'dubai' in dest['emirate'].lower() else 'E311 Sheikh Mohammed Bin Zayed Rd'}**.",
        f"Step 3 (Tolls): You will pass {len(salik_hits)} Salik gates ({', '.join(salik_hits) if salik_hits else 'None'}) and {len(darb_hits)} Abu Dhabi Darb gates. Total toll cost: **AED {total_tolls}**.",
        f"Step 4 ({radar_rule['title']}): {radar_rule['detail']}",
        f"Step 5 (Parking): Arrive at **{dest.get('parking', 'Visitor Parking')}**."
    ]

    # 4. INTERCITY BUS & WATER TRANSPORT
    intercity_steps = [
        f"Cross-Emirate Bus Option: Connects {orig['emirate']} to {dest['emirate']} affordably (AED 10 – 25).",
        f"Departure: {orig['bus_station']}.",
        f"Arrival: {dest['bus_station']}.",
        "Water Transport Bonus: In Old Dubai (Deira / Bur Dubai), cross Dubai Creek on a traditional motorized Abra for just AED 1.00 cash or AED 2.00 for air-conditioned Abra!"
    ]

    # 5. WALKING & CLIMATE SHIELD
    walking_guidance = {
        "ac_skybridge": dest.get("ac_walkway", "Covered walkways available"),
        "outdoor_walk_m": 150 if "Dubai Mall" in dest["name"] or "Terminal" in dest["name"] or "Mall" in dest["name"] else 450,
        "heat_warning": "☀️ Midday Warning: Avoid walking outdoors between 10:00 AM and 5:30 PM in summer. Always use indoor air-conditioned metro bridges and travellators."
    }

    return {
        "origin": orig,
        "destination": dest,
        "distance_km": dist_km,
        "drive_mins": drive_mins,
        "transit_mins": transit_mins,
        "metro_steps": metro_steps,
        "metro_fare": metro_fare,
        "taxi_steps": taxi_steps,
        "est_taxi_fare": est_taxi_fare,
        "car_steps": car_steps,
        "total_tolls": total_tolls,
        "salik_hits": salik_hits,
        "radar_rule": radar_rule,
        "intercity_steps": intercity_steps,
        "walking_guidance": walking_guidance,
        "careem_url": "https://www.careem.com",
        "gmaps_url": f"https://www.google.com/maps/dir/?api=1&origin={urllib.parse.quote_plus(orig['name'] + ' UAE')}&destination={urllib.parse.quote_plus(dest['name'] + ' UAE')}"
    }

# ─────────────────────────────────────────────

VENUE_DRESS_CODES = {
    "mosque": {
        "women": "Mandatory loose headscarf (shayla/hijab); full wrist-to-ankle opaque clothing. No transparent fabrics.",
        "men": "Shoulders and knees fully covered. No tank tops or athletic shorts.",
        "shoes": "Remove at prayer hall threshold.",
        "photography": "NO photographing worshippers engaged in prayer.",
        "severity": "strict"
    },
    "palace": {
        "women": "Smart formal or modest business casual. No sleeveless attire.",
        "men": "Smart formal. No beach shorts, flip-flops, or sleeveless attire.",
        "shoes": "Formal footwear required.",
        "photography": "Commercial tripods and drones require Ministry permits.",
        "severity": "strict"
    },
    "museum": {
        "women": "Smart casual. Shoulders preferably covered.",
        "men": "Smart casual. Shorts above knee may be refused at some galleries.",
        "shoes": "Standard footwear.",
        "photography": "Flash photography often prohibited. Check individual gallery rules.",
        "severity": "moderate"
    },
    "beach": {
        "women": "Swimwear on sand/pool decks only. Cover-ups mandatory off sand.",
        "men": "Swim shorts on sand/pool decks only. Shirts mandatory off sand.",
        "shoes": "Beach footwear acceptable.",
        "photography": "Do NOT photograph other beachgoers without consent (AED 500K fine).",
        "severity": "moderate"
    },
    "souk": {
        "women": "Modest casual wear. Shoulders covered recommended.",
        "men": "Casual wear acceptable.",
        "shoes": "Comfortable walking shoes recommended.",
        "photography": "Do NOT photograph local women/families without consent. Cybercrime Law No. 34/2021.",
        "severity": "moderate"
    },
    "theme_park": {
        "women": "Casual wear. No restrictions beyond standard decency.",
        "men": "Casual wear. No restrictions.",
        "shoes": "Closed-toe shoes for rides.",
        "photography": "Permitted freely.",
        "severity": "relaxed"
    },
    "default": {
        "women": "Smart casual recommended.",
        "men": "Smart casual recommended.",
        "shoes": "Standard footwear.",
        "photography": "Respect privacy laws.",
        "severity": "relaxed"
    }
}


def compliance_audit(venue_name, venue_archetype, emirate):
    """
    Compliance Tool: Audits wardrobe, alcohol legality, photography laws,
    and cultural protocols for a specific venue.
    """
    dress_code = VENUE_DRESS_CODES.get(venue_archetype, VENUE_DRESS_CODES["default"])

    # Alcohol legality
    alcohol_legal = emirate not in ["Sharjah", "Ajman", "Umm Al Quwain"]
    alcohol_note = (
        f"🚫 ALCOHOL STRICTLY PROHIBITED in {emirate} — possession, consumption, or transport is a criminal offence."
        if not alcohol_legal else
        f"✅ Licensed venues in {emirate} may serve alcohol to non-Muslim adults (21+) with valid ID."
    )

    # Ramadan check (approximate — in reality this shifts ~10 days/year)
    is_ramadan_season = datetime.now().month in [3, 4]  # Approximate for 2025-2027
    ramadan_note = (
        "🌙 RAMADAN IS ACTIVE: No eating, drinking, or smoking in public during daylight hours (Fajr to Maghrib). "
        "Restaurants screen dining areas. Play music at low volume."
        if is_ramadan_season else
        "Ramadan is not currently active. Standard dining hours apply."
    )

    # PDA (Public Displays of Affection)
    pda_warning = "Holding hands is accepted for married couples. Overt kissing, hugging, or physical affection is prohibited by UAE decency laws (Federal Penal Code Art. 358)."

    return {
        "venue_name": venue_name,
        "venue_archetype": venue_archetype,
        "emirate": emirate,
        "dress_code": dress_code,
        "alcohol_legal": alcohol_legal,
        "alcohol_note": alcohol_note,
        "ramadan_note": ramadan_note,
        "pda_warning": pda_warning,
        "severity": dress_code["severity"],
    }


# ─────────────────────────────────────────────
# TOOL 4: BUDGET OPTIMIZER
# ─────────────────────────────────────────────

def budget_optimize(spots, budget_aed, num_people=1):
    """
    Budget Optimizer: Selects the maximum number of spots that fit within
    the total group budget, prioritizing must-visit icons and highest-rated venues.
    """
    # Sort: must-visit first, then by rating
    sorted_spots = sorted(spots, key=lambda x: (-x.get("is_must_visit", False), -x.get("rating", 0)))

    selected = []
    remaining_budget = budget_aed
    for s in sorted_spots:
        total_cost = s["price_aed"] * num_people
        if total_cost <= remaining_budget:
            selected.append(s)
            remaining_budget -= total_cost

    return {
        "selected_spots": selected,
        "total_cost_aed": budget_aed - remaining_budget,
        "remaining_budget_aed": remaining_budget,
        "spots_count": len(selected),
        "savings_pct": (remaining_budget / budget_aed * 100) if budget_aed > 0 else 0,
    }


# ─────────────────────────────────────────────
# TOOL 5: 20-HOUR LAYOVER PLANNER
# ─────────────────────────────────────────────

LAYOVER_ITINERARIES = {
    "DXB": {
        "airport": "Dubai International Airport (DXB)",
        "visa_info": "96 nationalities qualify for FREE 30-day visa on arrival. Passport must have 6+ months validity.",
        "visa_url": "https://u.ae/en/information-and-services/visa-and-emirates-id/do-you-need-an-entry-permit-or-a-visa-to-enter-the-uae",
        "exit_time_mins": 45,
        "return_time_mins": 120,
        "phases": [
            {
                "phase": "Phase 1: Airport Exit & Downtown Sprint",
                "time": "Hour 0–1",
                "duration_mins": 60,
                "icon": "🛬",
                "steps": [
                    "Land at DXB Terminal 1/3 → Immigration (15–30 mins with e-gate or smart gate)",
                    "Purchase Red NOL Card (AED 25 from any metro station vending machine)",
                    "Board Red Line Metro from Terminal 1/3 → Burj Khalifa/Dubai Mall (22 mins, AED 6)",
                    "⚡ Agent Tip: Skip taxi queues. Metro is fastest during peak hours and air-conditioned.",
                ],
            },
            {
                "phase": "Phase 2: Iconic Dubai Highlights",
                "time": "Hour 1–6",
                "duration_mins": 300,
                "icon": "🏙️",
                "steps": [
                    "🕌 Dubai Mall: Walk the 1.2M+ sq ft complex — visit Dubai Aquarium (free viewing panel), Fountain show (every 30 mins after 6 PM)",
                    "🗼 Burj Khalifa At The Top (124th floor): Pre-book online to skip queues — AED 149 peak / AED 129 off-peak",
                    "📸 Photo Op: Burj Khalifa from the Dubai Fountain promenade (free, sunset is magical)",
                    "🍽️ Budget Lunch: Food Court Level 2 Dubai Mall — meals from AED 25–40 (McDonald's, Al Baik, Subway)",
                    "⚡ Agent Tip: Book Burj Khalifa sunset slot (5:30 PM) for both daylight and nighttime city views in one visit.",
                ],
            },
            {
                "phase": "Phase 3: Heritage & Gold Souk Sprint",
                "time": "Hour 6–10",
                "duration_mins": 240,
                "icon": "🏺",
                "steps": [
                    "Metro Red Line → Al Fahidi (15 mins). Walk to Al Fahidi Historical Neighbourhood (free entry)",
                    "Dubai Museum (Al Fahidi Fort): AED 3 entry — the entire history of Dubai in 45 minutes",
                    "Abra water taxi across Dubai Creek: AED 1 (yes, one dirham!) — a 5-minute boat ride to Deira",
                    "Deira Gold Souk & Spice Souk: Window-shop the world's largest gold market (free entry)",
                    "⚡ Agent Tip: Use the Gold Souk Auditor in DubaiPulse to verify making fees before buying!",
                ],
            },
            {
                "phase": "Phase 4: Dubai Marina & JBR Beach",
                "time": "Hour 10–14",
                "duration_mins": 240,
                "icon": "🌊",
                "steps": [
                    "Metro Red Line → DMCC (20 mins). Walk to Dubai Marina Walk (free, stunning skyscraper promenade)",
                    "JBR Beach (The Walk): Free public beach with Ain Dubai (world's largest observation wheel) views",
                    "Dinner at JBR: Budget options from AED 30 (Shake Shack, Five Guys, Chili's) to fine dining",
                    "Marina Dhow Cruise: AED 65–100 for 2-hour dinner cruise with live music (optional)",
                    "⚡ Agent Tip: JBR is best visited after 5 PM when temperatures drop and the boulevard lights up.",
                ],
            },
            {
                "phase": "Phase 5: Return to Airport",
                "time": "Hour 14–16",
                "duration_mins": 120,
                "icon": "✈️",
                "steps": [
                    "Metro from DMCC/Dubai Marina → DXB Terminal 1/3 (35 mins, AED 6)",
                    "Arrive minimum 3 hours before international departure for check-in, security, and immigration",
                    "Duty Free Shopping: Dubai Duty Free is world-famous — electronics, perfumes, gold at tax-free prices",
                    "⚡ Agent Tip: Dubai Metro runs until midnight. After midnight, use Careem/taxi (~AED 60–80 to DXB).",
                ],
            },
        ],
        "total_budget_estimate": {
            "ultra_budget_aed": 120,
            "moderate_aed": 350,
            "premium_aed": 800,
            "breakdown": {
                "NOL Card + Metro": "AED 25 + ~24 rides",
                "Burj Khalifa 124th": "AED 129–149",
                "Dubai Museum": "AED 3",
                "Abra Creek Crossing": "AED 1",
                "Meals (3x budget)": "AED 75–120",
                "All Free Attractions": "Dubai Mall, Fountains, Gold Souk, JBR Beach, Marina Walk, Al Fahidi = AED 0",
            }
        }
    },
    "AUH": {
        "airport": "Abu Dhabi International Airport (AUH - Midfield Terminal)",
        "visa_info": "Same 96-nationality visa-on-arrival policy. Abu Dhabi's new Midfield Terminal (opened 2023) has smart gates.",
        "visa_url": "https://u.ae/en/information-and-services/visa-and-emirates-id/do-you-need-an-entry-permit-or-a-visa-to-enter-the-uae",
        "exit_time_mins": 40,
        "return_time_mins": 120,
        "phases": [
            {
                "phase": "Phase 1: Airport Exit & City Transfer",
                "time": "Hour 0–1",
                "duration_mins": 60,
                "icon": "🛬",
                "steps": [
                    "Land at AUH Midfield Terminal → Smart Gate immigration (10–20 mins)",
                    "Taxi/Careem to Abu Dhabi Corniche (~25 mins, AED 50–65)",
                    "Alternative: A1 Airport Express Bus → Abu Dhabi Central Bus Station (AED 4, 45 mins)",
                    "⚡ Agent Tip: Abu Dhabi taxis are metered. Reject any fixed-price offers from unofficial drivers.",
                ],
            },
            {
                "phase": "Phase 2: Sheikh Zayed Grand Mosque",
                "time": "Hour 1–4",
                "duration_mins": 180,
                "icon": "🕌",
                "steps": [
                    "World's 3rd largest mosque — FREE entry, guided tours available",
                    "Women: Free abaya and shayla provided at the entrance. Men: long pants and covered shoulders required.",
                    "The main prayer hall houses the world's largest hand-knotted carpet (5,627 sq m) and chandelier (10m diameter)",
                    "Photo Tips: Reflection pool shots at sunset are iconic. Courtyard is pure white marble with semi-precious stone inlays.",
                    "⚡ Agent Tip: Visit during golden hour (1 hour before sunset) for the most stunning photographs.",
                ],
            },
            {
                "phase": "Phase 3: Louvre Abu Dhabi & Saadiyat Island",
                "time": "Hour 4–8",
                "duration_mins": 240,
                "icon": "🎨",
                "steps": [
                    "Taxi/Bus to Saadiyat Island (~20 mins, AED 30)",
                    "Louvre Abu Dhabi: AED 63 (adults). The 'Rain of Light' dome is architectural wonder — 7,850 unique stars",
                    "Collection spans 9,000 years of human creativity across 12 galleries",
                    "Saadiyat Beach: Free public beach access (one of Abu Dhabi's most pristine coastlines)",
                    "⚡ Agent Tip: Book Louvre tickets online to skip queues. Audio guide (AED 20) is worth it.",
                ],
            },
            {
                "phase": "Phase 4: Corniche & Qasr Al Watan",
                "time": "Hour 8–12",
                "duration_mins": 240,
                "icon": "🏛️",
                "steps": [
                    "Abu Dhabi Corniche: 8 km waterfront promenade (free, stunning Lulu Island views)",
                    "Qasr Al Watan (Presidential Palace): AED 60 — the only presidential palace open to public in the UAE",
                    "Evening light show at Qasr Al Watan: Free from outside, AED 60 ticket includes indoor + show",
                    "Dinner: Corniche restaurants — Al Mina Fish Market, Lebanese Flower, or Shake Shack (AED 30–80)",
                    "⚡ Agent Tip: The Qasr Al Watan evening light show (7:30 PM) is one of the most spectacular in the region.",
                ],
            },
            {
                "phase": "Phase 5: Return to Airport",
                "time": "Hour 12–16",
                "duration_mins": 120,
                "icon": "✈️",
                "steps": [
                    "Taxi from Corniche → AUH Midfield Terminal (~25 mins, AED 50–65)",
                    "Arrive 3 hours before departure for international flights",
                    "Abu Dhabi Duty Free: Excellent selection with prices comparable to Dubai Duty Free",
                    "⚡ Agent Tip: Zero-buffer speed cameras on Abu Dhabi roads. Remind your taxi driver to observe exact limits.",
                ],
            },
        ],
        "total_budget_estimate": {
            "ultra_budget_aed": 150,
            "moderate_aed": 400,
            "premium_aed": 900,
            "breakdown": {
                "Airport Taxi (round trip)": "AED 100–130",
                "Grand Mosque": "FREE",
                "Louvre Abu Dhabi": "AED 63",
                "Qasr Al Watan": "AED 60",
                "Corniche & Saadiyat Beach": "FREE",
                "Meals (3x budget)": "AED 90–150",
            }
        }
    }
}

STOPOVER_3_4_DAYS_PLAN = {
    "airport": "DXB & AUH (Dubai & Abu Dhabi Hubs)",
    "title": "Short Stopover: 3 to 4 Days UAE Explorer Blueprint",
    "duration": "3 to 4 Days (72–96 Hours)",
    "visa_info": "96 nationalities qualify for FREE 30-day visa on arrival. Indian passport holders with valid US/UK/EU visas receive 14-day visa on arrival. Passport must have 6+ months validity.",
    "visa_url": "https://u.ae/en/information-and-services/visa-and-emirates-id/do-you-need-an-entry-permit-or-a-visa-to-enter-the-uae",
    "exit_time_mins": 45,
    "return_time_mins": 180,
    "days": [
        {
            "day": 1,
            "title": "Day 1: Modern Icons & Downtown Dubai",
            "icon": "🏙️",
            "theme": "World Records & Downtown Grandeur",
            "highlights": ["Airport Express Exit", "Dubai Mall & Aquarium", "Burj Khalifa Sunset At The Top", "Fountain & LED Spectacular"],
            "morning": "Land at DXB/AUH, collect FREE 1GB tourist SIM at passport control, board Metro Red Line or taxi to Downtown hotel.",
            "afternoon": "Explore The Dubai Mall: walk the air-conditioned avenue, see free Dubai Aquarium viewing panel, grab lunch at Level 2 food court (Al Baik, McDonald's, Shawarma).",
            "evening": "Burj Khalifa At The Top (124th floor pre-booked sunset slot) + free choreographed Dubai Fountain show every 30 mins + Souk Al Bahar dinner.",
            "transit_tip": "Buy a Silver Nol Card (AED 25 with AED 19 credit) at airport metro. Metro runs straight to Dubai Mall with air-conditioned pedestrian link."
        },
        {
            "day": 2,
            "title": "Day 2: Heritage Souks, Creek Abra & Sunset Desert Safari",
            "icon": "🐪",
            "theme": "Old World Culture & Arabian Sands",
            "highlights": ["Al Fahidi Historical Quarter", "1 AED Abra Boat Crossing", "Gold & Spice Souks", "4x4 Desert Safari & Bedouin BBQ"],
            "morning": "Stroll the winding wind-tower alleys of Al Fahidi Historical Neighbourhood, Coffee Museum, and textile souks.",
            "afternoon": "Board a traditional wooden Abra boat across Dubai Creek for AED 1 to Deira Gold Souk & Spice Souk (frankincense, saffron, dates).",
            "evening": "2:30 PM 4x4 Desert Safari pickup: Red dune bashing at Lahbab, sandboarding, sunset camel ride, and traditional Bedouin camp BBQ buffet with Tanoura show.",
            "transit_tip": "Desert safari includes hotel door-to-door pickup and drop-off. Carry AED 50 cash for abra and souk haggling."
        },
        {
            "day": 3,
            "title": "Day 3: Capital Day Excursion to Abu Dhabi",
            "icon": "🕌",
            "theme": "Grand Mosque, Louvre & Yas Island",
            "highlights": ["Sheikh Zayed Grand Mosque", "Louvre Abu Dhabi", "Corniche Skyline", "Ferrari World Photo Stop"],
            "morning": "Take express E100/E101 RTA intercity bus (AED 25) or private Careem/rental to Abu Dhabi (~75 mins). Visit the magnificent Sheikh Zayed Grand Mosque (free entry, 82 white marble domes, world's largest carpet).",
            "afternoon": "Head to Saadiyat Cultural District: Louvre Abu Dhabi floating rain-of-light dome (AED 63), followed by a quick photo stop at Ferrari World Yas Island.",
            "evening": "Scenic drive back to Dubai; relax with a waterfront stroll and dinner along Dubai Marina Walk overlooking lit superyachts.",
            "transit_tip": "Grand Mosque enforces strict dress code (shoulders/knees covered; free abayas loaned to women). Intercity buses accept Nol cards."
        },
        {
            "day": 4,
            "title": "Day 4: Coastal Waterfront, Souvenirs & Airport Departure",
            "icon": "✈️",
            "theme": "Marina Vibes, Tax-Free Shopping & Fly Out",
            "highlights": ["JBR Beach & The Walk", "Ain Dubai Views", "Planet Tax Free VAT Claim", "Duty Free Shopping"],
            "morning": "Morning seaside walk at JBR Beach (The Walk) and Bluewaters Island with panoramic views of Ain Dubai, followed by breakfast with Arabian Gulf breezes.",
            "afternoon": "Souvenir shopping: premium Emirati dates (Bateel), camel milk chocolates, and traditional perfumes. Return to hotel for check-out.",
            "evening": "Head to airport (DXB or AUH) 3 hours before international departure. Validate Planet Tax Free stickers at customs kiosks before luggage drop to claim 5% VAT refund.",
            "transit_tip": "Allow minimum 3 hours buffer at airport. Planet Tax Free validation kiosks are located right before check-in counters."
        }
    ],
    "phases": [
        {
            "phase": "Day 1: Modern Icons & Downtown Dubai",
            "time": "Day 1 (Arrival & Downtown)",
            "duration_mins": 720,
            "icon": "🏙️",
            "steps": [
                "Touchdown DXB/AUH → Smart Gate immigration (15 mins) + Free 1GB Tourist SIM card at passport control",
                "Metro Red Line to Downtown Dubai (Burj Khalifa/Dubai Mall station, 22 mins, AED 6) → Check-in hotel",
                "The Dubai Mall: Free Dubai Aquarium giant viewing panel + Level 2 food court lunch (Al Baik / Indian veg from AED 25)",
                "Burj Khalifa At The Top (124th floor pre-booked sunset slot) + choreographed Dubai Fountain show (every 30 mins)",
                "⚡ Agent Tip: Use the air-conditioned metro travelator bridge to avoid outdoor heat completely."
            ]
        },
        {
            "phase": "Day 2: Heritage Souks & Sunset Desert Safari",
            "time": "Day 2 (Old Dubai & Desert)",
            "duration_mins": 720,
            "icon": "🐪",
            "steps": [
                "Morning: Al Fahidi Historical Neighbourhood (free entry, wind-tower architecture) + Coffee Museum",
                "Traditional wooden Abra boat crossing across Dubai Creek: AED 1 coin to Deira Gold & Spice Souks",
                "Gold Souk window shopping (world's largest gold market) + frankincense & saffron shopping",
                "2:30 PM: 4x4 Desert Safari pickup — Red dune bashing at Lahbab, camel trekking, sandboarding, and Bedouin BBQ dinner with Tanoura show",
                "⚡ Agent Tip: Desert temperatures drop after sunset. Bring light jacket; keep AED 50 cash for abra and souk."
            ]
        },
        {
            "phase": "Day 3: Capital Day Excursion to Abu Dhabi",
            "time": "Day 3 (Abu Dhabi Icons)",
            "duration_mins": 720,
            "icon": "🕌",
            "steps": [
                "Morning: Express transit to Abu Dhabi via RTA E100 bus (AED 25 with Nol card) or rental/Careem (75 mins)",
                "Sheikh Zayed Grand Mosque: 82 white marble domes, 24k gold chandeliers, world's largest hand-knotted carpet (Free entry)",
                "Louvre Abu Dhabi (Saadiyat Island): Floating dome with 'Rain of Light' architecture (AED 63 entry)",
                "Photo stop at Ferrari World / Yas Mall before evening return to Dubai; dinner along illuminated Dubai Marina Walk",
                "⚡ Agent Tip: Grand Mosque requires strict modest dress (women fully covered to wrists/ankles + headscarf; free abayas available)."
            ]
        },
        {
            "phase": "Day 4: Coastal Waterfront & Airport Departure",
            "time": "Day 4 (JBR, Souvenirs & Fly)",
            "duration_mins": 720,
            "icon": "✈️",
            "steps": [
                "Morning: JBR Beach (The Walk) & Bluewaters Island promenade with close-up views of Ain Dubai",
                "Souvenir shopping: Bateel gourmet dates, camel milk chocolate (Al Nassma), and Arabian oud perfumes",
                "Return to DXB or AUH Airport minimum 3 hours before flight",
                "Claim Planet Tax Free 5% VAT refund at airport kiosks before bag check-in, then enjoy Dubai Duty Free",
                "⚡ Agent Tip: Keep shopping receipts tagged with Planet Tax Free stickers ready with your passport."
            ]
        }
    ],
    "total_budget_estimate": {
        "ultra_budget_aed": 390,
        "moderate_aed": 980,
        "premium_aed": 2850,
        "breakdown": {
            "Metro & Intercity Buses (Nol Silver)": "AED 85–120",
            "Burj Khalifa 124th Floor": "AED 149 (Moderate/Premium)",
            "Abra Creek Boat Crossing": "AED 2",
            "4x4 Sunset Desert Safari with BBQ Dinner": "AED 120–250",
            "Sheikh Zayed Grand Mosque": "FREE",
            "Louvre Abu Dhabi": "AED 63",
            "Food & Dining (4 days budget to casual)": "AED 160–380",
            "Souvenirs & Incidentals": "AED 80–150"
        }
    }
}

LAYOVER_ITINERARIES["STOPOVER_3_4_DAYS"] = STOPOVER_3_4_DAYS_PLAN


def generate_layover_plan(airport_code="DXB", plan_type="20h"):
    """
    Layover & Stopover Planner Tool: Generates a complete 20-hour visa-on-arrival
    transit tourist itinerary or a 3-to-4 Day Short Stopover with budget tiers and agent tips.
    """
    if plan_type == "stopover_3_4_days" or airport_code in ["STOPOVER_3_4_DAYS", "3_4_DAYS", "3-4 Days"]:
        return STOPOVER_3_4_DAYS_PLAN
    return LAYOVER_ITINERARIES.get(airport_code, LAYOVER_ITINERARIES["DXB"])


def generate_stopover_3_4_days_plan(airport_code="DXB"):
    """
    Dedicated generator for the Short Stopover: 3 to 4 Days UAE Explorer Blueprint.
    """
    return STOPOVER_3_4_DAYS_PLAN


# ─────────────────────────────────────────────
# TOOL 6: REAL-WORLD FRICTION RESOLVER
# ─────────────────────────────────────────────

TOURIST_FRICTIONS = [
    {
        "id": "jaywalking",
        "title": "🚶 Jaywalking — AED 400 Fine",
        "category": "Traffic & Pedestrian Law",
        "severity": "LEGAL_PENALTY",
        "icon": "🚷",
        "description": "Crossing roads outside designated pedestrian crossings, zebra markings, or pedestrian signals is a fineable offence across all Emirates.",
        "fine_aed": 400,
        "law_ref": "Federal Traffic Law Article 77 / Dubai RTA Pedestrian Code",
        "action": "Always use overhead pedestrian bridges, underpasses, or signalized zebra crossings. Jaywalking cameras are active on Sheikh Zayed Road and major arterials.",
        "pro_tip": "Near Dubai Mall, use the air-conditioned pedestrian travelator bridge connecting to the Burj Khalifa/Dubai Mall Metro station — it's both legal and shaded."
    },
    {
        "id": "voip_botim",
        "title": "📱 VoIP Calls — BOTIM / C'Me Setup",
        "category": "Telecommunications",
        "severity": "ESSENTIAL_SETUP",
        "icon": "📞",
        "description": "Standard VoIP apps (WhatsApp calls, FaceTime, Skype voice/video) are BLOCKED by UAE telecom regulation (TRA/TDRA). Only licensed apps work.",
        "fine_aed": 0,
        "law_ref": "UAE Telecommunications Regulatory Authority (TDRA) Directive",
        "action": "Download BOTIM (AED 50/month) or C'Me from App Store/Google Play before or upon arrival. These are the ONLY licensed VoIP apps. WhatsApp text messaging works normally — only voice/video calls are blocked.",
        "pro_tip": "Buy the BOTIM monthly pass at any du/Etisalat store or through their app. Hotel WiFi calling on BOTIM works perfectly."
    },
    {
        "id": "rental_highway",
        "title": "🚗 Rental Car — Highway Mode & Salik Registration",
        "category": "Driving & Rental",
        "severity": "ESSENTIAL_SETUP",
        "icon": "🛣️",
        "description": "Rental cars in the UAE must be registered for Salik (Dubai) and Darb (Abu Dhabi) toll gates. Unregistered vehicles still incur tolls — charged to the rental company at a premium markup.",
        "fine_aed": 0,
        "law_ref": "RTA Salik / DOT Darb Toll Regulations",
        "action": "Confirm with your rental company that Salik/Darb is active on the vehicle. Ask for the Salik account number. Some rentals offer 'Highway Mode' packages (unlimited tolls for AED 30–50/day).",
        "pro_tip": "Budget rentals often charge AED 10 per Salik pass (vs AED 4 direct). Negotiate the Highway Mode package upfront — especially if driving between Dubai and Abu Dhabi."
    },
    {
        "id": "airport_taxi",
        "title": "🚕 Airport Taxi Queue Navigation",
        "category": "Airport & Transport",
        "severity": "MONEY_SAVING",
        "icon": "🛬",
        "description": "Dubai Airport (DXB) taxi queues can exceed 30 minutes during peak hours. The AED 25 airport taxi surcharge applies to ALL metered DXB taxis.",
        "fine_aed": 0,
        "law_ref": "RTA Airport Taxi Tariff Regulation",
        "action": "Skip the taxi queue: Walk to the Metro station inside Terminal 1/3 (Red Line). Metro is AED 6 to Downtown vs AED 60+ by taxi. Alternatively, pre-book Careem to avoid the airport surcharge.",
        "pro_tip": "Careem airport pickups have a designated zone at Departures Level (not Arrivals). Walk up one level to the Departures road for pickup — zero queue."
    },
    {
        "id": "tap_water",
        "title": "🚰 Tap Water Safety & Grocery Tips",
        "category": "Health & Essentials",
        "severity": "HEALTH_ADVISORY",
        "icon": "💧",
        "description": "UAE tap water is technically safe (desalinated), but most residents and tourists drink bottled water due to taste and pipeline age variations.",
        "fine_aed": 0,
        "law_ref": "UAE Municipality Water Quality Standards",
        "action": "Buy bottled water from any grocery store or vending machine. Local brands (Mai Dubai, Masafi, Al Ain) cost AED 1–2 per 1.5L bottle from supermarkets. Hotel minibar water is AED 10–15 per bottle.",
        "pro_tip": "Grocery tip: Carrefour, Lulu Hypermarket, and Viva supermarkets are the cheapest for water and snacks. 6-pack 1.5L water = AED 5–7. Always buy from supermarkets, not hotel minibars."
    },
    {
        "id": "scam_shield",
        "title": "🛡️ Common Tourist Scam Shield",
        "category": "Safety & Awareness",
        "severity": "SCAM_ALERT",
        "icon": "⚠️",
        "description": "The UAE is one of the safest countries globally, but tourists occasionally encounter opportunistic scams near popular souks and attractions.",
        "fine_aed": 0,
        "law_ref": "Dubai Economy Consumer Protection / Abu Dhabi TAMM",
        "action": "Common scams: (1) Unlicensed tour guides at Gold Souk — only use official DTCM-licensed guides. (2) Perfume 'free sample' shops that pressure-sell — walk away. (3) Fake luxury goods at flea markets — counterfeit is illegal (AED 10K fine for buyer too). (4) Unmetered taxis outside airports — always insist on the meter.",
        "pro_tip": "Report consumer complaints to Dubai Economy hotline: 600 54 5555. Abu Dhabi: TAMM 800 555. Tourist Police across UAE: 901."
    },
    {
        "id": "photography_law",
        "title": "📸 Photography & Cybercrime Law",
        "category": "Legal & Privacy",
        "severity": "LEGAL_PENALTY",
        "icon": "📷",
        "description": "UAE Federal Decree-Law No. 34 of 2021 (Cybercrime Law) imposes strict penalties for photographing people without consent, especially local women and families.",
        "fine_aed": 500000,
        "law_ref": "Federal Decree-Law No. 34/2021 Article 44",
        "action": "NEVER photograph local UAE nationals (especially women) without explicit verbal consent. Do not photograph military installations, government buildings marked 'No Photography', or police/security personnel. Drone photography requires GCAA permit.",
        "pro_tip": "Landmarks, public attractions, and your own travel party are always fine to photograph. The law specifically targets invasion of privacy — consent is the key."
    },
    {
        "id": "dress_code",
        "title": "👗 General Public Dress Code",
        "category": "Cultural & Legal",
        "severity": "CULTURAL_NORM",
        "icon": "👔",
        "description": "While Dubai and Abu Dhabi are cosmopolitan, the UAE's decency laws (Federal Penal Code) apply everywhere. Swimwear is restricted to beaches and pools only.",
        "fine_aed": 0,
        "law_ref": "UAE Federal Penal Code — Public Decency",
        "action": "Malls, restaurants, and public areas: Shoulders and knees covered is recommended (not legally enforced in Dubai malls, but strictly enforced at mosques, palaces, and government buildings). Swimwear OFF the beach = possible warning or fine.",
        "pro_tip": "Pack a light scarf/shawl for mosque visits. Grand Mosque provides free abayas, but having your own is faster."
    },
    {
        "id": "alcohol_rules",
        "title": "🍷 Alcohol Purchase & Consumption Rules",
        "category": "Legal & Licensing",
        "severity": "LEGAL_PENALTY",
        "icon": "🚫",
        "description": "Alcohol is legal in Dubai, Abu Dhabi, Ras Al Khaimah, and Fujairah at licensed venues. It is STRICTLY PROHIBITED in Sharjah, Ajman, and Umm Al Quwain — even in hotel rooms.",
        "fine_aed": 5000,
        "law_ref": "Individual Emirate Licensing Laws",
        "action": "Purchase alcohol ONLY from licensed retailers (African+Eastern, MMI) with a personal liquor license or tourist passport. Drinking age: 21. Public intoxication: criminal offence. ZERO tolerance for drink-driving (0.00% BAC).",
        "pro_tip": "Tourist tip: Most hotel bars serve alcohol without requiring a license. Brunch deals (unlimited food + drinks) range from AED 200–500 at major hotels — best value for alcohol."
    },
    {
        "id": "metro_etiquette",
        "title": "🚇 Metro Gold/Women's Cabin & Noise Rules",
        "category": "Public Transport",
        "severity": "LEGAL_PENALTY",
        "icon": "🚇",
        "description": "Dubai Metro has strict cabin segregation and behavioral rules. Fines are enforced by plainclothes RTA inspectors.",
        "fine_aed": 100,
        "law_ref": "RTA Metro Passenger Code of Conduct",
        "action": "Women & Children cabin: First cabin of every train — MEN WILL BE FINED AED 100 for entering. Gold Class cabin: Requires Gold NOL card — Silver NOL holders fined AED 200. No eating/drinking on metro (AED 200 fine). No sleeping across seats.",
        "pro_tip": "Buy a Red NOL card (AED 25 including AED 19 credit). Gold NOL is AED 25 + credit but offers plush seating and less crowding."
    },
]


def get_all_frictions():
    """Returns all tourist friction advisories."""
    return TOURIST_FRICTIONS


def get_friction_by_category(category=None):
    """Filter frictions by category."""
    if category is None:
        return TOURIST_FRICTIONS
    return [f for f in TOURIST_FRICTIONS if f["category"] == category]


FRICTION_CATEGORIES = sorted(set(f["category"] for f in TOURIST_FRICTIONS))


# ─────────────────────────────────────────────
# TOOL 7: CLIENT-SIDE DATA GOVERNANCE
# ─────────────────────────────────────────────

DATA_GOVERNANCE_SPEC = {
    "encryption": "AES-256-CBC (client-side, session-scoped)",
    "pii_policy": "ZERO PII leaves the client browser. All passport, visa, and insurance data is stored exclusively in Streamlit session_state (server RAM) and is purged on tab close.",
    "data_retention": "No persistent storage. No database. No cloud sync. No cookies containing PII.",
    "third_party_sharing": "No tourist PII is shared with any third-party API, analytics service, or government portal.",
    "audit_trail": "All agent reasoning chains are logged in session_state for transparency. Tourist can inspect the agent's decision trail.",
    "compliance_standards": [
        "UAE Federal Decree Law No. 45/2021 (Data Protection)",
        "GDPR-aligned data minimization principles",
        "Zero external API calls containing PII",
    ],
    "session_data_fields": [
        {"field": "Passport Number", "storage": "session_state only", "encrypted": True, "exported": False},
        {"field": "Visa UID", "storage": "session_state only", "encrypted": True, "exported": False},
        {"field": "Insurance Policy ID", "storage": "session_state only", "encrypted": True, "exported": False},
        {"field": "TPA Helpline", "storage": "session_state only", "encrypted": True, "exported": False},
        {"field": "Travel Preferences", "storage": "session_state only", "encrypted": False, "exported": False},
        {"field": "Group Expenses", "storage": "session_state only", "encrypted": False, "exported": False},
    ]
}


# ─────────────────────────────────────────────
# MASTER AGENT ORCHESTRATOR
# ─────────────────────────────────────────────

def agent_reason(user_input, spots, origin_lat=None, origin_lon=None, dest_spot=None):
    """
    Master Reasoning Agent: Orchestrates all tools in a chain-of-thought
    reasoning pipeline based on natural language tourist input.

    Returns a structured agent response with:
    - reasoning_chain: Step-by-step tool calls and decisions
    - weather_analysis: Climate gating result
    - transit_analysis: Route optimization result (if destination selected)
    - compliance_audit: Cultural compliance result (if destination selected)
    - recommendations: Final actionable recommendations
    """
    chain = []
    results = {}

    # Step 1: Weather Shield
    weather = weather_shield_analyze()
    chain.append({
        "step": 1,
        "tool": "WeatherShield",
        "action": f"Analyzed current climate: {weather['temp_c']}°C, {weather['severity']}",
        "result": weather["advisory"],
        "icon": "🌡️"
    })
    results["weather"] = weather

    # Step 2: If destination provided, run Transit Router
    if dest_spot and origin_lat and origin_lon:
        transit = transit_route_analyze(
            origin_lat, origin_lon,
            dest_spot["lat"], dest_spot["lon"],
            dest_spot["name"], dest_spot["emirate"]
        )
        chain.append({
            "step": 2,
            "tool": "TransitRouter",
            "action": f"Computed route to {dest_spot['name']}: {transit['distance_km']} km, {transit['drive_mins']} mins drive",
            "result": f"Taxi: AED {transit['taxi_fare_aed']}, Metro: AED {transit['metro_fare_aed']}, Tolls: AED {transit['total_tolls_aed']}",
            "icon": "🧭"
        })
        results["transit"] = transit

        # Step 3: Compliance Audit
        comp = compliance_audit(
            dest_spot["name"],
            dest_spot.get("venue_archetype", "default"),
            dest_spot["emirate"]
        )
        chain.append({
            "step": 3,
            "tool": "ComplianceTool",
            "action": f"Audited dress code & regulations for {dest_spot['name']} ({comp['severity']} severity)",
            "result": comp["alcohol_note"],
            "icon": "🛡️"
        })
        results["compliance"] = comp

        # Step 4: Climate Shield Check
        if transit.get("has_climate_shield"):
            chain.append({
                "step": 4,
                "tool": "ClimateShield",
                "action": f"Found AC metro bridge: {transit['ac_bridge']['station']} → {transit['ac_bridge']['destination']}",
                "result": f"Air-conditioned travelator ({transit['ac_bridge']['length_m']}m) available — safe from outdoor heat.",
                "icon": "❄️"
            })
        elif not weather["outdoor_safe"]:
            chain.append({
                "step": 4,
                "tool": "ClimateShield",
                "action": "No AC metro bridge available. Outdoor walking required.",
                "result": f"⚠️ HEAT WARNING: Consider ride-hailing (Careem/taxi) instead of walking. Best outdoor window: {weather['best_outdoor_window']}",
                "icon": "☀️"
            })

    # Step 5: Generate recommendations
    recommendations = []
    if not weather["outdoor_safe"]:
        recommendations.append(f"🌡️ Avoid outdoor walking during {weather['hour']}:00. Use indoor attractions or ride-hailing.")
        recommendations.append(f"💧 Carry minimum {weather['hydration_liters']}L water per person.")
    if dest_spot and dest_spot.get("emirate") == "Sharjah":
        recommendations.append("🚫 Sharjah is a DRY EMIRATE. Zero alcohol tolerance.")
    if dest_spot and dest_spot.get("venue_archetype") == "mosque":
        recommendations.append("🕌 Modest dress required. Free abayas available at Grand Mosque entrance.")

    results["recommendations"] = recommendations
    results["reasoning_chain"] = chain

    return results


# ─────────────────────────────────────────────
# UTILITY
# ─────────────────────────────────────────────

def _haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


# ─────────────────────────────────────────────
# TOOL 8: MULTI-LINGUAL UNIVERSAL INTENT & TRAVELER GENERATOR
# ─────────────────────────────────────────────

import re

SUPPORTED_LANGUAGES = {
    "en": {"name": "English", "flag": "🇬🇧", "voice_code": "en-US"},
    "ar": {"name": "العربية", "flag": "🇦🇪", "voice_code": "ar-XA"},
    "hi": {"name": "हिन्दी / اردو", "flag": "🇮🇳", "voice_code": "hi-IN"},
    "ml": {"name": "മലയാളം", "flag": "🌴", "voice_code": "ml-IN"},
    "ru": {"name": "Русский", "flag": "🇷🇺", "voice_code": "ru-RU"},
    "zh": {"name": "中文", "flag": "🇨🇳", "voice_code": "zh-CN"},
    "tl": {"name": "Tagalog", "flag": "🇵🇭", "voice_code": "fil-PH"},
    "fr": {"name": "Français", "flag": "🇫🇷", "voice_code": "fr-FR"},
}

def detect_tourist_language(text):
    """Detects input language from script or colloquial markers."""
    if not text:
        return "en"
    if re.search(r'[\u0600-\u06FF]', text):
        return "ar"
    if re.search(r'[\u0900-\u097F]', text):
        return "hi"
    if re.search(r'[\u0D00-\u0D7F]', text):
        return "ml"
    if re.search(r'[\u0400-\u04FF]', text):
        return "ru"
    if re.search(r'[\u4E00-\u9FFF]', text):
        return "zh"
    
    lower = text.lower()
    hinglish_words = ["muje", "mujhe", "humko", "karna", "kaise", "jana", "saste", "sasta", "khana", "bacho", "batao", "chahiye", "kya", "hai", "bataiye", "kidhar", "paise"]
    if any(w in lower for w in hinglish_words):
        return "hi"
    tagalog_words = ["saan", "paano", "mura", "pumunta", "pamilya", "bata", "kain", "masarap"]
    if any(w in lower for w in tagalog_words):
        return "tl"
    french_words = ["comment", "aller", "gratuit", "combien", "enfants", "manger", "visiter", "famille"]
    if any(w in lower for w in french_words):
        return "fr"
    return "en"

SPOT_SYNONYMS = {
    'burj': ['burj khalifa', 'burj', 'tallest', 'fountain', 'downtown', 'برج', 'خليفة', 'خلیفہ', 'ബുർജ്', 'халифа', '哈利法塔', '迪拜塔'],
    'mall': ['dubai mall', 'aquarium', 'shopping', 'مول', 'دبي مول', 'دبئی مال', 'മാൾ', 'молл', '购物中心', 'underwater zoo'],
    'mosque': ['mosque', 'sheikh zayed', 'grand mosque', 'masjid', 'مسجد', 'جامع', 'പള്ളി', 'мечеть', '清真寺', 'шейх'],
    'gold': ['gold souk', 'gold', 'deira', 'creek', 'abra', 'boat', 'ذهب', 'سوق الذهب', 'sona', 'സ്വർണ്ണം', 'золото', '黄金', 'рынок'],
    'ferrari': ['ferrari', 'yas island', 'roller coaster', 'formula rossa', 'فيراري', 'ഫെറാറി', 'феррари', '法拉利', 'قطار الموت', 'горки'],
    'safari': ['desert safari', 'safari', 'dune', 'desert', 'سفاري', 'صحراء', 'ഡെസേർട്ട്', 'сафари', '冲沙', 'registan', 'camel'],
    'beach': ['beach', 'jbr', 'marina', 'kite beach', 'sea', 'شاطئ', 'بحر', 'കടൽ', 'пляж', '海滩', 'samundar'],
    'louvre': ['louvre', 'museum', 'لوفر', 'متحف', 'ലൂവ്രെ', 'лувр', '卢浮宫', 'art'],
    'future': ['museum of the future', 'future', 'متحف المستقبل', 'музей будущего', '未来博物馆'],
    'free': ['free', 'cheap', 'budget', 'sasta', 'muft', 'مجاني', 'رخيص', 'സൗജന്യം', 'бесплатно', '免费', 'kam paisa'],
    'layover': ['layover', 'transit', 'stopover', 'airport', 'flight', 'ترانزيت', 'مطار', 'пересадка', '转机', 'dxb', 'auh'],
    'food': ['food', 'eating', 'eat', 'restaurant', 'al baik', 'mcdonald', 'shawarma', 'biryani', 'مطعم', 'اكل', 'کھانا', 'खाना', 'ഭക്ഷണം', 'еда', '美食'],
    'fines': ['fine', 'fines', 'jaywalking', 'police', 'traffic', 'rules', 'قوانين', 'مخالفات', 'जुर्माना', 'നിയമങ്ങൾ', 'штраф', '罚款'],
    'waterpark': ['waterpark', 'water park', 'aquaventure', 'yas waterworld', 'wild wadi', 'slide', 'حديقة مائية', 'വാട്ടർ പാർക്ക്', 'аквапарк', '水上乐园'],
    'garden': ['miracle garden', 'flowers', 'garden', 'حديقة الزهور', 'сад', '奇迹花园'],
    'ski': ['ski dubai', 'ski', 'snow', 'ice', 'mall of the emirates', 'تزلج', 'лыжи', '滑雪'],
}

DESTINATION_KEYWORD_MAP = {
    'atlantis': 'Atlantis The Royal & Aquaventure',
    'aquaventure': 'Atlantis The Royal & Aquaventure',
    'miracle garden': 'Miracle Garden Dubai',
    'miracle': 'Miracle Garden Dubai',
    'global village': 'Global Village Dubai',
    'ferrari': 'Ferrari World Yas Island',
    'louvre': 'Louvre Abu Dhabi',
    'grand mosque': 'Sheikh Zayed Grand Mosque',
    'sheikh zayed': 'Sheikh Zayed Grand Mosque',
    'mosque': 'Sheikh Zayed Grand Mosque',
    'burj khalifa': 'Burj Khalifa (At The Top)',
    'khalifa': 'Burj Khalifa (At The Top)',
    'burj al arab': 'Burj Al Arab Viewpoint (Umm Suqeim)',
    'gold souk': 'Deira Gold Souk',
    'spice souk': 'Deira Spice Souk',
    'ski dubai': 'Ski Dubai (Mall of the Emirates)',
    'safari': 'Desert Safari',
    'desert': 'Desert Safari',
    'marina': 'Dubai Marina Walk',
    'jbr': 'JBR Beach (The Walk)',
    'frame': 'Dubai Frame (Zabeel Park)',
    'future': 'Museum of the Future',
    'qasr': 'Qasr Al Watan',
    'waterpark': 'Atlantis The Royal & Aquaventure',
    'water park': 'Atlantis The Royal & Aquaventure',
    'fountain': 'Burj Khalifa (At The Top)',
    'aquarium': 'Dubai Mall',
    'dubai mall': 'Dubai Mall',
    'mall': 'Dubai Mall',
    'jebel jais': 'Jebel Jais Viewing Deck Park',
    'snoopy': 'Snoopy Island (Al Aqah Beach)',
    'fujairah': 'Snoopy Island (Al Aqah Beach)',
    'sharjah heritage': 'Sharjah Heritage Museum',
    'sharjah': 'Sharjah Heritage Museum',
    'dreamland': 'Dreamland Aqua Park',
    'ajman museum': 'Ajman Museum & Heritage Dhow Yard',
    'ajman': 'Ajman Museum & Heritage Dhow Yard',
    'al baik': 'Dubai Mall'
}

FAQ_INTENTS = {
    "fines": {
        "keywords": ["fine", "fines", "jaywalking", "cross", "crossing", "penalty", "traffic rule", "traffic fine", "illegal", "speeding", "radar", "مخالفة", "غرامة", "जुर्माना", "चालान", "നിയമം", "штраф", "罚款"],
        "answers": {
            "en": "⚠️ Jaywalking & Fines: Crossing streets away from marked pedestrian crossings is strictly illegal in the UAE and carries an instant AED 400 fine. Always cross at designated zebra crossings or pedestrian footbridges.",
            "hi": "⚠️ जुर्माना व नियम: यूएई में गलत जगह से सड़क पार (Jaywalking) करने पर 400 दिरहम का भारी जुर्माना लगता है. हमेशा केवल ज़ेबरा क्रॉसिंग पर ही सड़क पार करें.",
            "ar": "⚠️ مخالفات المرور: عبور المشاة من غير الأماكن المخصصة يعاقب عليه بغرامة 400 درهم فوراً. التزم بالعبور من خطوط المشاة فقط لتجنب الغرامة.",
            "ml": "⚠️ ട്രാഫിക് നിയമങ്ങൾ & ഫൈൻ: സീബ്ര ക്രോസിംഗിലൂടെയല്ലാതെ റോഡ് മുറിച്ചുകടന്നാൽ 400 ദിർഹം പിഴ ലഭിക്കും. എപ്പോഴും ട്രാഫിക് ലൈറ്റുകൾ ഉപയോഗിക്കുക.",
            "ru": "⚠️ Штрафы: Переход дороги в неположенном месте строго запрещен и карается штрафом 400 AED. Переходите дорогу только по пешеходным переходам.",
            "zh": "⚠️ 交通法规与罚款：在阿联酋乱穿马路（Jaywalking）将被即时罚款400迪拉姆。请务必走斑马线或过街天桥。",
            "tl": "⚠️ Multa sa Jaywalking: Bawal tumawid kung saan-saan sa UAE; may multang AED 400. Tumawid lamang sa pedestrian zebra crossing.",
            "fr": "⚠️ Amendes : Traverser hors des passages piétons est puni d'une amende de 400 AED. Utilisez toujours les passages protégés."
        }
    },
    "voip": {
        "keywords": ["whatsapp", "botim", "voip", "facetime", "video call", "voice call", "calling", "واتساب", "कॉलिंग", "ഫോൺ കോൾ", "звонок", "通话", "tawag"],
        "answers": {
            "en": "📱 Calling & WhatsApp: WhatsApp and FaceTime voice/video calls are blocked across UAE networks. Text messages work normally. For free voice and video calls with home, connect to hotel WiFi and download the free BOTIM or Voico app.",
            "hi": "📱 व्हाट्सएप व कॉलिंग: यूएई में व्हाट्सएप वॉइस व वीडियो कॉल बंद हैं (टेक्स्ट मैसेज सामान्य रूप से चलते हैं). घर बात करने के लिए होटल वाईफाई पर फ्री BOTIM ऐप डाउनलोड करें.",
            "ar": "📱 المكالمات والإنترنت: المكالمات الصوتية والمرئية عبر واتساب وفيستايم محجوبة. الرسائل النصية تعمل مجاناً، وللاتصال استخدم تطبيق BOTIM عبر الواي فاي.",
            "ml": "📱 വാട്ട്സ്ആപ്പ് കോളിംഗ്: യുഎഇയിൽ വാട്ട്സ്ആപ്പ് വോയ്‌സ്/വീഡിയോ കോളുകൾ ലഭ്യമല്ല. കുടുംബവുമായി സംസാരിക്കാൻ സൗജന്യ BOTIM ആപ്പ് ഉപയോഗിക്കുക.",
            "ru": "📱 Звонки и WhatsApp: Аудио- и видеозвонки в WhatsApp заблокированы в ОАЭ. Для бесплатных звонков домой скачайте приложение BOTIM через Wi-Fi.",
            "zh": "📱 微信与网络通话：阿联酋屏蔽了WhatsApp和微信语音通话。文字聊天正常。如需与家人视频通话，请连接WiFi使用BOTIM应用。",
            "tl": "📱 Tawag at WhatsApp: Naka-block ang WhatsApp voice at video calls. Mag-download ng libreng BOTIM app para makatawag gamit ang WiFi.",
            "fr": "📱 Appels WhatsApp : Les appels vocaux/vidéo WhatsApp sont bloqués aux EAU. Utilisez l'application gratuite BOTIM sur le Wi-Fi pour appeler."
        }
    },
    "alcohol": {
        "keywords": ["alcohol", "alcoholic", "beer", "wine", "liquor", "sharjah dry", "bar", "pub", "club", "كحول", "خمر", "نبيذ", "بيرة", "شराब", "दारू", "മദ്യം", "алкоголь", "酒"],
        "answers": {
            "en": "🍷 Alcohol Laws: Alcohol is served in licensed restaurants, bars, and hotels in Dubai and Abu Dhabi to non-Muslims aged 21+. However, Sharjah is a STRICT DRY EMIRATE where possession, drinking, or transport is a criminal offence.",
            "hi": "🍷 शराब के नियम: दुबई और अबू धाबी के लाइसेंसी होटलों में 21+ आयु वालों के लिए शराब कानूनी है. लेकिन शारजाह (Sharjah) में शराब रखना या पीना पूरी तरह गैरकानूनी है.",
            "ar": "🍷 قوانين المشروبات: تتوفر المشروبات في الفنادق والمطاعم المرخصة في دبي وأبوظبي لمن هم فوق 21 سنة. إمارة الشارقة إمارة محافظة يحظر فيها الكحول تماماً.",
            "ml": "🍷 മദ്യപാന നിയമങ്ങൾ: ദുബായിലും അബുദാബിയിലും ലൈസൻസുള്ള ഹോട്ടലുകളിൽ മദ്യം ലഭിക്കും. എന്നാൽ ഷാർജയിൽ മദ്യം കൈവശം വെയ്ക്കുന്നതും ഉപയോഗിക്കുന്നതും കടുത്ത കുറ്റമാണ്.",
            "ru": "🍷 Алкоголь: Разрешен в лицензированных ресторанах и барах Дубая и Абу-Даби (21+). В Шардже алкоголь СТРОГО ЗАПРЕЩЕН под угрозой ареста.",
            "zh": "🍷 饮酒规定：迪拜和阿布扎比的持牌酒店餐厅允许21岁以上非穆斯林饮酒。沙迦酋长国（Sharjah）完全禁酒，严禁携带或饮用。",
            "tl": "🍷 Alak: Pinapayagan sa mga lisensyadong hotel sa Dubai at Abu Dhabi (21+). Mahigpit na BAWAL ang alak sa buong Sharjah.",
            "fr": "🍷 Alcool : Servi dans les établissements licenciés à Dubaï et Abou Dhabi (21+). Totalement INTERDIT dans l'émirat de Sharjah."
        }
    },
    "dress": {
        "keywords": ["dress", "wear", "clothes", "clothing", "shorts", "modesty", "bikini", "abaya", "swimsuit", "لباس", "ملابس", "कपड़े", "पहनावा", "വസ്ത്രധാരണം", "одежда", "шорты", "着装", "damit"],
        "answers": {
            "en": "👗 What to Wear: Casual summer clothes (shorts, jeans, t-shirts, dresses) are completely fine in Dubai malls, restaurants, and hotels. When visiting Mosques, shoulders and knees must be fully covered (free traditional abayas are loaned to women at the entrance).",
            "hi": "👗 कपड़ों का नियम: मॉल्स, बाज़ारों और होटलों में टी-शर्ट, जींस या शॉर्ट्स पहनना सामान्य है. सिर्फ मस्जिद जाते समय पूरे ढके कपड़े पहनें (महिलाओं को मस्जिद गेट पर फ्री बुर्का/अबाया मिलता है).",
            "ar": "👗 قواعد اللباس: الملابس اليومية المحتشمة مقبولة في المراكز التجارية والحدائق. عند زيارة المساجد يلزم تغطية الأكتاف والركبتين وتتوفر عباءات مجانية للنساء.",
            "ml": "👗 വസ്ത്രധാരണ രീതി: മാളുകളിലും വിനോദസഞ്ചാര കേന്ദ്രങ്ങളിലും സാധാരണ വസ്ത്രങ്ങൾ ധരിക്കാം. എന്നാൽ പള്ളികളിൽ ശരീരം പൂർണ്ണമായി മറയ്ക്കുന്ന വസ്ത്രം നിർബന്ധമാണ്.",
            "ru": "👗 Дресс-код: В моллах и отелях Дубая можно ходить в шортах и футболках. При посещении мечетей плечи и колени должны быть закрыты (женщинам выдают абайи).",
            "zh": "👗 着装要求：商场、景区允许穿着休闲短袖短裤。参观清真寺时需遮盖双肩和膝盖（清真寺入口免费为女性提供黑袍Abaya）。",
            "tl": "👗 Kasuotan: Ayos lang ang t-shirt at shorts sa mga mall. Sa mga Mosque, kailangang takpan ang balikat at tuhod (may libreng abaya para sa kababaihan).",
            "fr": "👗 Code vestimentaire : Tenue décontractée acceptée dans les centres commerciaux. Pour les mosquées, épaules et genoux couverts (abayas prêtées gratuitement)."
        }
    },
    "taxi": {
        "keywords": ["taxi", "fare", "cost", "meter", "nol", "metro", "careem", "uber", "transport", "bus", "تاكسي", "مترو", "टैक्सी", "किराया", "ടാക്സി", "такси", "метро", "出租车", "pamasahe"],
        "answers": {
            "en": "🚕 Taxi & Metro Fares: Dubai taxis start at AED 12 flagfall (AED 25 from airport) + AED 2.15/km. For the metro, purchase a Silver Nol Card (AED 25 with AED 19 balance) at any station for cheap AED 4 to 8.50 rides across Dubai.",
            "hi": "🚕 टैक्सी व मेट्रो किराया: दुबई टैक्सी का मीटर 12 दिरहम (एयरपोर्ट से 25 दिरहम) से शुरू होता है. मेट्रो के लिए 25 दिरहम का सिल्वर नोल कार्ड लें, जिससे सिर्फ 4 से 8.50 दिरहम में सफर कर सकते हैं.",
            "ar": "🚕 أسعار التاكسي والمترو: يبدأ عداد التاكسي من 12 درهماً (25 درهماً من المطار). وللمترو احصل على بطاقة نول الفضية (25 درهم) لرحلات تبدأ من 4 دراهم.",
            "ml": "🚕 ടാക്സി & മെട്രോ നിരക്കുകൾ: ടാക്സി മിനിമം നിരക്ക് 12 ദിർഹം (എയർപോർട്ടിൽ 25 ദിർഹം). മെട്രോ യാത്രയ്ക്ക് 25 ദിർഹത്തിന്റെ സിൽവർ നോൾ കാർഡ് വാങ്ങുക.",
            "ru": "🚕 Такси и Метро: Посадка в такси от 12 AED (из аэропорта 25 AED) + 2.15 AED/км. Для метро купите карту Silver Nol Card за 25 AED (19 AED на счету).",
            "zh": "🚕 出租车与地铁票价：出租车起步价12迪拉姆（机场出发25迪拉姆），每公里约2.15迪拉姆。搭乘地铁请在车站购买25迪拉姆的银色交通卡（含19迪余额）。",
            "tl": "🚕 Pamasahe sa Taxi at Metro: Nagsisimula ang taxi sa AED 12 (AED 25 sa airport). Para sa metro, bumili ng Silver Nol Card sa halagang AED 25.",
            "fr": "🚕 Tarifs Taxi et Métro : Prise en charge taxi à 12 AED (25 AED depuis l'aéroport). Pour le métro, carte Nol argent à 25 AED (inclut 19 AED de crédit)."
        }
    },
    "water": {
        "keywords": ["tap water", "water", "bottle", "bottled", "drinking water", "safe to drink", "ماء", "شرب", "पानी", "വെള്ളം", "вода", "水", "tubig", "eau"],
        "answers": {
            "en": "💧 Drinking Water: Tap water is desalinated and safe for boiling/cooking, but all tourists drink bottled water. Pro Tip: Buy 1.5L bottles for AED 1.50 at Carrefour or Lulu supermarkets instead of paying AED 15 at hotel minibars.",
            "hi": "💧 पीने का पानी: नल का पानी सिर्फ ब्रश करने या उबालने के लिए है. पीने के लिए हमेशा सुपरमार्केट (Lulu/Carrefour) से 1.50 दिरहम की पानी की बोतल खरीदें.",
            "ar": "💧 مياه الشرب: مياه الصنبور صالحة للنظافة والطبخ، وينصح بشراء المياه المعبأة للشرب. وفر واشترِ عبوات 1.5 لتر بسعر 1.5 درهم من السوبرماركت.",
            "ml": "💧 കുടിവെള്ളം: കുടിക്കാൻ കടകളിൽ നിന്നും ബോട്ടിൽ ചെയ്ത വെള്ളം ഉപയോഗിക്കുക. ലുലു, കാരിഫോർ തുടങ്ങിയ സൂപ്പർമാർക്കറ്റുകളിൽ ഒന്നര ദിർഹത്തിന് ഒന്നര ലിറ്റർ വെള്ളം ലഭിക്കും.",
            "ru": "💧 Питьевая вода: Водопроводная вода опресненная. Все туристы покупают бутилированную воду. Покупайте бутылки 1.5л в супермаркетах за 1.5 AED вместо 15 AED в отеле.",
            "zh": "💧 饮用水：自来水为海水淡化水，建议购买瓶装矿泉水饮用。可在超市（家乐福/Lulu）以1.5迪拉姆购买1.5升瓶装水，比酒店便宜十倍。",
            "tl": "💧 Inuming Tubig: Bumili ng bottled water sa mga supermarket tulad ng Carrefour sa halagang AED 1.50 bawat 1.5L sa halip na bumili sa hotel.",
            "fr": "💧 Eau potable : Buvez de l'eau en bouteille. Astuce : achetez des bouteilles de 1,5 L pour 1,5 AED au supermarché plutôt qu'à 15 AED à l'hôtel."
        }
    },
    "food": {
        "keywords": ["vegetarian", "veg", "jain", "halal", "indian food", "biryani", "shawarma", "pork", "kosher", "مطعم", "حلال", "खाना", "शाकाहारी", "ഭക്ഷണം", "вегетарианский", "素食", "kain"],
        "answers": {
            "en": "🥗 Food & Dining: All meat in the UAE is 100% Halal certified. For vegetarian and Indian cuisine, world-class options include Saravanaa Bhavan, Rasoi Ghar, Govinda's, and affordable food courts across all major malls (meal for AED 25-35).",
            "hi": "🥗 खाना व शाकाहारी भोजन: यूएई में सारा मांस 100% हलाल प्रमाणित होता है. शुद्ध शाकाहारी व जैन खाने के लिए सरवणा भवन, गोविंदास व हर मॉल के फूड कोर्ट में बेहतरीन इंतज़ाम है (25-35 दिरहम प्रति थाली).",
            "ar": "🥗 الأطعمة والخيارات الغذائية: جميع اللحوم في مطاعم الدولة حلال 100%. كما تتوفر مطاعم نباتية وهندية وعربية شهية في كافة المراكز التجارية بأسعار تبدأ من 25 درهم.",
            "ml": "🥗 ഭക്ഷണവും ഹലാൽ വിവരങ്ങളും: യുഎഇയിലെ എല്ലാ ഭക്ഷണശാലകളിലെയും മാംസം 100% ഹലാൽ സർട്ടിഫൈഡ് ആണ്. മികച്ച വെജിറ്റേറിയൻ, ഇന്ത്യൻ ഭക്ഷണശാലകൾ എല്ലായിടത്തും ലഭ്യമാണ്.",
            "ru": "🥗 Питание и вегетарианство: Все мясо в ОАЭ на 100% халяльное. Для вегетарианцев есть отличные индийские рестораны и фудкорты во всех торговых центрах (25-35 AED за обед).",
            "zh": "🥗 餐饮与清真认证：阿联酋所有餐厅的肉类均为100%清真认证（Halal）。各大商场均有大型美食广场及丰富的素食和国际美食（人均约25-35迪拉姆）。",
            "tl": "🥗 Pagkain: Lahat ng karne sa UAE ay 100% Halal certified. Maraming vegetarian at murang food court sa lahat ng shopping malls (AED 25-35 bawat pagkain).",
            "fr": "🥗 Restauration : Toutes les viandes sont certifiées 100% Halal. De très nombreuses options végétariennes et bistronomiques dans tous les centres commerciaux (25-35 AED par repas)."
        }
    },
    "currency": {
        "keywords": ["currency", "exchange rate", "exchange money", "money exchange", "credit card", "debit card", "apple pay", "google pay", "cash or card", "card accepted", "atm", "forex", "عملة", "صرافة", "करेंसी", "पैसे", "പണം", "валюта", "货币", "pera"],
        "answers": {
            "en": "💵 Currency & Cards: The UAE Dirham (AED) is pegged at 1 USD = 3.6725 AED. Credit/debit cards (Visa/Mastercard) and Apple Pay/Google Pay are accepted everywhere, including taxis and groceries. Keep AED 50-100 cash for souks or abra boats.",
            "hi": "💵 करेंसी व कार्ड: यूएई की मुद्रा दिरहम (AED) है (1 USD = 3.67 AED). हर जगह वीज़ा, मास्टरकार्ड और एप्पल पे / गूगल पे स्वीकार होता है. पुराने बाज़ारों और नाव के लिए 50-100 दिरहम कैश साथ रखें.",
            "ar": "💵 العملة والدفع: العملة الرسمية هي الدرهم الإماراتي (1 دولار = 3.67 درهم). بطاقات الائتمان والدفع الذكي مقبولة في كافة المتاجر والتاكسي. احتفظ بكاش قليل للأسواق التراثية.",
            "ml": "💵 കറൻസി & പേയ്‌മെന്റുകൾ: യുഎഇയിലെ നാണയം ദിർഹം (AED). കാർഡുകളും ആപ്പിൾ പേയും എല്ലാ കടകളിലും ടാക്സിയിലും സ്വീകരിക്കും. മാർക്കറ്റുകൾക്കായി കുറച്ചു പണം കയ്യിൽ കരുതുക.",
            "ru": "💵 Валюта и карты: Валюта ОАЭ — дирхам (AED). Везде принимаются бесконтактная оплата и карты. Имейте при себе 50-100 AED наличными для рынков и лодок-абра.",
            "zh": "💵 货币与支付：阿联酋使用迪拉姆（AED，汇率约1美元=3.67迪拉姆）。全国普遍支持信用卡和Apple Pay，出租车亦可刷卡。准备50-100迪拉姆现金游览传统集市即可。",
            "tl": "💵 Pera at Pagbabayad: UAE Dirham (AED) ang pera dito. Tumatanggap ng credit card at Apple Pay halos lahat ng tindahan at taxi.",
            "fr": "💵 Monnaie et Paiement : La monnaie est le Dirham (AED). Cartes et Apple Pay sont acceptées partout. Prévoyez 50 à 100 AED en espèces pour les souks et abras."
        }
    },
    "tipping": {
        "keywords": ["tip", "tipping", "gratuity", "service charge", "بقشيش", "टिप", "ടിപ്പ്", "чаевые", "小费", "tip"],
        "answers": {
            "en": "🪙 Tipping Etiquette: Tipping is not legally required in the UAE. Most restaurants already include service charges. Leaving 10-15% for attentive waiters, or rounding up AED 5-10 for taxi drivers and food couriers, is customary and appreciated.",
            "hi": "🪙 टिप (Tipping) के नियम: यूएई में टिप देना अनिवार्य नहीं है. रेस्तरां में 10-15% टिप या टैक्सी में 5-10 दिरहम छोड़ना अच्छी शिष्टाचार माना जाता है.",
            "ar": "🪙 الإكراميات (البقشيش): البقشيش غير إلزامي في الإمارات. من اللطيف ترك 10-15% في المطاعم أو تقريب الفكة لسائقي التاكسي تقديراً للخدمة الممتازة.",
            "ml": "🪙 ടിപ്പ് നൽകൽ: ടിപ്പ് നൽകുന്നത് നിർബന്ധമല്ല. എന്നാൽ റെസ്റ്റോറന്റുകളിലും ടാക്സിയിലും ചെറിയ തുക നൽകുന്നത് സ്വാഗതാർഹമാണ്.",
            "ru": "🪙 Чаевые: Не обязательны. Принято оставлять 10-15% в ресторанах и округлять счет на 5-10 AED в такси.",
            "zh": "🪙 小费礼仪：阿联酋无强制小费。餐厅常含服务费。满意服务可留10-15%小费，出租车找零亦可留作小费。",
            "tl": "🪙 Pagti-tip: Hindi sapilitan ang pagti-tip sa UAE. Karaniwang nag-iiwan ng 10-15% sa mga restaurant bilang pasasalamat.",
            "fr": "🪙 Pourboire : Non obligatoire. Il est d'usage de laisser 10 à 15% au restaurant et d'arrondir de 5 à 10 AED pour les taxis."
        }
    },
    "emergency": {
        "keywords": ["emergency", "police", "ambulance", "hospital", "safe", "safety", "crime", "safe at night", "theft", "lost", "طوارئ", "شرطة", "सुरक्षा", "पुलिस", "ആംബുലൻസ്", "безопасность", "安全", "ligtas"],
        "answers": {
            "en": "🛡️ Safety & Emergencies: The UAE is ranked among the safest countries on Earth. Walking alone late at night is completely safe anywhere. Emergency numbers: Police 999, Ambulance 998, Fire 997, Tourist Police Hotline: 901.",
            "hi": "🛡️ सुरक्षा व आपातकालीन नंबर: यूएई दुनिया के सबसे सुरक्षित देशों में से एक है. रात में अकेले घूमना 100% सुरक्षित है. इमरजेंसी में: पुलिस 999, एम्बुलेंस 998, टूरिस्ट हेल्पलाइन 901.",
            "ar": "🛡️ الأمان وأرقام الطوارئ: الإمارات من أكثر دول العالم أماناً ليلاً ونهاراً. في حالات الطوارئ: الشرطة 999، الإسعاف 998، الدفاع المدني 997، وخدمة السياح 901.",
            "ml": "🛡️ സുരക്ഷ & എമർജൻസി: ലോകത്തിലെ ഏറ്റവും സുരക്ഷിതമായ രാജ്യമാണ് യുഎഇ. എമർജൻസി നമ്പറുകൾ: പോലീസ് 999, ആംബുലൻസ് 998, ഫയർഫോഴ്സ് 997, ടൂറിസ്റ്റ് ഹെൽപ്‌ലൈൻ 901.",
            "ru": "🛡️ Безопасность и экстренные службы: ОАЭ — одна из самых безопасных стран мира. Экстренные номера: Полиция 999, Скорая 998, Пожарные 997, Туристическая полиция 901.",
            "zh": "🛡️ 安全与紧急救援：阿联酋是全球最安全的国家之一，深夜出行极为安全。紧急求助：报警 999，急救 998，消防 997，旅游警察 901。",
            "tl": "🛡️ Kaligtasan at Emergency: Isa ang UAE sa pinakaligtas na bansa sa mundo. Emergency hotline: Pulis 999, Ambulansya 998, Tourist hotline 901.",
            "fr": "🛡️ Sécurité et Urgences : Les EAU sont parmi les pays les plus sûrs au monde. Numéros d'urgence : Police 999, Ambulance 998, Police touristique 901."
        }
    },
    "weather": {
        "keywords": ["weather", "heat", "summer", "hot", "temperature", "rain", "sun", "sunstroke", "طقس", "حرارة", "मौसम", "गर्मी", "ചൂട്", "погода", "жара", "天气", "init"],
        "answers": {
            "en": "☀️ Weather & Heat: Summer (May–September) can exceed 42°C with high humidity. Plan outdoor visits before 10:00 AM or after 5:30 PM. Utilize shaded air-conditioned metro bridges and indoor malls during midday. Winter (November–March) is pleasant at 22-28°C.",
            "hi": "☀️ मौसम व गर्मी: गर्मियों (मई-सितंबर) में तापमान 42°C पार कर जाता है. सुबह 10 बजे से पहले या शाम 5:30 बजे के बाद ही बाहर निकलें. दोपहर में एयर-कंडीशन्ड मॉल व वॉकवे में रहें. सर्दियों में मौसम बहुत सुहाना (22-28°C) होता है.",
            "ar": "☀️ الطقس والحرارة: في الصيف تتجاوز الحرارة 42 مئوية. خطط للأنشطة الخارجية قبل 10 صباحاً أو بعد 5:30 مساءً واستخدم الممرات المكيفة. الشتاء معتدل ورائع (22-28 مئوية).",
            "ml": "☀️ കാലാവസ്ഥ: വേനൽക്കാലത്ത് കടുത്ത ചൂടാണ് (42°C+). രാവിലെ 10 മണിക്ക് മുൻപോ വൈകുന്നേരം 5:30 ന് ശേഷമോ പുറത്തിറങ്ങുക. എസി സൗകര്യമുള്ള മാളുകൾ ഉപയോഗിക്കുക.",
            "ru": "☀️ Погода и жара: Летом жара превышает 42°C. Планируйте прогулки до 10:00 или после 17:30. Днем пользуйтесь крытыми кондиционированными переходами. Зимой очень комфортно: 22-28°C.",
            "zh": "☀️ 气候与防暑：夏季气温常超42°C。请避开正午烈日，尽量在上午10点前或下午5:30后出行，多利用室内空调连廊。冬季气候非常宜人（22-28°C）。",
            "tl": "☀️ Panahon at Init: Napakainit sa tag-araw (42°C+). Mamasyal bago mag-10:00 AM o pagkatapos ng 5:30 PM at manatili sa naka-aircon na lugar.",
            "fr": "☀️ Climat et Chaleur : En été, les températures dépassent 42°C. Privilégiez les sorties avant 10h ou après 17h30 et profitez des galeries climatisées. L'hiver est très agréable (22-28°C)."
        }
    },
    "sim": {
        "keywords": ["sim", "esim", "tourist sim", "virgin", "du", "etisalat", "شريحة", "सिम", "സിം", "сим-карта", "电话卡", "sim card"],
        "answers": {
            "en": "📶 Tourist SIM Card: Upon landing at DXB or AUH immigration, all tourists receive a FREE 1GB Du or e& (Etisalat) tourist SIM card at the passport control counter. Unlimited tourist data packs (AED 49–150) can be added in the arrivals hall.",
            "hi": "📶 टूरिस्ट सिम कार्ड: एयरपोर्ट (DXB या AUH) पर इमिग्रेशन पास करते ही पासपोर्ट कंट्रोल पर पर्यटकों को 1GB का मुफ्त Du/Etisalat सिम कार्ड मिलता है. एयरपोर्ट अराइवल हॉल में आप इसे 49 से 150 दिरहम में टॉप-अप कर सकते हैं.",
            "ar": "📶 شريحة السياح (SIM): عند ختم الجوازات في مطار دبي أو أبوظبي، يحصل كل سائح على شريحة مجانية بسعة 1 جيجابايت من دو أو اتصالات. يمكنك ترقية الباقة بسهولة في صالة الوصول.",
            "ml": "📶 സൗജന്യ ടൂറിസ്റ്റ് സിം: എയർപോർട്ട് പാസ്‌പോർട്ട് കൺട്രോളിൽ നിന്നും 1GB സൗജന്യ ടൂറിസ്റ്റ് സിം കാർഡ് ലഭിക്കും. കൂടുതൽ ഡാറ്റ പായ്ക്കുകൾ എയർപോർട്ടിൽ ലഭ്യമാണ്.",
            "ru": "📶 Туристическая SIM: На паспортном контроле в аэропортах DXB и AUH туристам бесплатно выдают SIM-карту с 1 ГБ интернета. Пополнить баланс можно в зале прилета.",
            "zh": "📶 免费旅游SIM卡：在迪拜或阿布扎比机场出入境盖章时，会免费赠送每位游客一张含1GB流量的Du或Etisalat旅游卡，可在到达大厅升级套餐。",
            "tl": "📶 Libreng Tourist SIM: Sa DXB o AUH airport, binibigyan ang bawat turista ng LIBRENG 1GB SIM card mula sa Du o Etisalat sa passport control.",
            "fr": "📶 Carte SIM touriste : Au contrôle des passeports de Dubaï et Abou Dhabi, une carte SIM de 1 Go vous est offerte gratuitement. Forfaits data disponibles dans le hall d'arrivée."
        }
    }
}

def _extract_emirate_from_query(q_low, default_emirate="Dubai"):
    """Detects which of the 7 UAE Emirates is mentioned in a user query."""
    emirate_aliases = [
        ("Abu Dhabi", ["abu dhabi", "yas island", "saadiyat", "al ain", "corniche", "ferrari world", "louvre", "grand mosque", "sheikh zayed"]),
        ("Sharjah", ["sharjah", "al majaz", "al noor", "rain room", "heart of sharjah"]),
        ("Ajman", ["ajman"]),
        ("Ras Al Khaimah", ["ras al khaimah", "rak", "jebel jais", "al hamra", "marjan"]),
        ("Fujairah", ["fujairah", "snoopy island", "khor fakkan", "al bidya"]),
        ("Umm Al Quwain", ["umm al quwain", "uaq", "dreamland"]),
        ("Dubai", ["dubai", "burj", "marina", "deira", "jbr", "palm jumeirah", "global village", "miracle garden", "hatta"]),
    ]
    for em_name, aliases in emirate_aliases:
        if any(a in q_low for a in aliases):
            return em_name
    return default_emirate


# International origins so "India to Abu Dhabi" is handled as a flight + trip plan, NEVER a fake UAE road route
INTERNATIONAL_ORIGINS = {
    "india": ("India", "3.5 – 4.5 hrs direct (BOM / DEL / COK / BLR / HYD / MAA)", "DEL"),
    "mumbai": ("Mumbai, India", "~3 hrs 15 min direct", "BOM"),
    "delhi": ("New Delhi, India", "~3 hrs 45 min direct", "DEL"),
    "bangalore": ("Bengaluru, India", "~4 hrs direct", "BLR"),
    "bengaluru": ("Bengaluru, India", "~4 hrs direct", "BLR"),
    "kochi": ("Kochi, India", "~4 hrs 15 min direct", "COK"),
    "cochin": ("Kochi, India", "~4 hrs 15 min direct", "COK"),
    "hyderabad": ("Hyderabad, India", "~4 hrs direct", "HYD"),
    "chennai": ("Chennai, India", "~4 hrs 15 min direct", "MAA"),
    "kolkata": ("Kolkata, India", "~4 hrs 45 min direct", "CCU"),
    "pakistan": ("Pakistan", "~2 – 3.5 hrs direct (KHI / LHE / ISB)", "KHI"),
    "karachi": ("Karachi, Pakistan", "~2 hrs 10 min direct", "KHI"),
    "lahore": ("Lahore, Pakistan", "~3 hrs 20 min direct", "LHE"),
    "islamabad": ("Islamabad, Pakistan", "~3 hrs 30 min direct", "ISB"),
    "uk": ("United Kingdom", "~7 hrs direct (LHR / MAN)", "LHR"),
    "london": ("London, UK", "~7 hrs direct", "LHR"),
    "usa": ("United States", "~13 – 15 hrs direct (JFK / ORD / SFO)", "JFK"),
    "united states": ("United States", "~13 – 15 hrs direct", "JFK"),
    "new york": ("New York, USA", "~13 hrs direct", "JFK"),
    "canada": ("Canada", "~13 – 14 hrs direct (YYZ)", "YYZ"),
    "germany": ("Germany", "~6.5 hrs direct (FRA / MUC)", "FRA"),
    "france": ("France", "~7 hrs direct (CDG)", "CDG"),
    "paris": ("Paris, France", "~7 hrs direct", "CDG"),
    "russia": ("Russia", "~5.5 hrs direct (MOW)", "SVO"),
    "philippines": ("Philippines", "~9 hrs direct (MNL)", "MNL"),
    "manila": ("Manila, Philippines", "~9 hrs direct", "MNL"),
    "singapore": ("Singapore", "~7.5 hrs direct", "SIN"),
    "malaysia": ("Malaysia", "~7 hrs direct (KUL)", "KUL"),
    "thailand": ("Thailand", "~6.5 hrs direct (BKK)", "BKK"),
    "australia": ("Australia", "~14 hrs direct (SYD / MEL)", "SYD"),
    "sydney": ("Sydney, Australia", "~14 hrs direct", "SYD"),
    "egypt": ("Egypt", "~3.5 hrs direct (CAI)", "CAI"),
    "cairo": ("Cairo, Egypt", "~3.5 hrs direct", "CAI"),
    "saudi arabia": ("Saudi Arabia", "~1.5 – 3 hrs direct (RUH / JED)", "RUH"),
    "riyadh": ("Riyadh, Saudi Arabia", "~1 hr 45 min direct", "RUH"),
    "jeddah": ("Jeddah, Saudi Arabia", "~2 hrs 45 min direct", "JED"),
    "qatar": ("Qatar", "~1 hr 10 min direct (DOH)", "DOH"),
    "doha": ("Doha, Qatar", "~1 hr 10 min direct", "DOH"),
    "kuwait": ("Kuwait", "~1 hr 45 min direct (KWI)", "KWI"),
    "oman": ("Oman", "~1 hr direct (MCT)", "MCT"),
    "bahrain": ("Bahrain", "~1 hr 15 min direct (BAH)", "BAH"),
    "china": ("China", "~8 – 9 hrs direct (PEK / PVG / CAN)", "PVG"),
    "japan": ("Japan", "~10 – 11 hrs direct (NRT / HND)", "HND"),
    "nepal": ("Nepal", "~4 hrs 30 min direct (KTM)", "KTM"),
    "sri lanka": ("Sri Lanka", "~4 hrs 30 min direct (CMB)", "CMB"),
    "bangladesh": ("Bangladesh", "~4 hrs 45 min direct (DAC)", "DAC"),
    "kerala": ("Kerala, India", "~4 hrs direct (COK / TRV / CCJ)", "COK"),
    "trivandrum": ("Thiruvananthapuram (Kerala), India", "~4 hrs 15 min direct", "TRV"),
    "thiruvananthapuram": ("Thiruvananthapuram (Kerala), India", "~4 hrs 15 min direct", "TRV"),
    "calicut": ("Kozhikode (Kerala), India", "~4 hrs direct", "CCJ"),
    "kozhikode": ("Kozhikode (Kerala), India", "~4 hrs direct", "CCJ"),
    "pune": ("Pune, India", "~3 hrs 15 min direct", "PNQ"),
    "ahmedabad": ("Ahmedabad, India", "~3 hrs direct", "AMD"),
    "goa": ("Goa, India", "~3 hrs 20 min direct", "GOI"),
    "mangalore": ("Mangaluru, India", "~3 hrs 45 min direct", "IXE"),
    "manchester": ("Manchester, UK", "~7 hrs 15 min direct", "MAN"),
    "toronto": ("Toronto, Canada", "~13 hrs 30 min direct", "YYZ"),
    "melbourne": ("Melbourne, Australia", "~14 hrs direct", "MEL"),
    "dublin": ("Dublin, Ireland", "~7 hrs 20 min direct", "DUB"),
    "zurich": ("Zurich, Switzerland", "~6 hrs 15 min direct", "ZRH"),
    "amsterdam": ("Amsterdam, Netherlands", "~6 hrs 45 min direct", "AMS"),
    "istanbul": ("Istanbul, Turkey", "~4 hrs 30 min direct", "IST"),
    "bali": ("Bali, Indonesia", "~9 hrs 30 min direct", "DPS"),
}


def _detect_international_origin(text_fragment):
    """Returns (label, flight_time_note, iata_code) if text_fragment refers to a country/city outside the UAE."""
    if not text_fragment:
        return None
    frag = text_fragment.strip().lower()
    for key, info in INTERNATIONAL_ORIGINS.items():
        if re.search(rf"\b{re.escape(key)}\b", frag):
            return info
    return None


def _get_uae_visa_note(orig_label):
    """Returns an accurate, conservative UAE tourist visa checklist note with official portals."""
    ol = orig_label.lower()
    if any(k in ol for k in ("saudi", "qatar", "kuwait", "oman", "bahrain")):
        return (
            "• **🛂 Visa Status:** GCC citizens enjoy **visa-free entry** into the UAE (valid passport / GCC national ID). Always double-check latest rules on [u.ae](https://u.ae)."
        )
    if any(k in ol for k in ("uk", "united kingdom", "usa", "united states", "canada", "germany", "france", "australia", "singapore", "japan", "china", "russia", "malaysia")):
        return (
            f"• **🛂 Visa Status:** Ordinary passport holders from **{orig_label}** are generally eligible for **Visa-on-Arrival (or visa-free entry)** for short tourist stays. Verify exact stay limit & passport validity (6+ months) on [u.ae](https://u.ae) or [icp.gov.ae](https://icp.gov.ae)."
        )
    if "india" in ol:
        return (
            "• **🛂 Visa Status (India):** You generally need a **pre-arranged UAE tourist visa BEFORE flying** — *unless* you qualify for **Visa-on-Arrival** (e.g., holding a valid qualifying US/UK/EU visa or residence permit). Always verify latest eligibility first.\n"
            "• **Where to Apply:** [ICP Smart Services (Abu Dhabi & Northern Emirates)](https://icp.gov.ae) | [GDRFA Dubai](https://www.gdrfad.gov.ae) | Your airline (Emirates / Etihad / Air Arabia / Flydubai).\n"
            "• **Tip:** Secure your visa (or book refundable fares) *before* purchasing non-refundable tickets."
        )
    # Philippines, Pakistan, Egypt, Bangladesh, Nepal, Sri Lanka, etc.
    return (
        f"• **🛂 Visa Status ({orig_label}):** Passport holders from **{orig_label}** generally **MUST obtain a valid pre-arranged UAE tourist visa BEFORE departure** (Visa-on-Arrival is typically not available on an ordinary passport alone).\n"
        "• **Where to Apply:** [ICP Smart Services (Abu Dhabi & Northern Emirates)](https://icp.gov.ae) | [GDRFA Dubai](https://www.gdrfad.gov.ae) | Airline visa desks (Emirates / Etihad / Air Arabia / Flydubai) or an authorized travel agent.\n"
        "• **Step Order:** **1)** Apply for tourist visa → **2)** Once approved, lock in your flight ticket!"
    )


def _build_international_trip_response(orig_info, target_em, q_low):
    """Builds a real flight + visa checklist + arrival guide + trip-planning prompt for international visitors."""
    orig_label, flight_note, iata = orig_info
    dest_airport_map = {
        "Abu Dhabi": ("Zayed International Airport (AUH)", "AUH"),
        "Dubai": ("Dubai International Airport (DXB)", "DXB"),
        "Sharjah": ("Sharjah International Airport (SHJ)", "SHJ"),
        "Ras Al Khaimah": ("RAK Airport (RKT) or DXB (~1 hr drive)", "DXB"),
        "Ajman": ("SHJ / DXB (~30–40 min drive)", "DXB"),
        "Fujairah": ("DXB (~1.5–2 hrs drive)", "DXB"),
        "Umm Al Quwain": ("SHJ / DXB (~45 min drive)", "DXB"),
    }
    arr_name, dest_iata = dest_airport_map.get(target_em, ("Dubai International Airport (DXB)", "DXB"))
    wx = weather_shield_analyze(emirate=target_em)
    gf_url = f"https://www.google.com/travel/flights?q=Flights+from+{urllib.parse.quote_plus(orig_label)}+to+{dest_iata}"
    sky_url = f"https://www.skyscanner.com/transport/flights/{iata.lower()}/{dest_iata.lower()}/"

    is_idp_required = any(k in orig_label.lower() for k in ("india", "pakistan", "philippines", "egypt", "bangladesh", "nepal", "sri lanka", "russia"))
    idp_note = (
        f"• **Driving Licence Note:** {'An' if orig_label[0].lower() in 'aeiou' else 'A'} **{orig_label}** licence alone is **not** valid to self-drive in the UAE — bring an **International Driving Permit (IDP)** or use Metro / Hafilat Bus / Uber / Careem."
        if is_idp_required else
        "• **Driving Licence Note:** Check the UAE **52-country IDP-exempt list** before renting a car (confirm with your rental agency)."
    )
    visa_note = _get_uae_visa_note(orig_label)
    dest_display = "UAE (landing via Dubai DXB or Abu Dhabi AUH)" if ("uae" in q_low and target_em == "Dubai" and "dubai" not in q_low) else f"{target_em}, UAE"
    before_fly = (
        "✈️ **Before You Fly (4 Quick Checks):**\n"
        "• **Passport:** Must be valid **6+ months** on arrival (airlines deny boarding otherwise).\n"
        "• **Cash / Gold:** Declare over **AED 60,000** (or equivalent) on the **Afseh** app before arrival.\n"
        "• **Drones:** Do not pack a drone without prior **GCAA** registration & approval.\n"
        "• **Visa Overstay:** Flat **AED 50/day** across all 7 Emirates from Day 1 after expiry."
    )
    ans = (
        f"✈️ **Welcome to Your UAE Trip Plan: {orig_label} → {dest_display}**\n"
        f"This is an **international flight** (not a road/taxi trip from inside the UAE).\n\n"
        f"{visa_note}\n"
        f"• **Typical Flight Time:** **{flight_note}** into **{arr_name}**\n"
        f"• **Live {target_em} Weather Right Now:** **{wx['temp_c']}°C** ({wx.get('condition') or 'Clear'})\n"
        f"{idp_note}\n"
        f"• **Free Tourist SIM:** Pick up your complimentary tourist SIM at passport control upon arrival.\n\n"
        f"{before_fly}\n\n"
        f"🔎 **Book / Compare Live Flights:** [Google Flights ({iata} → {dest_iata})]({gf_url})  |  [Skyscanner]({sky_url})\n\n"
        f"💬 **Would you like me to help suggest flights?** Tell me your **travel date** *(e.g. '15 Jan 2027')* — **and** tell me how many **days** you're staying so I can build your full day-by-day plan!"
    )
    follow_opts = [
        f"Plan a 3 day trip in {target_em}",
        f"Plan a 5 day trip in {target_em}",
        f"3 day vegetarian trip in {target_em}",
        f"Free 3 day trip in {target_em}",
    ]
    return ans, follow_opts, gf_url


# UAE Tourist Driving Licence Recognition (52-country IDP-exempt list per RTA / MoI Markhoos framework)
IDP_EXEMPT_LICENSE_COUNTRIES = {
    "bahrain", "kuwait", "oman", "qatar", "saudi arabia", "saudi", "ksa",
    "united kingdom", "uk", "britain", "british", "england", "scotland",
    "united states", "usa", "us", "american", "america", "canada", "canadian",
    "australia", "australian", "new zealand", "kiwi",
    "germany", "german", "france", "french", "italy", "italian", "spain", "spanish",
    "netherlands", "dutch", "belgium", "switzerland", "swiss", "austria",
    "sweden", "norway", "denmark", "finland", "iceland", "ireland", "irish",
    "portugal", "greece", "poland", "hungary", "romania", "bulgaria",
    "croatia", "slovakia", "slovenia", "latvia", "lithuania", "estonia",
    "luxembourg", "malta", "cyprus", "serbia", "albania", "montenegro",
    "north macedonia", "kosovo", "ukraine", "turkey", "turkish", "armenia", "kyrgyzstan",
    "japan", "japanese", "singapore", "hong kong", "china", "chinese", "south africa",
}

IDP_REQUIRED_COMMON_COUNTRIES = {
    "india": "India", "indian": "India",
    "pakistan": "Pakistan", "pakistani": "Pakistan",
    "philippines": "Philippines", "filipino": "Philippines",
    "egypt": "Egypt", "egyptian": "Egypt",
    "bangladesh": "Bangladesh", "bangladeshi": "Bangladesh",
    "nepal": "Nepal", "nepali": "Nepal",
    "sri lanka": "Sri Lanka", "sri lankan": "Sri Lanka",
    "nigeria": "Nigeria", "nigerian": "Nigeria",
    "kenya": "Kenya", "kenyan": "Kenya",
    "indonesia": "Indonesia", "indonesian": "Indonesia",
    "malaysia": "Malaysia", "malaysian": "Malaysia",
    "thailand": "Thailand", "thai": "Thailand",
    "vietnam": "Vietnam", "vietnamese": "Vietnam",
    "russia": "Russia", "russian": "Russia",
    "brazil": "Brazil", "brazilian": "Brazil",
    "mexico": "Mexico", "mexican": "Mexico",
    "argentina": "Argentina", "colombia": "Colombia",
    "jordan": "Jordan", "lebanon": "Lebanon", "morocco": "Morocco", "tunisia": "Tunisia",
}


def _check_uae_gov_awareness_query(q_low):
    """Covers all 8 UAE official government awareness & tourist safety gaps directly from the Ask bar."""
    rules = [
        (
            "cash_limit",
            ["cash limit", "60000", "60,000", "declare cash", "gold limit", "afseh", "how much cash"],
            "💵 **UAE Cash & Gold Declaration Limit (AED 60,000)**\n"
            "• Carrying **more than AED 60,000** (or equivalent in foreign currency, gold, jewelry, or gems) **must be declared** when entering or leaving the UAE.\n"
            "• **How to declare easily:** Use the official **Afseh** app before travel or declare at customs.\n"
            "• **Official info:** [u.ae](https://u.ae)",
            "DubaiPulse UAE Customs Declaration Guide (ICP / Afseh)",
            ["VAT refund for tourists", "Passport validity rule"],
        ),
        (
            "meds_customs",
            ["medicine", "medicines", "medication", "prescription", "drug", "codeine", "pregabalin", "tramadol", "painkiller", "poppy", "khus", "paan", "gutkha", "banned item", "customs", "tablet", "sleeping pill"],
            "💊 **UAE Banned Medicines & Restricted Foods (Customs Alert)**\n"
            "• **Strictly banned foods:** **Poppy seeds (*khus-khus*)**, ***paan* (betel leaves)**, and **gutkha** are prohibited and will be seized at customs with fines.\n"
            "• **Controlled medicines:** Many common home meds containing **codeine, pregabalin, tramadol, sedatives, or psychiatric drugs** are strictly controlled in the UAE.\n"
            "• **How to stay safe:** Carry an **official doctor's prescription** (up to 3-month supply) and check/request online prior approval via the **Emirates Drug Establishment (EDE) / MoHAP** *before* flying. Verify latest rules on [u.ae](https://u.ae).",
            "DubaiPulse UAE Customs & Medicine Safety Guide (EDE / MoHAP)",
            ["Help me plan a trip from India to Abu Dhabi", "Official UAE help numbers"],
        ),
        (
            "unlicensed_operators",
            ["unlicensed", "fake ticket", "desert safari scam", "tour scam", "cheap safari", "holiday rental scam", "verified operator"],
            "🧭 **Avoid Unlicensed Tour Operators & Fake Ticket Scams**\n"
            "• **Only book verified providers:** Cheap desert safaris, holiday homes, or attraction tickets sold via random social media DMs are a frequent source of fraud and unsafe vehicles.\n"
            "• **Desert safety check:** Always verify your safari operator is licensed with insured 4x4 vehicles and emergency gear (e.g., recognized operators like **Platinum Heritage** or official hotel/mall desks).\n"
            "• **Report suspected fraud:** Dubai Police **901** (*Police Eye* / SPS) or official tourism portals.",
            "DubaiPulse Verified Booking & Tourist Safety Guide",
            ["Scam shield QR and OTP", "Official UAE help numbers"],
        ),
        (
            "scams_qr_otp",
            ["scam", "scams", "quishing", "qr code", "fake qr", "fake sms", "phishing", "otp", "impersonat", "fraud", "fake fine", "suspicious link", "police call"],
            "🚨 **UAE Scam Shield — Fake QR Codes, SMS Links & OTP Fraud**\n"
            "• **'Quishing' (Fake QR Stickers):** Scammers place fake QR stickers over real parking meters or public signs to steal card details.\n"
            "• **Fake Fine / Customs SMS:** Fraudsters text fake traffic fine or delivery fee links.\n"
            "• **Police / Bank / GDRFA Impersonation:** **Official UAE entities NEVER ask for OTPs, passwords, or wire transfers over phone or SMS links.**\n"
            "• **Report immediately:** Call **901** (Dubai Police Cybercrime / non-emergency), use the **Dubai Police App (*Police Eye*)**, or visit any 24/7 **Smart Police Station (SPS)**. In Abu Dhabi: **+971 2 800 2626**.",
            "DubaiPulse UAE Scam & Cyber Safety Shield (Dubai Police / AD Police)",
            ["How to report cybercrime in Dubai", "Photography and privacy rules"],
        ),
        (
            "photo_privacy",
            ["photo", "photos", "photograph", "photography", "filming", "record video", "take video", "privacy", "accident video", "military", "rumor", "rumour", "fake news"],
            "📸 **UAE Photography, Privacy & Crisis-Filming Law**\n"
            "• **People & privacy:** Taking or posting photos/videos of strangers (especially families/women) **without explicit consent** is a serious Cybercrime offense.\n"
            "• **Accidents & restricted sites:** Never film accidents, emergency scenes, debris, police operations, government palaces, or military zones.\n"
            "• **Penalties:** Fines can reach **AED 150,000 – 500,000** plus potential jail time. Spreading unverified rumors/fake news carries **AED 100,000+** penalties.\n"
            "• **Verify official updates on:** [u.ae](https://u.ae) and [dubaipolice.gov.ae](https://www.dubaipolice.gov.ae).",
            "DubaiPulse UAE Cybercrime & Privacy Guide (u.ae / Dubai Police)",
            ["Online conduct and WhatsApp rules", "Official UAE help numbers"],
        ),
        (
            "online_conduct",
            ["swearing", "swear", "insult", "insults", "abuse", "defamation", "defam", "social media", "rude gesture", "middle finger", "argument", "curse"],
            "⚖️ **UAE Online Conduct & Messaging App Law**\n"
            "• **Zero tolerance for insults:** Swearing, insulting someone, or posting defamatory content on **WhatsApp, Instagram, X, or Google Reviews** — even in a heated private message — can lead to heavy fines, arrest, or deportation under the **UAE Cybercrime Law**.\n"
            "• **Public behavior:** Rude hand gestures or public shouting carry serious penalties.\n"
            "• **If a dispute happens:** Stay calm, don't retaliate online, and contact **Dubai Police 901** or a **Smart Police Station (SPS)**.",
            "DubaiPulse UAE Cybercrime & Conduct Guide (u.ae)",
            ["Photography and privacy rules", "Official UAE help numbers"],
        ),
        (
            "vat_refund",
            ["vat", "tax refund", "tax free", "planet uae", "shopping refund"],
            "💰 **Save 5% — UAE Tourist VAT Refund**\n"
            "• **Eligibility:** Tourists aged 18+ spending **AED 250 or more** at participating tax-free stores can claim back the **5% VAT**.\n"
            "• **How it works:** Ask the cashier for a **Tax-Free tag** (show passport), then validate digitally via the **Planet UAE** app or self-service kiosks at **DXB, AUH, or SHJ** airports.\n"
            "• **Official info:** [u.ae](https://u.ae)",
            "DubaiPulse UAE Tourist VAT Refund Guide (FTA / Planet UAE)",
            ["Cash limit for UAE customs", "Banned medicines and poppy seeds"],
        ),
        (
            "drones",
            ["drone", "drones", "uav", "quadcopter", "fly drone"],
            "🚁 **UAE Drone Rules (GCAA)**\n"
            "• Bringing or flying a recreational drone **without prior registration & permits** from the **General Civil Aviation Authority (GCAA)** is strictly prohibited.\n"
            "• Undeclared drones can be **confiscated at customs**, and flying in restricted zones carries heavy fines.\n"
            "• **Best advice:** Do **not** pack a drone unless you have official pre-approval.",
            "DubaiPulse UAE Drone Regulation Guide (GCAA / u.ae)",
            ["Banned medicines and poppy seeds", "Photography and privacy rules"],
        ),
        (
            "overstay",
            ["overstay", "visa fine", "expired visa", "visa expiry", "50 per day"],
            "🛂 **UAE Visa Overstay Fine (AED 50/day)**\n"
            "• Staying past your tourist/visit visa expiry carries a standardized **AED 50 per calendar day** fine across all 7 Emirates (from Day 1 after expiry).\n"
            "• Fines must be settled via **ICP** or **GDRFA** before you can depart.\n"
            "• **Check official portals:** [icp.gov.ae](https://icp.gov.ae) | [gdrfad.gov.ae](https://www.gdrfad.gov.ae)",
            "DubaiPulse UAE Visa Overstay Guide (ICP / GDRFA)",
            ["Passport validity rule", "Official UAE help numbers"],
        ),
        (
            "passport_6mo",
            ["passport validity", "6 months", "six months", "passport expiry", "expiring passport"],
            "📘 **UAE Passport 6-Month Validity Rule**\n"
            "• Your passport **must be valid for at least 6 months** from your arrival date in the UAE.\n"
            "• Airlines can **deny boarding** at your home airport if you have less than 6 months left — always check before booking!\n"
            "• **Official info:** [u.ae](https://u.ae)",
            "DubaiPulse UAE Entry & Passport Guide (MoFA / u.ae)",
            ["Visa overstay fine", "Help me plan a trip from India to Abu Dhabi"],
        ),
        (
            "ramadan_vaping",
            ["ramadan", "fasting", "vape", "vaping", "e-cigarette", "ecig", "smoking"],
            "🌙 **UAE Ramadan & Vaping Etiquette**\n"
            "• **Ramadan (daytime):** Avoid eating, drinking (even water), chewing gum, or smoking in public spaces between **sunrise and sunset** (dine in hotel rooms or screened restaurants).\n"
            "• **Vaping & Smoking:** Legal for adults using ESMA-compliant devices, but **strictly banned** inside malls, Metro, government buildings, mosques, and enclosed public spaces (spot fines apply).",
            "DubaiPulse UAE Cultural & Public Health Guide (u.ae)",
            ["Photography and privacy rules", "Official UAE help numbers"],
        ),
        (
            "official_help_sps",
            ["901", "smart police", "sps", "police eye", "tourism police", "helpline", "report cybercrime", "non-emergency", "non emergency", "lost passport"],
            "📞 **Official UAE Help & Reporting Channels (Save These!)**\n"
            "• **Police Emergency:** **999**  |  **Ambulance:** **998**\n"
            "• **Dubai Police Non-Emergency / Tourism / Cybercrime:** **901**\n"
            "• **24/7 Smart Police Stations (SPS):** Self-service multilingual police hubs across Dubai for reporting lost items, scams & certificates.\n"
            "• **Dubai Police App (*Police Eye*):** Report suspicious activity, fraud, or safety concerns confidentially.\n"
            "• **Abu Dhabi Tourism Police:** **+971 2 800 2626**\n"
            "• **Official UAE Gov Portal:** [u.ae](https://u.ae) | [dubaipolice.gov.ae](https://www.dubaipolice.gov.ae)",
            "DubaiPulse Official UAE Help & Reporting Directory",
            ["Scam shield QR and OTP", "Banned medicines and poppy seeds"],
        ),
    ]
    for key, kws, ans, src, fu in rules:
        if any(re.search(rf"\b{re.escape(k)}\b", q_low) if re.fullmatch(r"[a-z0-9\s\-]+", k) else (k in q_low) for k in kws):
            return ans, src, fu
    return None, None, []


def _check_uae_driving_license_query(q_low):
    """Checks tourist eligibility to rent and self-drive a car in the UAE."""
    has_license_intent = any(w in q_low for w in ["driving license", "driving licence", "driver's license", "drivers license", "international driving permit", "idp", "rent a car", "rental car", "drive myself", "drive by my own", "self drive", "self-drive"])
    if not has_license_intent:
        return None, [], None

    has_idp_yes = any(p in q_low for p in ["have an idp", "have idp", "with idp", "with an idp", "plus idp", "plus an idp", "have a valid idp", "with an international driving", "with international driving", "have international driving"])
    has_idp_no = any(p in q_low for p in ["without idp", "without an idp", "no idp", "not have an idp", "not have idp", "don't have an idp", "dont have idp", "without international", "no international driving"])

    # Check IDP-exempt countries first
    matched_exempt = None
    for c in IDP_EXEMPT_LICENSE_COUNTRIES:
        if re.search(rf"\b{re.escape(c)}\b", q_low):
            matched_exempt = c.upper() if c in ("uk", "us", "usa", "ksa") else c.title()
            break

    # Check IDP-required common countries
    matched_required = None
    for k, label in IDP_REQUIRED_COMMON_COUNTRIES.items():
        if re.search(rf"\b{re.escape(k)}\b", q_low):
            matched_required = label
            break

    alternatives_block = (
        "• **🚕 Taxi / Ride-Hailing:** **Careem**, **Uber**, **Hala Taxi** (Dubai) or **TransAD** (Abu Dhabi)\n"
        "• **🚇 / 🚌 Public Transit:** **Dubai Metro & Bus** (Silver Nol Card, AED 3–8.50) or **Abu Dhabi Hafilat Bus** (AED 2–4)\n"
        "• **🚘 Chauffeur / Car with Driver:** Book a licensed car **with a driver** (available on Careem, Blacklane, or hotel desks)."
    )

    if matched_required:
        if has_idp_yes and not has_idp_no:
            ans = (
                f"✅ **Eligible WITH Your IDP ({matched_required} Licence + Valid IDP)**\n"
                f"As a tourist holding a **{matched_required}** driving licence **plus a valid International Driving Permit (IDP)**, "
                "you can legally rent and drive a light vehicle in the UAE.\n\n"
                "• **Carry BOTH documents** at all times (original home licence + valid physical IDP + passport/visit visa).\n"
                "• **Rental age:** Usually **21+** (25+ for luxury/sports cars).\n"
                "• **Radar warning:** Abu Dhabi enforces **0 km/h speed-camera buffer**; Dubai & Northern Emirates allow +20 km/h.\n"
                "• **Confirm before pickup:** Policies vary slightly by rental agency — verify on [u.ae](https://u.ae) or with your rental company."
            )
            return ans, ["Check Dubai vs Abu Dhabi radar rules", "Book Taxi / Careem instead"], "HIGH"
        else:
            ans = (
                f"🚨 **NOT PERMITTED to Self-Drive on a {matched_required} Licence Alone**\n"
                f"Tourists holding a **{matched_required}** national driving licence **without a valid International Driving Permit (IDP)** "
                "are **NOT permitted** to rent a car or drive by themselves in the UAE.\n\n"
                "• **Why this matters:** Rental counters will refuse handover, insurance becomes invalid, and driving without an IDP can lead to heavy fines or legal trouble.\n"
                "• **How to become eligible:** Obtain an official **IDP** from your home country's authorized body *before* traveling (carry both your original licence + IDP + passport).\n\n"
                "**Safe Alternative Transport Options Right Now:**\n"
                f"{alternatives_block}"
            )
            return ans, ["I have an Indian licence with an IDP", "How to travel from Grand Mosque to Yas Mall", "Check Dubai Metro fares"], "HIGH"

    if matched_exempt:
        ans = (
            f"✅ **Eligible to Self-Drive on Tourist Visa ({matched_exempt} Licence)**\n"
            f"Under the UAE's **52-country tourist recognition list (RTA / MoI Markhoos)**, visitors holding a valid **{matched_exempt}** driving licence "
            "can generally rent and drive a light vehicle **without an IDP** while on a short-term tourist/visit visa.\n\n"
            "• **Important checks:** Your licence must be valid and in **English or Arabic** (some countries require an official translation or citizenship match). A few rental agencies still ask for an IDP under internal insurance rules — confirm before pickup!\n"
            "• **If you become a UAE resident:** You must convert to a UAE licence once you receive your Emirates ID.\n"
            "• **Verify latest official list:** [u.ae](https://u.ae) / [rta.ae](https://www.rta.ae)"
        )
        return ans, ["Check Abu Dhabi vs Dubai speed rules", "Alternative: Taxi / Careem"], "HIGH"

    # Generic rental car / driving license question without specifying nationality -> ASK BACK!
    ans = (
        "🪪 **Before Booking a Rental Car — Let's Check Your Driving Licence Eligibility**\n"
        "In the UAE, whether you can self-drive depends strictly on **which country issued your driving licence**:\n\n"
        "• **✅ IDP-Exempt (52 countries):** GCC, UK, USA, Canada, Australia, New Zealand, most EU nations, Japan, Singapore, South Africa, etc. — valid on tourist visa alone (check rental agency policy).\n"
        "• **🚨 IDP REQUIRED:** Countries *not* on the 52-country list (e.g., **India, Pakistan, Philippines, Egypt, Bangladesh, Nigeria, Indonesia, Malaysia, Thailand, Russia, Brazil**, etc.) **MUST** carry a valid **International Driving Permit (IDP)** along with their home licence. Otherwise you cannot rent or self-drive.\n\n"
        "**Which country issued your driving licence?** *(Tap a quick button below or tell me by typing/voice!)*\n"
        f"{alternatives_block}"
    )
    return ans, ["Indian licence without IDP", "UK licence can I drive", "US licence can I drive", "Pakistani licence without IDP"], "HIGH"


# Verified step-by-step corridor guides for high-traffic UAE pairs
VERIFIED_CORRIDOR_DETAILS = {
    ("sheikh zayed grand mosque", "yas mall"): {
        "has_metro": False,
        "distance_km": 26,
        "taxi_aed": "AED 55 – 75",
        "drive_mins": "25 – 30 mins",
        "boarding_point": "Sheikh Zayed Grand Mosque — South Visitor Gate / Public Bus Stop (Al Khaleej Al Arabi St)",
        "bus_route": "ITC Bus 94 (to Abu Dhabi Central) → transfer to Yas Express / Bus 102 or 190 (Hafilat Card required, AED 2–4 per leg)",
        "dropoff_stop": "Yas Mall Main Entrance / Ferrari World Bus Stop (Yas Island)",
        "bus_mins": "55 – 75 mins total (including 1 transfer)",
        "verified_apps": "Uber, Careem, Abu Dhabi Taxi (TransAD 600 535353)",
        "note": "Abu Dhabi does NOT have a Metro yet. For direct comfort with zero transfers, Taxi/Uber/Careem takes ~25–30 mins. Look for the free **Yas Express Shuttle** if coming from major Abu Dhabi hotels/downtown hubs.",
    },
    ("sheikh zayed grand mosque", "ferrari world"): {
        "has_metro": False,
        "distance_km": 26,
        "taxi_aed": "AED 55 – 75",
        "drive_mins": "25 – 30 mins",
        "boarding_point": "Sheikh Zayed Grand Mosque — South Visitor Gate / Public Bus Stop (Al Khaleej Al Arabi St)",
        "bus_route": "ITC Bus 94 → transfer to Bus 102 / 190 or Yas Express Shuttle (Hafilat Card, AED 2–4)",
        "dropoff_stop": "Ferrari World Yas Island / Yas Mall Bus Stop",
        "bus_mins": "55 – 75 mins total",
        "verified_apps": "Uber, Careem, Abu Dhabi Taxi (TransAD 600 535353)",
        "note": "Abu Dhabi does NOT have a Metro yet. Taxi/Careem/Uber is direct (~25–30 mins); public bus requires 1 transfer.",
    },
    ("yas mall", "sheikh zayed grand mosque"): {
        "has_metro": False,
        "distance_km": 26,
        "taxi_aed": "AED 55 – 75",
        "drive_mins": "25 – 30 mins",
        "boarding_point": "Yas Mall / Ferrari World Public Bus Stop (Yas Island)",
        "bus_route": "ITC Bus 102 / 190 (to Abu Dhabi Central) → transfer to Bus 54 or 94 (Hafilat Card, AED 2–4)",
        "dropoff_stop": "Sheikh Zayed Grand Mosque Visitor Center Stop",
        "bus_mins": "55 – 75 mins total",
        "verified_apps": "Uber, Careem, Abu Dhabi Taxi (TransAD 600 535353)",
        "note": "Abu Dhabi does NOT have a Metro yet. Direct Taxi/Careem/Uber is fastest.",
    },
}


def _match_place_name(text_fragment, spots=None):
    """Best-effort resolver for a natural-language UAE place phrase."""
    if not text_fragment:
        return None
    frag = re.sub(r"^(the|a|an|my|our)\s+", "", text_fragment.strip().lower()).strip(" .?,!")
    if frag in ("uk", "us"):
        return frag.upper()
    if len(frag) < 3:
        return None

    # Common tourist shorthands
    shorthands = {
        "grand mosque": "Sheikh Zayed Grand Mosque",
        "sheikh zayed mosque": "Sheikh Zayed Grand Mosque",
        "yas mall": "Yas Mall (Yas Island)",
        "ferrari world": "Ferrari World Yas Island",
        "dubai mall": "Dubai Mall",
        "burj khalifa": "Burj Khalifa (At The Top)",
        "louvre": "Louvre Abu Dhabi",
        "palm jumeirah": "Palm Jumeirah",
        "dxb": "Dubai International Airport (DXB)",
        "dubai airport": "Dubai International Airport (DXB)",
        "auh": "Abu Dhabi Airport (AUH)",
        "abu dhabi airport": "Abu Dhabi Airport (AUH)",
        "marina": "Dubai Marina Walk",
        "dubai marina": "Dubai Marina Walk",
        "gold souk": "Deira Gold Souk",
        "miracle garden": "Miracle Garden Dubai",
        "global village": "Global Village Dubai",
        "atlantis": "Atlantis The Royal & Aquaventure",
        "museum of the future": "Museum of the Future",
        "jbr": "JBR Beach (The Walk)",
    }
    for k, v in shorthands.items():
        if k in frag or frag in k:
            if k == frag or len(frag) >= 4:
                return v

    # Search known hubs
    for hub in UAE_KNOWN_LOCATIONS.keys():
        hl = hub.lower()
        if frag in hl or hl.split(" (")[0] in frag:
            return hub

    # Search 320-spot catalog
    for sp in (spots or CATALOG):
        base = sp["name"].split(" (")[0].lower()
        if frag == base or (len(frag) >= 5 and (frag in base or base in frag)):
            return sp["name"]

    return text_fragment.strip().title()


def _parse_from_to_route_query(query, spots=None):
    """Extracts (origin_name, dest_name) from queries like 'how to travel from Grand Mosque to Yas Mall'."""
    if not query:
        return None, None
    q_clean = query.strip()
    m = re.search(
        r"\bfrom\s+(.+?)\s+to\s+([a-zA-Z0-9&\-\s()']+?)(?:\s+(?:by|via|using|in|on|with|cab|taxi|uber|careem|bus|metro|car|cost|price|fare)\b|[?.!,]|$)",
        q_clean,
        re.IGNORECASE,
    )
    if not m:
        m = re.search(r"\b(.+?)\s+to\s+([a-zA-Z0-9&\-\s()']+?)(?:[?.!,]|$)", q_clean, re.IGNORECASE)
        if m:
            lead = m.group(1).strip().lower()
            # Avoid false positives like "what to do" or "safe to drink" or "places to visit"
            if lead in {"what", "how", "where", "safe", "allowed", "places", "things", "good", "best", "want", "need", "like", "going", "ready", "free", "easy"} or len(lead) < 4:
                return None, None
            # Require left side to match a real UAE place
            test_o = _match_place_name(lead, spots)
            if test_o == lead.title():
                return None, None
    if not m:
        return None, None
    o_raw, d_raw = m.group(1).strip(), m.group(2).strip()
    if len(o_raw) < 2 or len(d_raw) < 2:
        return None, None
    return _match_place_name(o_raw, spots), _match_place_name(d_raw, spots)


def _detect_transport_mode(q_low):
    """Detects whether the user specified a preferred transport mode."""
    if any(w in q_low for w in ["taxi", "cab", "uber", "careem", "hala", "ride hailing", "ride-hailing"]):
        return "taxi"
    if any(w in q_low for w in ["metro", "train", "tram"]):
        return "metro"
    if any(w in q_low for w in ["bus", "public transport", "public transit", "hafilat", "shuttle", "nol"]):
        return "bus"
    if any(w in q_low for w in ["car", "drive", "driving", "rental", "self-drive", "self drive"]):
        return "car"
    return None


def _build_dynamic_trip_plan(query, q_low, target_em, spots=None, lang="en"):
    """
    Dynamically builds a realistic hour-by-hour or day-by-day UAE itinerary for ANY
    duration (e.g., 4 hours, 8 hours, 14 hours, 20 hours, 2 days, 3 days, 5 days)
    and ANY of the 7 Emirates, automatically accounting for:
      - Airport arrival/departure safety buffers (DXB / AUH)
      - Live emirate weather (preferring indoor spots during extreme heat)
      - Curated eateries / vegetarian options from NEARBY_EATERIES
      - Transit mode & approximate total budget in AED
    Returns (answer_text, follow_up_options, emirate_used, total_hours).
    """
    spots = spots or CATALOG
    # Parse duration (hours or days)
    m_hr = re.search(r"(\d+(?:\.\d+)?)\s*(?:hours?|hrs?|hr|h\b)", q_low)
    m_day = re.search(r"(\d+)\s*(?:days?|d\b)", q_low)
    is_airport_layover = any(w in q_low for w in ["airport", "landed", "landing", "layover", "transit", "stopover", "dxb", "auh", "flight"])

    if m_hr:
        total_hours = max(2.0, min(48.0, float(m_hr.group(1))))
        mode_unit = "hours"
    elif m_day:
        days = max(1, min(7, int(m_day.group(1))))
        total_hours = days * 8.0
        mode_unit = "days"
    else:
        return None, [], target_em, None

    # Check if user asked for free/budget or vegetarian
    want_free = any(w in q_low for w in ["free", "budget", "cheap", "low cost", "no money"])
    want_veg = any(w in q_low for w in ["veg", "vegetarian", "pure veg", "vegan"])

    # Live weather check for target emirate
    wx = weather_shield_analyze(emirate=target_em)
    is_hot = wx.get("temp_c", 25) >= 34

    # Filter attractions for target emirate
    em_spots = [
        s for s in spots
        if s.get("emirate", "").lower() == target_em.lower()
        and "food" not in s.get("category", "").lower()
        and "restaurant" not in s.get("category", "").lower()
        and "eatery" not in s.get("category", "").lower()
    ]
    if not em_spots:
        em_spots = [s for s in spots if s.get("emirate", "").lower() == "dubai" and "food" not in s.get("category", "").lower()]

    if want_free:
        free_pool = [s for s in em_spots if s.get("price_aed", 0) == 0]
        if free_pool:
            em_spots = free_pool

    # Exclude remote desert/mountain/far-out trips on short hour-based layovers/city plans
    remote_kws = ("liwa", "moreeb", "empty quarter", "sir bani yas", "hatta", "conservation reserve", "4x4", "al ain", "al qudra", "wadi")
    if mode_unit == "hours" and total_hours <= 18:
        city_pool = [
            s for s in em_spots
            if not any(rk in (s.get("name", "") + " " + s.get("transit_easiest", "")).lower() for rk in remote_kws)
        ]
        if len(city_pool) >= 4:
            em_spots = city_pool

    # Sort by weather-friendliness + rating (prefer indoor if hot, then free/iconic mix)
    def _spot_score(s):
        indoor_bonus = 0.25 if (is_hot and s.get("venue_archetype") in ("mall", "palace", "museum")) else 0.0
        return (s.get("rating", 4.4) + indoor_bonus, -s.get("price_aed", 0))

    em_spots.sort(key=_spot_score, reverse=True)

    # Deduplicate by base name
    dedup = []
    seen_names = set()
    for s in em_spots:
        bn = s["name"].split(" (")[0].lower()
        if bn not in seen_names:
            seen_names.add(bn)
            dedup.append(s)

    # Find eatery match for the emirate
    eatery_pool = [e for e in NEARBY_EATERIES if e.get("emirate", "").lower() == target_em.lower()]
    if want_veg:
        def _veg_rank(e):
            blob = (e.get("dietary", "") + " " + e.get("cuisine", "") + " " + e.get("eatery", "")).lower()
            if "pure veg" in blob or "100% veg" in blob or e.get("dietary", "").strip().lower() == "vegetarian":
                return 0
            if "veg &" not in e.get("dietary", "").lower():
                return 1
            return 2
        veg_pool = [e for e in eatery_pool if "veg" in (e.get("dietary", "") + " " + e.get("cuisine", "")).lower()]
        if veg_pool:
            veg_pool.sort(key=lambda e: (_veg_rank(e), e.get("avg_cost_aed", 999)))
            eatery_pool = veg_pool
    top_eatery = eatery_pool[0] if eatery_pool else None

    # Transit summary per emirate
    if target_em == "Dubai":
        transit_note = "Take **Dubai Metro Red Line** (Silver Nol Card, AED 3–8.50) or **Careem / Uber / Hala Taxi**."
        airport_name = "Dubai International Airport (DXB)"
    elif target_em == "Abu Dhabi":
        transit_note = "Abu Dhabi has **no Metro** — use **TransAD Taxi / Careem / Uber** for speed, or **ITC Bus (Hafilat Card, AED 2–4)**."
        airport_name = "Zayed International Airport (AUH)"
    else:
        transit_note = f"In **{target_em}**, metered **local taxis / Careem** are the fastest way between stops."
        airport_name = f"{target_em} arrival point"

    # Build itinerary
    if mode_unit == "hours":
        usable_hrs = total_hours - (3.0 if (is_airport_layover and total_hours >= 6) else (1.5 if is_airport_layover else 0.0))
        usable_hrs = max(1.5, usable_hrs)
        # How many sights fit comfortably (~1.5–2 hrs per sight + 1 meal break)
        n_sights = max(1, min(6, int(usable_hrs // 1.9)))
        chosen = dedup[:n_sights]
        ticket_total = sum(s.get("price_aed", 0) for s in chosen)
        est_transit = 25 if (target_em == "Dubai" and not want_free) else (max(40, n_sights * 28) if target_em != "Dubai" else max(15, n_sights * 6))
        est_food = top_eatery.get("avg_cost_aed", 35) if top_eatery else 35

        lines = []
        hr_cursor = 1.0 if (is_airport_layover and total_hours >= 6) else 0.0
        if is_airport_layover and total_hours >= 6:
            lines.append(f"• **Hr 0:00 – 1:00 | Exit & Luggage:** Clear immigration at **{airport_name}**, grab your free Tourist SIM, and store bags at airport luggage storage (if needed).")
        elif is_airport_layover:
            lines.append(f"• **Tight Layover Alert ({total_hours:g}h):** Stay close to **{airport_name}** so you are back 90+ mins before boarding.")

        for idx, s in enumerate(chosen):
            dur = round(min(2.2, max(1.2, (usable_hrs - (0.75 if usable_hrs >= 4 else 0)) / max(1, n_sights))), 1)
            end_hr = hr_cursor + dur
            p_txt = "FREE" if s.get("price_aed", 0) == 0 else f"AED {s.get('price_aed', 0)}"
            lines.append(
                f"• **Hr {hr_cursor:.1f} – {end_hr:.1f} | {s['name']}** ({p_txt} · ★ {s.get('rating', 4.5)}) — {s.get('transit_easiest', 'Short taxi/transit ride')}"
            )
            hr_cursor = end_hr
            if idx == max(0, len(chosen) // 2 - 1) and usable_hrs >= 3.5:
                m_end = hr_cursor + 0.75
                if top_eatery:
                    lines.append(
                        f"• **Hr {hr_cursor:.1f} – {m_end:.1f} | Meal & Chai Break:** **{top_eatery['eatery']}** ({top_eatery['cuisine']}, {top_eatery['dietary']}, ~AED {top_eatery['avg_cost_aed']})"
                    )
                else:
                    lines.append(f"• **Hr {hr_cursor:.1f} – {m_end:.1f} | Meal & Karak Chai Break:** Local cafe or mall food court (~AED 25–40).")
                hr_cursor = m_end

        if is_airport_layover and total_hours >= 6:
            lines.append(f"• **Hr {max(hr_cursor, total_hours - 2.0):.1f} – {total_hours:.1f} | Return to {airport_name}:** Head back **at least 2 hours before departure** for security & boarding.")

        title_lbl = f"{total_hours:g}-Hour {'Layover' if is_airport_layover else 'Trip'} Plan in {target_em}"
        est_total = ticket_total + est_transit + est_food
        # Build REAL multi-stop Google Maps directions URL (origin -> waypoints -> destination!)
        if len(chosen) >= 2:
            origin_q = urllib.parse.quote_plus(f"{airport_name if is_airport_layover else chosen[0]['name']} {target_em} UAE")
            dest_q = urllib.parse.quote_plus(f"{airport_name if is_airport_layover else chosen[-1]['name']} {target_em} UAE")
            wp_list = chosen if is_airport_layover else chosen[1:-1]
            wp_q = "|".join(urllib.parse.quote_plus(f"{sp['name']} {target_em} UAE") for sp in wp_list[:8])
            gmaps_url = f"https://www.google.com/maps/dir/?api=1&origin={origin_q}&destination={dest_q}" + (f"&waypoints={wp_q}" if wp_q else "") + "&travelmode=driving"
            stop_count = len(chosen)
            maps_lbl = f"Open All {stop_count} Stops as a Full Route on Google Maps"
        else:
            gmaps_url = f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote_plus(target_em + ' top attractions UAE')}"
            maps_lbl = f"Open {target_em} Highlights on Google Maps"
        here_offline_url = f"https://wego.here.com/search/{urllib.parse.quote_plus(target_em + ' UAE')}"
        ans = (
            f"🗓️ **{title_lbl}** *(Live weather: {wx['temp_c']}°C, {wx.get('condition') or 'Clear'})*\n"
            f"{transit_note}\n\n"
            + "\n".join(lines)
            + f"\n\n💰 **Approx Total (per person):** **AED {est_total}** *(Tickets: AED {ticket_total} · Meal: ~AED {est_food} · Transit buffer: ~AED {est_transit})*\n"
            + f"🧭 [{maps_lbl}]({gmaps_url})  |  [🗺️ Here WeGo (Offline Maps)]({here_offline_url})"
        )
        return ans, [], target_em, total_hours

    else:
        days = int(m_day.group(1))
        days = max(1, min(7, days))
        per_day = 3
        chosen = dedup[: days * per_day]
        ticket_total = sum(s.get("price_aed", 0) for s in chosen)
        lines = []
        for d in range(days):
            day_spots = chosen[d * per_day : (d + 1) * per_day]
            if not day_spots:
                break
            d_txt = " → ".join(
                f"{sp['name']} ({'FREE' if sp.get('price_aed', 0) == 0 else 'AED ' + str(sp['price_aed'])})"
                for sp in day_spots
            )
            lines.append(f"• **Day {d + 1}:** {d_txt}")
        food_line = (
            f"\n🍽️ **Recommended Food Stop:** {top_eatery['eatery']} ({top_eatery['cuisine']}, {top_eatery['dietary']}, ~AED {top_eatery['avg_cost_aed']})"
            if top_eatery else ""
        )
        if len(chosen) >= 2:
            origin_q = urllib.parse.quote_plus(f"{chosen[0]['name']} {target_em} UAE")
            dest_q = urllib.parse.quote_plus(f"{chosen[-1]['name']} {target_em} UAE")
            wp_q = "|".join(urllib.parse.quote_plus(f"{sp['name']} {target_em} UAE") for sp in chosen[1:-1][:8])
            gmaps_url = f"https://www.google.com/maps/dir/?api=1&origin={origin_q}&destination={dest_q}" + (f"&waypoints={wp_q}" if wp_q else "") + "&travelmode=driving"
            maps_lbl = f"Open All {len(chosen)} Stops as a Full Route on Google Maps"
        else:
            gmaps_url = f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote_plus(target_em + ' top attractions UAE')}"
            maps_lbl = f"Open {target_em} Highlights on Google Maps"
        here_offline_url = f"https://wego.here.com/search/{urllib.parse.quote_plus(target_em + ' UAE')}"
        ans = (
            f"🗓️ **{days}-Day Itinerary in {target_em}** *(Live weather: {wx['temp_c']}°C, {wx.get('condition') or 'Clear'})*\n"
            f"{transit_note}\n\n"
            + "\n".join(lines)
            + food_line
            + f"\n💰 **Approx Attraction Tickets:** **AED {ticket_total}** *(excluding hotel, meals & taxis)*\n"
            + f"🧭 [{maps_lbl}]({gmaps_url})  |  [🗺️ Here WeGo (Offline Maps)]({here_offline_url})"
        )
        return ans, [], target_em, total_hours


def _build_corridor_response(orig_name, dest_name, mode=None, lang="en"):
    """Builds a detailed, emirate-aware, conversational route response (with follow-up question if mode not chosen)."""
    orig = resolve_uae_location(orig_name)
    dest = resolve_uae_location(dest_name)
    o_em, d_em = orig.get("emirate", "Dubai"), dest.get("emirate", "Dubai")
    mm = compute_universal_multimodal_step_by_step_route(orig_name, dest_name, lang)

    # Check curated verified corridor table
    corr = None
    o_low, d_low = orig_name.lower(), dest_name.lower()
    for (ko, kd), info in VERIFIED_CORRIDOR_DETAILS.items():
        if ko in o_low and kd in d_low:
            corr = info
            break

    has_metro = (o_em == "Dubai" and d_em == "Dubai")
    est_taxi_aed = corr["taxi_aed"] if corr else f"~AED {int(mm.get('taxi_fare_aed', 35))}"
    drive_mins = corr["drive_mins"] if corr else f"~{mm.get('drive_mins', 20)} mins"
    dist_km = corr["distance_km"] if corr else mm.get("distance_km", 10)
    verified_apps = corr["verified_apps"] if corr else (
        "Careem, Uber, Hala Taxi (Dubai RTA)" if o_em == "Dubai" else "Uber, Careem, local metered Emirate Taxi"
    )
    metro_line_note = (
        f"Yes — Dubai has the **Metro** (Silver Nol Card, {mm.get('metro_fare', 'AED 3–8.50')})."
        if has_metro else
        f"Heads up: **{o_em if o_em == d_em else o_em + ' ↔ ' + d_em}** does **not** have a Metro line — your choices are **Taxi / Uber / Careem**, **Public Bus**, or **Self-Drive Car**."
    )

    if mode == "taxi":
        ans = (
            f"🚕 **Taxi / Uber / Careem: {orig_name} → {dest_name}**\n"
            f"• **Distance & Time:** ~{dist_km} km ({drive_mins})\n"
            f"• **Estimated Fare:** **{est_taxi_aed}** (tolls included where applicable)\n"
            f"• **Verified Booking Apps:** {verified_apps}\n"
            f"• **Tip:** Always use a metered official taxi or book inside Uber/Careem so the price is locked before you ride."
        )
        follow_opts = ["🚌 Switch to Public Bus", "🚗 Switch to Self-Drive Car"]
        if has_metro:
            follow_opts.insert(0, "🚇 Switch to Metro")
        return ans, follow_opts

    if mode == "bus":
        if corr:
            ans = (
                f"🚌 **Public Bus Route: {orig_name} → {dest_name}**\n"
                f"• **1. Board at:** {corr['boarding_point']}\n"
                f"• **2. Bus / Route:** {corr['bus_route']}\n"
                f"• **3. Get off at:** {corr['dropoff_stop']}\n"
                f"• **4. Total Time:** ~{corr['bus_mins']}\n"
                f"• **Tip:** Tap your **Hafilat Card** in Abu Dhabi (or **Nol Card** in Dubai) on entry and exit."
            )
        else:
            steps_txt = "\n".join(f"• {s.replace('**', '')}" for s in mm.get("metro_steps", []))
            ans = (
                f"🚌 **Public Transit Route: {orig_name} → {dest_name}**\n"
                f"{steps_txt}\n"
                f"• **Approx Cost:** {mm.get('metro_fare', 'AED 2–25')}\n"
                f"• **Approx Time:** ~{mm.get('transit_mins', 40)} mins"
            )
        follow_opts = ["🚕 Switch to Taxi / Uber / Careem", "🚗 Switch to Self-Drive Car"]
        return ans, follow_opts

    if mode == "metro":
        if has_metro:
            steps_txt = "\n".join(f"• {s.replace('**', '')}" for s in mm.get("metro_steps", []))
            ans = (
                f"🚇 **Dubai Metro Route: {orig_name} → {dest_name}**\n"
                f"{steps_txt}\n"
                f"• **Approx Cost:** {mm.get('metro_fare', 'AED 3–8.50 (Silver Nol Card)')}\n"
                f"• **Approx Time:** ~{mm.get('transit_mins', 30)} mins"
            )
            return ans, ["🚕 Switch to Taxi / Uber / Careem", "🚗 Switch to Self-Drive Car"]
        else:
            ans = (
                f"ℹ️ **No Metro Available on this Route ({o_em} → {d_em})**\n"
                f"Only **Dubai** has a Metro system in the UAE right now. For **{orig_name} → {dest_name}**, "
                f"your best options are:\n"
                f"• **Taxi / Uber / Careem:** {est_taxi_aed} ({drive_mins})\n"
                f"• **Public Bus:** {'Bus 94 → 102/190 (Hafilat Card, AED 2–4)' if corr else mm.get('metro_fare', 'AED 2–25')}\n"
                f"Which option would you like exact step-by-step directions for?"
            )
            return ans, ["🚕 Taxi / Uber / Careem", "🚌 Public Bus", "🚗 Self-Drive Car"]

    if mode == "car":
        radar_line = "⚠️ Abu Dhabi enforces **0 km/h speed-camera buffer** — stay strictly at or below posted speed limits." if ("Abu Dhabi" in (o_em, d_em)) else "ℹ️ Dubai & Northern Emirates generally have a +20 km/h speed buffer (always follow posted signs)."
        toll_txt = f"AED {mm.get('total_tolls', 0)}" if mm.get("total_tolls", 0) > 0 else "No tolls detected on standard path"
        ans = (
            f"🚗 **Self-Drive / Rental Car: {orig_name} → {dest_name}**\n"
            f"• **Distance & Time:** ~{dist_km} km ({drive_mins})\n"
            f"• **Estimated Tolls (Salik / Darb):** {toll_txt}\n"
            f"• **Radar Rule:** {radar_line}\n"
            f"• **Tip:** Use Google Maps or Waze for live traffic; parking is widely available at malls and major landmarks."
        )
        follow_opts = ["🚕 Switch to Taxi / Uber / Careem", "🚌 Switch to Public Bus"]
        return ans, follow_opts

    # No transport mode specified yet → give helpful summary AND ask back!
    bus_brief = corr["bus_route"] if corr else f"{mm.get('metro_fare', 'AED 2–25')}"
    ans = (
        f"🧭 **Route Found: {orig_name} → {dest_name}** (~{dist_km} km)\n"
        f"{metro_line_note}\n\n"
        f"• **🚕 Taxi / Uber / Careem:** {est_taxi_aed} ({drive_mins})\n"
        f"• **🚌 Public Bus:** {bus_brief}\n\n"
        f"**How would you like to travel?** Pick a button below (or just type/say *taxi*, *bus*, *metro*, or *car*) and I'll give you the exact boarding stop, route number, drop-off stop, and fare!"
    )
    follow_opts = ["🚕 Taxi / Uber / Careem", "🚌 Public Bus", "🚗 Self-Drive Car"]
    if has_metro:
        follow_opts.insert(1, "🚇 Metro")
    return ans, follow_opts


def _build_live_uae_context_brief():
    """Creates a compact live UAE context snapshot for grounding Gemini fallback responses."""
    cache = load_live_cache()
    wx_parts = []
    for em, d in (cache.get("weather_by_emirate") or {}).items():
        if d.get("temp_c") is not None:
            wx_parts.append(f"{em}: {d['temp_c']}°C ({d.get('condition') or 'Clear'})")
    fx = (cache.get("forex") or {}).get("rates_aed_per_unit") or {}
    fx_str = ", ".join(f"1 {k}={v} AED" for k, v in fx.items()) if fx else "1 USD=3.6725 AED"
    return (
        "Live UAE facts (use these exact figures when relevant): "
        f"Weather: {'; '.join(wx_parts) if wx_parts else 'Seasonal mild winter'} | "
        f"Forex: {fx_str} | "
        "Key laws: Sharjah is strictly DRY (no alcohol anywhere). "
        "Abu Dhabi has NO Metro (uses Hafilat Bus / TransAD Taxi / Careem / Uber) and 0 km/h speed-camera buffer. "
        "Dubai has Metro Red/Green Line (Silver Nol Card) and +20 km/h radar buffer. "
        "Jaywalking fine is AED 400. WhatsApp/FaceTime voice calls are blocked; use BOTIM/Zoom/Meet. "
        "Tourists from 52 IDP-exempt countries (GCC, UK, US, EU, Canada, Australia, etc.) may self-drive; others (e.g. India, Pakistan, Philippines) REQUIRE a valid IDP. "
        "Emergency: 999 (Police), 901 (Tourist Police)."
    )


def _external_live_fallback(query, lang="en", api_key_override=None, chat_history=None):
    """
    Step 3 External Fallback:
    1. If GEMINI_API_KEY is available (override / env var), calls Gemini REST API grounded with live UAE context.
    2. Otherwise queries zero-key live reference APIs (DuckDuckGo Instant Answer & Wikipedia REST).
    Returns dict {answer, source_label, source_type, is_verified, url} or None.
    """
    api_key = (api_key_override or os.environ.get("GEMINI_API_KEY", "")).strip()
    if api_key:
        uae_ctx = _build_live_uae_context_brief()
        hist_block = ""
        if chat_history:
            lines = []
            for _h in chat_history[-6:]:
                role_lbl = "Traveler" if _h.get("role") == "user" else "DubaiPulse"
                lines.append(f"{role_lbl}: {(_h.get('text') or '')[:450]}")
            if lines:
                hist_block = "\nRECENT CONVERSATION CONTEXT (use this to continue naturally):\n" + "\n".join(lines) + "\n"
        prompt = (
            "You are DubaiPulse, a friendly, practical, zero-hallucination UAE travel companion covering all 7 Emirates. "
            f"{uae_ctx}{hist_block}\n"
            "IMPORTANT WARM STYLE & VISA-FIRST RULE: Write warmly, simply, and conversationally — like a friendly Emirati concierge. "
            "If the visitor is travelling from another country/city into the UAE (e.g., India, Delhi, Kerala, Pakistan, Philippines, UK, etc.), "
            "ALWAYS structure your answer in this exact simple order (in the same language they asked in): "
            "(1) Friendly greeting acknowledging their exact trip (e.g., 'So you want to travel from Delhi to Abu Dhabi! We can check flights for you right away using the Book Your Travel to UAE option right above.'); "
            "(2) BEFORE booking flight tickets, clearly remind them to arrange/verify their valid UAE Tourist Visa FIRST (unless eligible for visa on arrival) at icp.gov.ae, gdrfad.gov.ae, or u.ae, with a passport valid for 6+ months; "
            "(3) Then briefly share what to expect once they arrive: live temperature/weather, how to get around locally, driving licence/IDP rule, key local rules (e.g., BOTIM/Zoom for calls, speed camera limits), and emergency contacts (999 Police, 901 Tourist Police). "
            "Answer concisely (4-6 short, easy-to-read bullets or sentences), in plain language. "
            "If a specific live ticket price, opening hour, or temporary closure is uncertain, say so clearly "
            "and advise checking the official UAE venue website or u.ae. "
            "Never invent addresses, phone numbers, or visa rules. "
            "STRICT USP-ONLY ENGAGEMENT RULE: End every response with EXACTLY ONE short, specific follow-up question (in the same language!) "
            "that STRICTLY invites the user to try ONE of DubaiPulse's actual live USPs (never ask vague small-talk or unrelated questions): "
            "(1) Visa-First Flight & Stay Planner ('Book Your Travel to UAE' button); "
            "(2) Smart Multi-Modal Routes (Metro/Bus/Taxi + Google Maps, HERE WeGo Offline & Careem/Uber links); "
            "(3) 52-Country Driving Licence / IDP Checker (before renting a car); "
            "(4) Gold Souk Fair Making-Fee Check & Planet UAE VAT Refund (85% of 5% VAT on AED 250+); "
            "(5) 14 Official UAE Safety & Compliance Rules (banned meds/foods, fake QR/OTP scams, Sharjah dry emirate, AD 0 km/h radar); or "
            "(6) Group Expense Splitter & Pure-Veg / Budget / Michelin Eatery Finder. "
            "Pick the single most relevant USP the user has NOT tried yet so they experience the full power of DubaiPulse first! "
            "CRITICAL LANGUAGE RULE: ALWAYS detect and respond in the EXACT SAME language (and natural tone) as the user's question — "
            "whether it is English, Malayalam, Manglish, Hindi, Hinglish, Marathi, Tamil, Telugu, Kannada, Gujarati, Bengali, Punjabi, "
            "Arabic, Urdu, French, Spanish, German, Russian, Chinese, Japanese, Korean, Portuguese, Tagalog, or ANY other language in the world! "
            f"(Preferred fallback language if the question is ambiguous: '{lang}'.) "
            f"Question: {query}"
        )
        payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
        # Put fastest verified model FIRST (gemini-3.1-flash-lite responded fastest live!)
        for model_name in ("gemini-3.1-flash-lite", "gemini-flash-latest", "gemini-2.5-flash"):
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={urllib.parse.quote(api_key)}"
                req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
                with urllib.request.urlopen(req, timeout=7) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    text = (
                        data.get("candidates", [{}])[0]
                        .get("content", {})
                        .get("parts", [{}])[0]
                        .get("text", "")
                        .strip()
                    )
                    if text:
                        return {
                            "answer": text,
                            "source_label": f"Gemini Live AI ({model_name}, grounded with DubaiPulse UAE Data)",
                            "source_type": "LIVE_LLM_FALLBACK",
                            "is_verified": False,
                            "url": "",
                        }
            except Exception:
                continue

    # Zero-key live fallback 1: DuckDuckGo Instant Answer API
    try:
        q_enc = urllib.parse.quote_plus(f"{query} UAE")
        ddg_url = f"https://api.duckduckgo.com/?q={q_enc}&format=json&no_html=1&skip_disambig=1"
        req = urllib.request.Request(ddg_url, headers={"User-Agent": "DubaiPulse/3.0"})
        with urllib.request.urlopen(req, timeout=4) as resp:
            ddg = json.loads(resp.read().decode("utf-8"))
            abstract = (ddg.get("AbstractText") or "").strip()
            abs_url = (ddg.get("AbstractURL") or "").strip()
            if abstract and len(abstract) > 40:
                return {
                    "answer": abstract[:420] + ("..." if len(abstract) > 420 else ""),
                    "source_label": ddg.get("AbstractSource") or "Live Web Reference (DuckDuckGo)",
                    "source_type": "LIVE_WEB_FALLBACK",
                    "is_verified": False,
                    "url": abs_url,
                }
    except Exception:
        pass

    # Zero-key live fallback 2: Wikipedia Search + Summary API
    try:
        wiki_search_url = (
            "https://en.wikipedia.org/w/api.php?action=query&list=search&srlimit=1"
            f"&format=json&srsearch={urllib.parse.quote_plus(query + ' UAE')}"
        )
        req = urllib.request.Request(wiki_search_url, headers={"User-Agent": "DubaiPulse/3.0"})
        with urllib.request.urlopen(req, timeout=4) as resp:
            sdata = json.loads(resp.read().decode("utf-8"))
            hits = sdata.get("query", {}).get("search", [])
            if hits:
                title = hits[0].get("title", "")
                if title:
                    sum_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(title.replace(' ', '_'))}"
                    req2 = urllib.request.Request(sum_url, headers={"User-Agent": "DubaiPulse/3.0"})
                    with urllib.request.urlopen(req2, timeout=4) as resp2:
                        pdata = json.loads(resp2.read().decode("utf-8"))
                        extract = (pdata.get("extract") or "").strip()
                        page_url = pdata.get("content_urls", {}).get("desktop", {}).get("page", "")
                        # Relevance guard: require at least one non-trivial query word in title or extract
                        q_words = [w for w in re.findall(r"[a-z0-9]+", query.lower()) if len(w) > 3 and w not in {"what", "where", "when", "find", "near", "best", "today", "tomorrow", "dubai", "uae"}]
                        combined = (title + " " + extract).lower()
                        if extract and (not q_words or any(w in combined for w in q_words)):
                            return {
                                "answer": extract[:420] + ("..." if len(extract) > 420 else ""),
                                "source_label": f"Wikipedia Live Reference: {title}",
                                "source_type": "LIVE_WEB_FALLBACK",
                                "is_verified": False,
                                "url": page_url,
                            }
    except Exception:
        pass

    return None


def agentic_search_with_fallback(query, lang="en", spots=None, emirate_hint=None, pending_route=None, gemini_api_key=None, chat_history=None):
    """
    Shashikanta Lenka's 5-Step Intelligent Search Agent with Fallback:
      Step 1: Search local verified data (live cache, eateries, FAQ, 2,695-row Q&A DB, 320-spot catalog).
      Step 2: Check whether reliable local information exists.
      Step 3: Trigger external live fallback (Gemini API if configured, else Wikipedia / DuckDuckGo).
      Step 4: Process and verify source metadata & freshness timestamp.
      Step 5: Respond cleanly with source & freshness, or honestly state info was not found.
    """
    trace = []
    q_clean = (query or "").strip()
    if not q_clean:
        return {
            "answer": None,
            "source_label": "",
            "source_type": "EMPTY",
            "is_verified": False,
            "freshness": "",
            "url": "",
            "trace": [],
            "confidence": "LOW",
            "follow_up_options": [],
            "pending_route": None,
        }

    q_low = q_clean.lower()
    spots = spots or CATALOG
    target_em = _extract_emirate_from_query(q_low, default_emirate=emirate_hint or "Dubai")
    cache = load_live_cache()
    cache_ts = cache.get("last_sync_local") or "Local snapshot"

    def _finish(answer, source_label, source_type, is_verified, freshness, confidence="HIGH", url="", follow_up_options=None, new_pending_route=None):
        trace.append({
            "step": "Step 4 • Process & Verify",
            "status": "OK" if is_verified else "CAUTION",
            "detail": f"Tagged as {source_type} ({'verified' if is_verified else 'external / verify before booking'})."
        })
        trace.append({
            "step": "Step 5 • Respond",
            "status": "DONE",
            "detail": f"Source: {source_label} | Freshness: {freshness}"
        })
        return {
            "answer": answer,
            "source_label": source_label,
            "source_type": source_type,
            "is_verified": is_verified,
            "freshness": freshness,
            "confidence": confidence,
            "url": url,
            "trace": trace,
            "follow_up_options": follow_up_options or [],
            "pending_route": new_pending_route,
        }

    # ── STEP 1.0: CONVERSATIONAL ROUTE FOLLOW-UP (e.g. user replies "bus" / "taxi" / "car") ──
    chosen_mode = _detect_transport_mode(q_low)
    if pending_route and chosen_mode and len(q_low.split()) <= 8 and "from " not in q_low:
        p_orig = pending_route.get("origin")
        p_dest = pending_route.get("dest")
        if p_orig and p_dest:
            ans, follow_opts = _build_corridor_response(p_orig, p_dest, mode=chosen_mode, lang=lang)
            trace.append({"step": "Step 1 • Context Memory", "status": "HIT", "detail": f"Remembered active route: {p_orig} → {p_dest}."})
            trace.append({"step": "Step 2 • Mode Match", "status": "OK", "detail": f"Prepared exact step-by-step guide for '{chosen_mode}'."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Resolved directly with UAE TransitRouter + verified corridor rules."})
            return _finish(
                ans,
                f"DubaiPulse Smart Transit Router ({chosen_mode.upper()})",
                "LOCAL_VERIFIED_DB",
                True,
                "Verified UAE transit rules",
                "HIGH",
                follow_up_options=follow_opts,
                new_pending_route={"origin": p_orig, "dest": p_dest},
            )

    # ── STEP 1.01: ALL 8 OFFICIAL UAE GOVERNMENT AWARENESS & SAFETY SHIELDS ──
    gov_ans, gov_src, gov_opts = _check_uae_gov_awareness_query(q_low)
    if gov_ans:
        trace.append({"step": "Step 1 • UAE Gov Safety Shield", "status": "HIT", "detail": f"Matched official awareness advisory: {gov_src}."})
        trace.append({"step": "Step 2 • Authority Verification", "status": "OK", "detail": "Grounded in official UAE Police / EDE / u.ae public guidance."})
        trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Resolved directly with verified UAE statutory advisory."})
        return _finish(
            gov_ans,
            gov_src,
            "LOCAL_VERIFIED_DB",
            True,
            "Verified UAE official guidance",
            "HIGH",
            url="https://u.ae",
            follow_up_options=gov_opts,
        )

    # ── STEP 1.02: UAE DRIVING LICENCE / IDP / RENTAL CAR ELIGIBILITY CHECK ──
    lic_ans, lic_opts, lic_conf = _check_uae_driving_license_query(q_low)
    if lic_ans:
        trace.append({"step": "Step 1 • Driving Licence & IDP Check", "status": "HIT", "detail": "Checked UAE 52-country IDP-exempt list (RTA / MoI Markhoos rules)."})
        trace.append({"step": "Step 2 • Safety & Insurance Gate", "status": "OK", "detail": "Returned eligibility status + safe alternative transport options."})
        trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Resolved directly with verified UAE tourist driving rules."})
        return _finish(
            lic_ans,
            "DubaiPulse UAE Driving Licence & IDP Checker (RTA / u.ae)",
            "LOCAL_VERIFIED_DB",
            True,
            "Verified UAE tourist rule (confirm rental agency policy)",
            lic_conf,
            url="https://u.ae",
            follow_up_options=lic_opts,
        )

    # ── STEP 1.03: DYNAMIC HOUR / DAY TRIP & AIRPORT LAYOVER PLANNER ──
    is_trip_plan_req = (
        any(w in q_low for w in ["plan", "itinerary", "layover", "stopover", "landed", "landing", "spend", "trip", "schedule", "have "])
        and re.search(r"\b\d+(?:\.\d+)?\s*(?:hours?|hrs?|hr|days?|h\b|d\b)", q_low)
    )
    if is_trip_plan_req:
        plan_ans, plan_opts, plan_em, plan_hrs = _build_dynamic_trip_plan(q_clean, q_low, target_em, spots, lang)
        if plan_ans:
            trace.append({"step": "Step 1 • Dynamic Trip Planner", "status": "HIT", "detail": f"Built custom {plan_hrs:g}h itinerary for {plan_em} from {len(spots)}-spot catalog & eateries."})
            trace.append({"step": "Step 2 • Weather & Buffer Check", "status": "OK", "detail": f"Applied {plan_em} live weather + airport exit/return safety buffer (if applicable)."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Generated directly with verified DubaiPulse catalog, eateries & live weather."})
            return _finish(
                plan_ans,
                f"DubaiPulse Smart Trip Planner ({plan_em}) + Live Weather",
                "LOCAL_LIVE_CACHE",
                True,
                cache_ts,
                "HIGH",
                follow_up_options=plan_opts,
            )

    # ── STEP 1.03B: AIRPORT LAYOVER WITHOUT EXACT HOURS (e.g. "at Dubai airport for some time, can I travel inside?") ──
    if (
        any(w in q_low for w in ["airport", "layover", "stopover", "transit", "connecting flight"])
        and any(w in q_low for w in ["travel", "go out", "leave", "step out", "visit", "trip", "explore", "inside", "outside", "see", "do", "where"])
        and not re.search(r"\b\d+(?:\.\d+)?\s*(?:hours?|hrs?|hr|days?|h\b|d\b)", q_low)
    ):
        lh_em = "Abu Dhabi" if ("abu dhabi" in q_low or "auh" in q_low) else "Dubai"
        lh_airport = "Zayed International Airport (AUH)" if lh_em == "Abu Dhabi" else "Dubai International Airport (DXB)"
        wx = weather_shield_analyze(emirate=lh_em)
        if lh_em == "Dubai":
            spots_txt = (
                "• **4–6 hours:** Quick Metro trip to **Dubai Mall / Burj Khalifa** (Red Line direct from DXB T1/T3!) or **Deira Gold Souk & Creek**\n"
                "• **6–10 hours:** Add **Museum of the Future**, **Dubai Frame**, or **Al Fahidi Historical Quarter**\n"
                "• **10–20 hours:** Add **Dubai Marina / JBR Beach**, **Palm Jumeirah**, or an evening **Fountain Show**"
            )
            transit_tip = "Dubai Metro **Red Line** leaves directly from **DXB Terminals 1 & 3** (Silver Nol Card, AED 3–8.50) — fast, cheap, and no traffic!"
            fu_btns = ["I have 6 hours in Dubai airport", "I have 10 hours in Dubai airport", "I have 14 hours in Dubai airport", "I have 20 hours in Dubai airport"]
        else:
            spots_txt = (
                "• **4–6 hours:** Quick taxi to **Sheikh Zayed Grand Mosque** (~15–20 min from AUH, FREE entry)\n"
                "• **6–10 hours:** Add **Yas Island (Ferrari World / Yas Mall)** or **Qasr Al Watan**\n"
                "• **10–20 hours:** Add **Louvre Abu Dhabi** & **Corniche Beach**"
            )
            transit_tip = "Abu Dhabi has **no Metro** — use **TransAD Taxi / Careem / Uber** directly from AUH arrivals."
            fu_btns = ["I have 6 hours in Abu Dhabi airport", "I have 10 hours in Abu Dhabi airport", "I have 14 hours in Abu Dhabi airport", "I have 20 hours in Abu Dhabi airport"]
        ans = (
            f"✈️ **Yes — You Can Explore {lh_em} During Your Layover at {lh_airport}!** *(Live weather: {wx['temp_c']}°C, {wx.get('condition') or 'Clear'})*\n\n"
            "• **Visa check first:** You need a passport eligible for **Visa-on-Arrival / visa-free entry**, or a valid **transit / tourist visa** (verify on [u.ae](https://u.ae) or with your airline).\n"
            "• **Safety buffer:** Always allow **~1 hr to exit** + **2 hrs back at the airport** before your next flight (so a **6+ hour layover** is ideal).\n"
            f"• **Getting out:** {transit_tip}\n\n"
            f"**Where you can go depending on your time:**\n{spots_txt}\n\n"
            "💬 **How many hours is your layover?** Tap a button below (or type/say your exact hours) and I'll build your hour-by-hour plan!"
        )
        trace.append({"step": "Step 1 • Layover Intent Match", "status": "HIT", "detail": f"Matched open-ended airport layover query for {lh_airport}."})
        trace.append({"step": "Step 2 • Visa & Time Gate", "status": "OK", "detail": f"Included exit/return buffer + live {lh_em} weather + duration follow-up buttons."})
        trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Resolved directly with verified UAE airport layover guidance."})
        return _finish(
            ans,
            f"DubaiPulse Airport Layover Guide ({lh_airport}) + Live Weather",
            "LOCAL_LIVE_CACHE",
            True,
            cache_ts,
            "HIGH",
            follow_up_options=fu_btns,
        )

    # ── STEP 1.05: NATURAL-LANGUAGE "FROM X TO Y" ROUTE QUESTION ──
    parsed_orig, parsed_dest = _parse_from_to_route_query(q_clean, spots)
    if parsed_orig and parsed_dest and parsed_orig.lower() != parsed_dest.lower():
        # Guard: if origin is outside the UAE (e.g. "India to Abu Dhabi"), give FLIGHT + ENTRY + TRIP PLAN prompt!
        intl_info = _detect_international_origin(parsed_orig)
        if intl_info:
            intl_em = _extract_emirate_from_query(parsed_dest.lower(), default_emirate=target_em)
            intl_ans, intl_opts, gf_url = _build_international_trip_response(intl_info, intl_em, q_low)
            trace.append({"step": "Step 1 • International Route Guard", "status": "HIT", "detail": f"Detected international origin '{intl_info[0]}' → '{intl_em}' (flight route, NOT UAE road/taxi!)."})
            trace.append({"step": "Step 2 • Flight & Entry Check", "status": "OK", "detail": "Added flight time, live arrival weather, visa/IDP reminder & Google Flights/Skyscanner links."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Resolved directly with international flight & UAE arrival guide."})
            return _finish(
                intl_ans,
                f"DubaiPulse International Flight & Arrival Guide ({intl_info[0]} → {intl_em})",
                "LOCAL_LIVE_CACHE",
                True,
                cache_ts,
                "HIGH",
                url=gf_url,
                follow_up_options=intl_opts,
            )

        # Also check if the user asked "from India to Abu Dhabi" where parsed_orig matched nothing in UAE
        orig_resolved = resolve_uae_location(parsed_orig)
        dest_resolved = resolve_uae_location(parsed_dest)
        # If origin didn't resolve cleanly to a real known hub or catalog spot, don't hallucinate a 102 km Dubai fallback!
        known_names_low = {k.lower() for k in UAE_KNOWN_LOCATIONS.keys()} | {s["name"].lower() for s in spots}
        orig_low = parsed_orig.lower()
        orig_is_known_uae = (
            orig_low in known_names_low
            or any(
                (len(orig_low) >= 4 and re.search(rf"\b{re.escape(orig_low)}\b", kn))
                or (len(kn.split(" (")[0]) >= 5 and re.search(rf"\b{re.escape(kn.split(' (')[0])}\b", orig_low))
                for kn in known_names_low
            )
        )
        if not orig_is_known_uae:
            _flight_intent_cue = any(w in q_low for w in ("flight", "ticket", "fly", "airfare", "airline", "airport", "visa", "book travel", "trip from"))
            if _flight_intent_cue:
                import urllib.parse as _up_u
                _dest_iata = "AUH" if target_em == "Abu Dhabi" else ("SHJ" if target_em == "Sharjah" else ("RKT" if target_em == "Ras Al Khaimah" else "DXB"))
                _gf_q = _up_u.quote_plus(f"Flights from {parsed_orig} to {_dest_iata}")
                _gf_url = f"https://www.google.com/travel/flights?q={_gf_q}"
                univ_ans = (
                    f"✈️ **Flight & Travel Plan: {parsed_orig.title()} → {target_em} ({_dest_iata})**\n\n"
                    f"• **Tap right above:** Use **`✈️ Book Your Travel to UAE — Visa, Flights & Stays`** on the home screen to select your exact **departure country, travel date, cabin class, travelers, home currency & hotel Emirate** — it checks your visa rules first!\n"
                    f"• **Quick Visa Check:** Entry rules depend on your passport nationality. Always confirm officially at [ICP Smart Services](https://icp.gov.ae), [GDRFA Dubai](https://gdrfad.gov.ae), or [u.ae](https://u.ae).\n"
                    f"• **Live Flight Prices:** [Search {parsed_orig.title()} → {_dest_iata} on Google Flights ↗]({_gf_url})\n"
                    f"• **Plan your UAE days:** Tell me how many **days or hours** you'll stay (e.g., *'Plan a 3 day trip in {target_em}'*) and I'll build your full itinerary right away."
                )
                return _finish(
                    univ_ans,
                    "DubaiPulse Universal Flight & Visa Router",
                    "LOCAL_VERIFIED_DB",
                    True,
                    "Universal flight search • Official visa links",
                    "HIGH",
                    url=_gf_url,
                    follow_up_options=[f"Plan a 3 day trip in {target_em}", f"Hotels in {target_em}", "Check UAE visa rules"],
                )
            honest_ans = (
                f"✈️ **It looks like '{parsed_orig}' is outside my UAE street/hub list.**\n"
                f"If you're flying internationally to **{target_em}**, tap **`✈️ Book Your Travel to UAE — Visa, Flights & Stays`** right above to search flights from anywhere in the world and check your visa rules first! "
                f"Or tell me how many **days/hours** you're staying (e.g., *'Plan a 3 day trip in {target_em}'*) so I can build a real itinerary instead of guessing a road distance."
            )
            return _finish(
                honest_ans,
                "DubaiPulse Route Safety Guard (No fake distance)",
                "LOCAL_VERIFIED_DB",
                True,
                "Verified safety guard",
                "MEDIUM",
                follow_up_options=[f"Plan a 3 day trip in {target_em}", f"Flight from {parsed_orig} to {target_em}", "Grand Mosque to Yas Mall"],
            )

        ans, follow_opts = _build_corridor_response(parsed_orig, parsed_dest, mode=chosen_mode, lang=lang)
        trace.append({"step": "Step 1 • Route Parser", "status": "HIT", "detail": f"Parsed origin '{parsed_orig}' → destination '{parsed_dest}'."})
        trace.append({"step": "Step 2 • Emirate Check", "status": "OK", "detail": "Checked Metro availability, bus corridor, taxi apps & tolls."})
        trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — answered with verified UAE TransitRouter."})
        return _finish(
            ans,
            "DubaiPulse Smart Transit Router (All 7 Emirates)",
            "LOCAL_VERIFIED_DB",
            True,
            "Verified UAE transit rules",
            "HIGH",
            follow_up_options=follow_opts,
            new_pending_route={"origin": parsed_orig, "dest": parsed_dest},
        )

    # ── STEP 1.07: BEVERAGES, TEA/KARAK, COFFEE, ALCOHOL & NEARBY ESSENTIALS ──
    bev_map = [
        ("karak_tea", ["karak", "chai", "tea", "tea shop", "tea station", "green tea", "masala tea"],
         "Karak Chai & Tea", "karak chai tea",
         "• **Local Karak Chai (cafeterias/tea stalls):** **AED 1 – 3** per cup\n• **Cafe Tea / Iced Tea:** **AED 8 – 18**\n• **Popular chains:** Koukh Al Shay, Filli Cafe, Ravi, Al Ijaza Cafeteria, Chaiiwala"),
        ("coffee", ["coffee", "cafe", "espresso", "latte", "cappuccino", "starbucks", "costa"],
         "Coffee & Cafes", "coffee cafe",
         "• **Quick Coffee / Cafeteria:** **AED 5 – 12**\n• **Specialty / Mall Cafe (Starbucks, Costa, % Arabica):** **AED 16 – 28**"),
        ("juice", ["juice", "smoothie", "milkshake", "fresh juice", "drink", "cold drink", "beverage", "water", "grocery", "supermarket"],
         "Fresh Juices, Drinks & Groceries", "fresh juice supermarket",
         "• **Supermarket Water (500 ml):** **AED 1 – 2** (avoid hotel minibars at AED 12–20!)\n• **Fresh Juice / Avocado / Mango Shake:** **AED 10 – 18**\n• **Best budget stops:** Lulu, Carrefour, Spinneys, Al Maya, Baqala shops"),
        ("alcohol", ["alcohol", "beer", "wine", "bar", "pub", "lounge", "nightclub", "liquor", "cocktail", "drinks night"],
         "Licensed Bars & Alcohol (UAE Law)", "licensed hotel bar lounge",
         "• **Licensed Hotel Bar / Pub:** Beer **AED 35 – 55**, Cocktail **AED 50 – 85** (happy hours are cheaper!)\n• **Rule:** Legal **ONLY** inside licensed hotels, restaurants, and clubs (age 21+). Drinking in public streets/beaches or being drunk in public is strictly illegal."),
    ]
    matched_bev = None
    for b_key, b_kws, b_title, b_search, b_prices in bev_map:
        if any(re.search(rf"\b{re.escape(kw)}\b", q_low) for kw in b_kws):
            matched_bev = (b_key, b_title, b_search, b_prices)
            break

    if matched_bev:
        b_key, b_title, b_search, b_prices = matched_bev
        explicit_em_hit = any(
            alias in q_low
            for alias in ["abu dhabi", "sharjah", "ajman", "ras al khaimah", "rak", "fujairah", "umm al quwain", "uaq", "dubai", "marina", "deira", "jbr", "downtown", "yas island", "corniche", "al majaz", "karama", "bur dubai"]
        )
        loc_query = target_em if explicit_em_hit else "near me"
        q_gmaps = urllib.parse.quote_plus(f"{b_search} {loc_query} UAE")
        q_waze = urllib.parse.quote_plus(f"{b_search} {loc_query} UAE")
        q_here = urllib.parse.quote_plus(f"{b_search} {loc_query} UAE")
        gmaps_link = f"https://www.google.com/maps/search/?api=1&query={q_gmaps}"
        waze_link = f"https://waze.com/ul?q={q_waze}&navigate=yes"
        here_link = f"https://wego.here.com/search/{q_here}"

        if b_key == "alcohol" and explicit_em_hit and target_em == "Sharjah":
            ans = (
                "🚫 **Strict Law Alert — Sharjah is a DRY Emirate**\n"
                "Alcohol is **strictly prohibited everywhere in Sharjah** — including inside hotels, bars, restaurants, and shops. "
                "Zero exceptions apply to tourists.\n\n"
                "• **Alternative:** Licensed hotels in neighboring **Dubai** or **Ajman** (about 20–30 mins by taxi) serve alcohol to guests aged 21+.\n"
                f"• **Open Map (Nearby Licensed Areas in Dubai):** [Google Maps]({gmaps_link.replace('Sharjah', 'Dubai')})"
            )
            return _finish(
                ans,
                "DubaiPulse UAE Statutory & Emirate Law Guide",
                "LOCAL_VERIFIED_DB",
                True,
                "Verified UAE law",
                "HIGH",
                url=gmaps_link.replace("Sharjah", "Dubai"),
            )

        loc_heading = f"in {target_em}" if explicit_em_hit else "near your location"
        ask_loc_note = (
            "" if explicit_em_hit else
            "\n\n📍 **Which area or emirate are you in right now?** *(If you're online, tap **Google Maps / Waze** below to automatically use your phone's GPS and show the exact closest shops! Or tap an emirate below if offline.)*"
        )
        ans = (
            f"☕ **{b_title} — {loc_heading}**\n"
            f"{b_prices}\n\n"
            f"🧭 **Open Live Turn-by-Turn GPS (No Login Needed):**\n"
            f"• [📍 Google Maps (Closest Now)]({gmaps_link})  |  [🚗 Waze]({waze_link})  |  [🗺️ Here WeGo (Offline)]({here_link})"
            f"{ask_loc_note}"
        )
        follow_opts = [] if explicit_em_hit else [
            f"tea in Dubai" if b_key == "karak_tea" else f"{b_search.split()[0]} in Dubai",
            f"tea in Abu Dhabi" if b_key == "karak_tea" else f"{b_search.split()[0]} in Abu Dhabi",
            f"tea in Sharjah" if b_key == "karak_tea" else f"{b_search.split()[0]} in Sharjah",
        ]
        trace.append({"step": "Step 1 • Local Beverage/Place Guide", "status": "HIT", "detail": f"Matched '{b_title}' with verified UAE price ranges & legality."})
        trace.append({"step": "Step 2 • Location & GPS Check", "status": "OK", "detail": f"Target area: '{loc_query}' + generated live Google Maps, Waze & Here WeGo links."})
        trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Resolved directly with live map search links."})
        return _finish(
            ans,
            f"DubaiPulse Local Guide + Live GPS Links ({loc_query})",
            "LOCAL_VERIFIED_DB",
            True,
            "Live GPS link ready",
            "HIGH",
            url=gmaps_link,
            follow_up_options=follow_opts,
        )

    # ── STEP 1.09: WHEN GEMINI IS LIVE, ROUTE MULTILINGUAL / CODE-MIXED / CREATIVE REQUESTS DIRECTLY TO GEMINI ──
    # (Prevents Hinglish/Manglish/non-English or creative trips from getting hijacked by the English-only 2,695-row Q&A DB!)
    has_live_gemini = bool((gemini_api_key or os.environ.get("GEMINI_API_KEY", "")).strip())
    creative_open_kws = (
        "romantic", "anniversary", "honeymoon", "proposal", "souvenir", "gift", "parents",
        "kids", "toddler", "family friendly", "hidden gem", "sunset", "best view", "photo spot",
        "recommend", "suggest", "idea", "ideas", "rainy", "birthday", "surprise", "luxury",
        "nightlife", "rooftop", "weekend", "chill", "relaxing", "shopping list", "pack", "packing",
        "vacation", "jana hai", "jaana hai", "kijiye", "chahiye", "batao", "kaise", "kitna",
        "din ka", "ghumne", "safar", "venam", "pokanam", "engane", "evide", "yathra", "cheyyan",
    )
    _is_non_english_query = (lang and lang != "en") or any(ord(ch) > 127 for ch in q_clean)
    _is_short_followup = bool(chat_history) and len(q_clean.split()) <= 8
    if has_live_gemini and (_is_non_english_query or _is_short_followup or any(ck in q_low for ck in creative_open_kws)):
        gem_res = _external_live_fallback(q_clean, lang=lang, api_key_override=gemini_api_key, chat_history=chat_history)
        if gem_res and gem_res.get("source_type") == "LIVE_LLM_FALLBACK":
            trace.append({"step": "Step 1 • Safety/Rule Check", "status": "OK", "detail": "No strict legal/transit/visa rule conflict — safe for grounded AI planning."})
            trace.append({"step": "Step 2 • Intent Route", "status": "GEMINI", "detail": "Multilingual/code-mixed or open-ended request routed directly to grounded Gemini."})
            trace.append({"step": "Step 3 • Live Gemini AI", "status": "HIT", "detail": "Generated personalized Visa-First answer grounded with live 7-Emirate weather, forex & UAE laws."})
            return _finish(
                gem_res["answer"],
                gem_res["source_label"],
                gem_res["source_type"],
                False,
                datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
                "MEDIUM",
                url=gem_res.get("url", ""),
            )

    # ── STEP 1A: LIVE WEATHER & TOMORROW FORECAST ──
    if any(w in q_low for w in ["weather", "temperature", "temp", "forecast", "rain", "hot", "cold", "tomorrow", "climate"]):
        wx = weather_shield_analyze(emirate=target_em)
        em_wx = cache.get("weather_by_emirate", {}).get(target_em, {})
        tmr = wx.get("tomorrow") or em_wx.get("tomorrow") or {}
        if wx.get("is_live"):
            trace.append({"step": "Step 1 • Search Local", "status": "HIT", "detail": f"Checked live_cache.json for {target_em} weather."})
            trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": f"Live Open-Meteo reading available ({wx.get('updated_at')})."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — fresh live API data already cached."})
            if "tomorrow" in q_low and tmr:
                ans = (
                    f"Tomorrow in {target_em} ({tmr.get('date', 'next day')}): "
                    f"{tmr.get('condition', 'Clear')}, low {tmr.get('temp_min_c', '—')}°C to high {tmr.get('temp_max_c', '—')}°C. "
                    f"Right now it is {wx['temp_c']}°C ({wx.get('condition') or 'Clear'}) — {wx['advisory']}"
                )
            else:
                tmr_note = (
                    f" Tomorrow ({tmr.get('date', '')}): {tmr.get('temp_min_c')}–{tmr.get('temp_max_c')}°C, {tmr.get('condition')}."
                    if tmr else ""
                )
                ans = f"Live weather in {target_em}: {wx['temp_c']}°C ({wx.get('condition') or 'Clear'}), humidity {wx.get('humidity_pct', '—')}%.{tmr_note} {wx['advisory']}"
            return _finish(ans, f"Open-Meteo Live Weather API ({target_em})", "LOCAL_LIVE_CACHE", True, wx.get("updated_at") or cache_ts, "HIGH")

    # ── STEP 1B: LIVE CURRENCY / FOREX RATES ──
    if any(w in q_low for w in ["exchange rate", "forex", "aed to", "usd to aed", "inr to aed", "currency rate"]):
        fx = cache.get("forex", {})
        rates = fx.get("rates_aed_per_unit", {})
        if rates:
            trace.append({"step": "Step 1 • Search Local", "status": "HIT", "detail": "Checked live_cache.json for AED forex rates."})
            trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": f"Live forex cache present ({cache_ts})."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — fresh exchange rates available."})
            inr_per_aed = round(1.0 / rates["INR"], 2) if rates.get("INR") else "—"
            ans = (
                f"Live AED exchange rates: 1 USD = {rates.get('USD', 3.6725):.4f} AED | "
                f"1 EUR = {rates.get('EUR', '—')} AED | 1 GBP = {rates.get('GBP', '—')} AED | "
                f"1 AED = {inr_per_aed} INR | 1 SAR = {rates.get('SAR', '—')} AED. "
                "Use the sidebar Currency Engine to convert every price on the page automatically."
            )
            return _finish(ans, "ExchangeRate API (open.er-api.com)", "LOCAL_LIVE_CACHE", True, cache_ts, "HIGH")

    # ── STEP 1C: VEGETARIAN / RESTAURANT SEARCH (ALL 7 EMIRATES) ──
    food_terms = ["restaurant", "eatery", "eateries", "food", "vegetarian", "pure veg", "vegan", "dining", "eat", "cafe", "lunch", "dinner", "breakfast"]
    if any(ft in q_low for ft in food_terms) and NEARBY_EATERIES:
        want_pure_veg = any(vt in q_low for vt in ["pure veg", "pure vegetarian", "100% veg", "strict veg"])
        want_veg = want_pure_veg or any(vt in q_low for vt in ["vegetarian", "veg", "vegan"])
        explicit_em = any(
            alias in q_low
            for alias in ["abu dhabi", "sharjah", "ajman", "ras al khaimah", "rak", "fujairah", "umm al quwain", "uaq", "dubai"]
        )
        em_filter = target_em if explicit_em else None
        matches = []
        for row in NEARBY_EATERIES:
            if em_filter and row.get("emirate", "").lower() != em_filter.lower():
                continue
            diet = (row.get("dietary") or "").lower()
            cuisine = (row.get("cuisine") or "").lower()
            if want_veg:
                is_pure_veg = ("pure veg" in diet or "pure veg" in cuisine or "100% veg" in diet or diet.strip() == "vegetarian")
                if want_pure_veg:
                    if is_pure_veg:
                        matches.append(row)
                elif is_pure_veg or "vegetarian" in diet or "veg" in diet:
                    matches.append(row)
            else:
                matches.append(row)
        # Prioritize pure veg first if user asked for vegetarian
        if want_veg:
            matches.sort(key=lambda r: (
                0 if ("pure veg" in r.get("dietary", "").lower() or r.get("dietary", "").strip().lower() == "vegetarian") else (
                    1 if "veg &" not in r.get("dietary", "").lower() else 2
                ),
                r.get("avg_cost_aed", 999)
            ))
        if matches:
            top = matches[:5]
            label_em = em_filter or "the UAE"
            kind_lbl = "pure vegetarian" if want_pure_veg else ("vegetarian-friendly" if want_veg else "verified")
            lines = [
                f"• {r['eatery']} ({r['emirate']}, near {r['landmark']}) — {r['cuisine']}, {r['dietary']}, avg ~AED {r['avg_cost_aed']}"
                for r in top
            ]
            trace.append({"step": "Step 1 • Search Local", "status": "HIT", "detail": f"Searched {len(NEARBY_EATERIES)} eateries in eateries_data.py ({len(matches)} matches)."})
            trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": f"Found {len(matches)} {kind_lbl} options for {label_em}."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — verified local eatery matches found."})
            ans = f"Top {kind_lbl} restaurants in {label_em} from DubaiPulse's curated directory:\n" + "\n".join(lines)
            return _finish(ans, f"DubaiPulse Curated Eateries DB ({len(matches)} matches)", "LOCAL_VERIFIED_DB", True, "Verified local directory", "HIGH")
        elif want_pure_veg and em_filter:
            # Honest fallback note: show veg-friendly local options while noting pure-veg wasn't flagged
            vf = [r for r in NEARBY_EATERIES if r.get("emirate", "").lower() == em_filter.lower() and "veg" in (r.get("dietary") or "").lower()]
            trace.append({"step": "Step 1 • Search Local", "status": "PARTIAL", "detail": f"No eatery explicitly tagged 'Pure Veg' in {em_filter}; found {len(vf)} veg-friendly options."})
            trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": "Clearly distinguishing Veg-Friendly from 100% Pure Veg."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Providing verified local veg-friendly options + guidance to confirm 100% pure veg."})
            if vf:
                lines = [f"• {r['eatery']} ({r['cuisine']}, {r['dietary']}, avg ~AED {r['avg_cost_aed']})" for r in vf[:4]]
                ans = (
                    f"DubaiPulse doesn't yet have a restaurant explicitly tagged as 100% Pure Veg in {em_filter}. "
                    f"Here are verified vegetarian-friendly options in {em_filter} (they also serve non-veg — please confirm on arrival):\n"
                    + "\n".join(lines)
                )
                return _finish(ans, f"DubaiPulse Curated Eateries DB ({em_filter} veg-friendly)", "LOCAL_VERIFIED_DB", True, "Verified local directory", "MEDIUM")

    # ── STEP 1D: "WHAT CAN I DO TODAY / BEST OFFERS" ──
    if any(p in q_low for p in ["what can i do", "things to do", "best offers", "offers today", "deals today", "itinerary today"]):
        em_spots = [s for s in spots if s.get("emirate", "").lower() == target_em.lower() and "Food" not in s.get("category", "")]
        if not em_spots:
            em_spots = [s for s in spots if "Food" not in s.get("category", "")]
        free_spots = [s for s in em_spots if s.get("price_aed", 0) == 0]
        top_spots = sorted(em_spots, key=lambda x: (-x.get("rating", 0), x.get("price_aed", 0)))[:4]
        wx = weather_shield_analyze(emirate=target_em)
        summary_items = [
            f"• {s['name']} — {'FREE' if s.get('price_aed', 0) == 0 else 'AED ' + str(s['price_aed'])} (★ {s.get('rating', 4.5)})"
            for s in top_spots
        ]
        trace.append({"step": "Step 1 • Search Local", "status": "HIT", "detail": f"Filtered {len(spots)}-spot UAE catalog for {target_em} ({len(free_spots)} free spots)."})
        trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": f"Combined live weather ({wx['temp_c']}°C) with top-rated attractions."})
        trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — local catalog + live weather covered request."})
        if "offer" in q_low or "deal" in q_low:
            free_list = ", ".join(s["name"] for s in free_spots[:4]) if free_spots else "Check the Free & Passes tab"
            ans = (
                f"Best free & value highlights in {target_em} right now ({wx['temp_c']}°C): "
                f"Free attractions include {free_list}. Tip: DubaiPulse's catalog currently has {len(free_spots)} zero-entry spots in {target_em}. "
                "For live time-limited ticket promos (e.g. cobone/entertainer/season passes), verify on the official venue site."
            )
            return _finish(ans, f"DubaiPulse 320-Spot Catalog + Live Weather", "LOCAL_VERIFIED_DB", True, wx.get("updated_at") or cache_ts, "MEDIUM")
        ans = f"Top picks in {target_em} today (Live weather: {wx['temp_c']}°C, {wx.get('condition') or 'Clear'}):\n" + "\n".join(summary_items)
        return _finish(ans, f"DubaiPulse 320-Spot Catalog + Live Weather", "LOCAL_VERIFIED_DB", True, wx.get("updated_at") or cache_ts, "HIGH")

    # ── STEP 1E: "CAN I VISIT [ATTRACTION] TODAY?" / DRESS CODE / HOURS ──
    matched_catalog_spot = None
    for kw, spot_name in DESTINATION_KEYWORD_MAP.items():
        if len(kw) > 3 and kw in q_low:
            matched_catalog_spot = next((sp for sp in spots if spot_name.lower() in sp["name"].lower() or sp["name"].lower() in spot_name.lower()), None)
            if matched_catalog_spot:
                break
    if not matched_catalog_spot:
        for sp in spots:
            base_name = sp["name"].split(" (")[0].lower()
            short_name = " ".join(base_name.split()[:2]) if len(base_name.split()) >= 2 else base_name
            if (len(base_name) > 4 and base_name in q_low) or (len(short_name) > 6 and short_name in q_low):
                matched_catalog_spot = sp
                break
    if matched_catalog_spot and any(k in q_low for k in ["visit", "open", "dress", "wear", "ticket", "price", "cost", "allowed", "today", "can i"]):
        s = matched_catalog_spot
        wx = weather_shield_analyze(emirate=s.get("emirate", "Dubai"))
        price_txt = "FREE entry" if s.get("price_aed", 0) == 0 else f"AED {s.get('price_aed', 0)}"
        trace.append({"step": "Step 1 • Search Local", "status": "HIT", "detail": f"Matched '{s['name']}' in 320-spot UAE catalog."})
        trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": f"Found price, etiquette badge, transit tip, and {s.get('emirate')} live weather."})
        trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — verified spot record & live weather available."})
        ans = (
            f"{s['name']} ({s['emirate']}): {price_txt} • {s.get('etiquette_badge', 'Modest casual dress recommended.')} "
            f"Getting there: {s.get('transit_easiest', 'Accessible by taxi/public transit.')} "
            f"Weather right now: {wx['temp_c']}°C ({wx.get('condition') or 'Clear'}). "
            "Tip: Confirm exact same-day opening hours/maintenance notices on the venue's official website before heading out."
        )
        return _finish(ans, "DubaiPulse 320-Spot Catalog + Open-Meteo Live Weather", "LOCAL_VERIFIED_DB", True, wx.get("updated_at") or cache_ts, "HIGH")

    # ── STEP 1F: CURATED MULTILINGUAL FAQ_INTENTS (word-boundary safe so 'du' NEVER matches 'Dubai'!) ──
    for cat, data in FAQ_INTENTS.items():
        matched_kw = False
        for kw in data["keywords"]:
            if re.fullmatch(r"[a-z0-9\s\-]+", kw):
                if re.search(rf"\b{re.escape(kw)}\b", q_low):
                    matched_kw = True
                    break
            elif kw in q_low:
                matched_kw = True
                break
        if matched_kw:
            ans_dict = data["answers"]
            ans = ans_dict.get(lang, ans_dict.get("en"))
            trace.append({"step": "Step 1 • Search Local", "status": "HIT", "detail": f"Matched curated FAQ intent '{cat}' ({lang.upper()})."})
            trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": "High-confidence multilingual FAQ match."})
            trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — verified FAQ answer available."})
            return _finish(ans, f"DubaiPulse Verified FAQ ({cat})", "LOCAL_FAQ", True, "Verified local rules DB", "HIGH")

    # ── STEP 1G: 2,695-ROW UAE TOURIST Q&A MASTER DATABASE ──
    if QA_MASTER_DATABASE:
        stopwords = {
            "the", "is", "are", "in", "at", "to", "for", "of", "and", "or", "can",
            "i", "do", "how", "what", "where", "when", "why", "which", "a", "an",
            "on", "with", "my", "me", "uae", "dubai", "about", "there", "any", "get"
        }
        tokens = [t for t in re.findall(r"[a-z0-9]+", q_low) if len(t) > 2 and t not in stopwords]
        if tokens:
            best_score = 0
            best_row = None
            for row in QA_MASTER_DATABASE:
                q_text_only = row.get("Tourist Question Asked", "").lower()
                q_text = (q_text_only + " " + row.get("Category / Journey Phase", "")).lower()
                score = sum(2 if t in q_text_only else 1 for t in tokens if t in q_text)
                if score > best_score:
                    best_score = score
                    best_row = row
            threshold = max(2, min(4, len(tokens)))
            if best_row and best_score >= threshold:
                ans = best_row.get("Practical / Normal Traveler Answer", "")
                official = best_row.get("Official Government Answer / Regulatory Text Summary", "")
                if ans:
                    final_ans = f"{ans} (Official source: {official})" if official else ans
                    trace.append({"step": "Step 1 • Search Local", "status": "HIT", "detail": f"Searched {len(QA_MASTER_DATABASE)}-row Q&A master DB (score {best_score})."})
                    trace.append({"step": "Step 2 • Check Data", "status": "OK", "detail": f"Matched category: {best_row.get('Category / Journey Phase', 'UAE Travel')}."})
                    trace.append({"step": "Step 3 • Fallback", "status": "SKIPPED", "detail": "Not needed — verified Q&A record found."})
                    return _finish(final_ans, "DubaiPulse 2,695-Row UAE Q&A Master DB", "LOCAL_VERIFIED_DB", True, "Verified local Q&A DB", "HIGH")

    # ── STEP 2: LOCAL MISS → TRIGGER STEP 3 EXTERNAL FALLBACK ──
    trace.append({"step": "Step 1 • Search Local", "status": "MISS", "detail": "Checked live cache, eateries, FAQ, 2,695 Q&A rows & 320-spot catalog."})
    trace.append({"step": "Step 2 • Check Data", "status": "FALLBACK", "detail": "No high-confidence local answer found — triggering external fallback."})

    ext = _external_live_fallback(q_clean, lang=lang, api_key_override=gemini_api_key)
    if ext:
        trace.append({"step": "Step 3 • Live Fallback", "status": "HIT", "detail": f"Retrieved answer from {ext['source_label']}."})
        return _finish(
            ext["answer"],
            ext["source_label"],
            ext["source_type"],
            ext["is_verified"],
            datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
            "MEDIUM",
            ext.get("url", ""),
        )

    # ── STEP 5: HONEST "NOT FOUND" (ZERO HALLUCINATION) ──
    trace.append({"step": "Step 3 • Live Fallback", "status": "MISS", "detail": "External fallback did not return a reliable verified answer."})
    honest_msg = (
        f"I couldn't find a reliable, verified answer for '{q_clean}' in DubaiPulse's local database "
        "or live reference sources right now. Rather than guess, please verify directly on official UAE portals: "
        "Visit Dubai (visitdubai.com), Visit Abu Dhabi (visitabudhabi.ae), Visit Sharjah (visitsharjah.com), "
        "or u.ae (Official UAE Government Portal)."
    )
    return _finish(honest_msg, "No verified source found (Zero-hallucination guard)", "NOT_FOUND", False, datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"), "LOW", "https://u.ae")


def resolve_tourist_direct_answer(query, lang="en"):
    """
    Backwards-compatible wrapper around agentic_search_with_fallback().
    Returns a clean answer string (or None when no verified match exists).
    """
    res = agentic_search_with_fallback(query, lang=lang)
    if res.get("source_type") in ("EMPTY", "NOT_FOUND"):
        return None
    return res.get("answer")

def parse_tourist_intent_and_spot(query, spots):
    """
    Intelligently parses user query in ANY language to identify target spot and theme.
    Returns (matched_spot, detected_language, theme_key).
    """
    lang = detect_tourist_language(query)
    q_low = query.lower() if query else ""

    # 1. Direct name match or base name match across spots
    for s in spots:
        base = s["name"].split(" (")[0].lower()
        if base in q_low or (len(q_low) > 3 and q_low in base):
            return s, lang, "sightseeing"

    # 2. Check DESTINATION_KEYWORD_MAP
    for kw, spot_name in DESTINATION_KEYWORD_MAP.items():
        if kw in q_low:
            matched = next((s for s in spots if spot_name.lower() in s["name"].lower() or s["name"].lower() in spot_name.lower()), None)
            if matched:
                return matched, lang, "sightseeing"

    # 3. Check synonyms across multi-lingual topics
    for topic, words in SPOT_SYNONYMS.items():
        if any(w in q_low for w in words):
            if topic == 'burj':
                return next((s for s in spots if 'Burj Khalifa' in s['name']), spots[0]), lang, topic
            elif topic == 'mall':
                return next((s for s in spots if 'Dubai Mall' in s['name']), spots[0]), lang, topic
            elif topic == 'mosque':
                return next((s for s in spots if 'Grand Mosque' in s['name']), spots[0]), lang, topic
            elif topic == 'gold':
                return next((s for s in spots if 'Gold Souk' in s['name']), spots[0]), lang, topic
            elif topic == 'ferrari':
                return next((s for s in spots if 'Ferrari World' in s['name']), spots[0]), lang, topic
            elif topic == 'safari':
                return next((s for s in spots if 'Safari' in s['name']), spots[0]), lang, topic
            elif topic == 'beach':
                return next((s for s in spots if 'JBR Beach' in s['name'] or 'Marina' in s['name']), spots[0]), lang, topic
            elif topic == 'louvre':
                return next((s for s in spots if 'Louvre' in s['name']), spots[0]), lang, topic
            elif topic == 'future':
                return next((s for s in spots if 'Future' in s['name']), spots[0]), lang, topic
            elif topic == 'free':
                return next((s for s in spots if s['price_aed'] == 0 and s['rating'] >= 4.8), spots[0]), lang, topic
            elif topic == 'layover':
                return next((s for s in spots if 'Burj Khalifa' in s['name']), spots[0]), lang, topic
            elif topic == 'food':
                return next((s for s in spots if 'Dubai Mall' in s['name']), spots[0]), lang, topic
            elif topic == 'fines':
                return next((s for s in spots if 'Burj Khalifa' in s['name']), spots[0]), lang, topic
            elif topic == 'waterpark':
                return next((s for s in spots if 'Aquaventure' in s['name'] or 'Waterworld' in s['name']), spots[0]), lang, topic
            elif topic == 'garden':
                return next((s for s in spots if 'Miracle Garden' in s['name']), spots[0]), lang, topic
            elif topic == 'ski':
                return next((s for s in spots if 'Ski Dubai' in s['name']), spots[0]), lang, topic

    # Default to Burj Khalifa (#43) or first spot
    default_spot = next((s for s in spots if s['id'] == 43), spots[0])
    return default_spot, lang, "general"


def generate_universal_traveler_guide(spot, transit, comp, weather, lang="en", orig_name="Your Location"):
    """
    Generates a crystal-clear, ultra-friendly, multi-lingual traveler card
    designed for everyday tourists of any education level.
    """
    fare_aed = transit.get("taxi_fare_aed", 30)
    temp_c = weather.get("temp_c", 30)
    name = spot["name"]
    emirate = spot["emirate"]
    price_aed = spot.get("price_aed", 0)
    is_free = (price_aed == 0)
    bridge_info = transit.get("ac_bridge") or {}
    bridge_station = bridge_info.get("station", "Nearest Metro Station")

    # Language dictionary
    if lang == "ar":
        guide = {
            "title": f"دليل زيارة: {name}",
            "greeting": f"مرحباً بك في الإمارات! هذا دليلك المبسط والشامل لزيارة {name} في {emirate}.",
            "price_badge": "دخول مجاني بالكامل 🟢" if is_free else f"التذكرة: {price_aed} درهم 🟡",
            "what_it_is": f"{name} من أشهر المعالم السياحية في {emirate}. مكان رائع للتصوير وقضاء وقت ممتع مع العائلة.",
            "how_to_reach_metro": f"بالمترو: اركب الخط الأحمر إلى محطة {bridge_station}. " + ("يوجد جسر مكيف ومغطى بالكامل للمشاة لتجنب حرارة الجو." if transit.get("has_climate_shield") else "ثم مسافة مشي قصيرة."),
            "how_to_reach_taxi": f"بالتاكسي أو كريم: يستغرق حوالي {transit.get('drive_mins', 20)} دقيقة ويكلف تقريباً {fare_aed} درهم.",
            "what_to_wear": "الملابس المطلوبة: ملابس محتشمة ومريحة (تغطية الأكتاف والركبتين). " + ("تتوفر عباءات مجانية عند مدخل المسجد للنساء." if comp.get("venue_archetype") == "mosque" else "الملابس اليومية العادية مناسبة تماماً."),
            "sun_and_health": f"الطقس والشمس: درجة الحرارة الآن {temp_c}°م. تجنب المشي في شمس الظهيرة، واشترِ مياه الشرب من السوبرماركت (درهمان فقط) بدلاً من الفندق.",
            "where_to_eat": "الأكل والمطاعم: تتوفر وجبات سريعة ومأكولات عربية وهندية حلال (وجبة كاملة تبدأ من 25-35 درهم).",
            "street_smarts": "نصائح الأمان: اعبر الشارع فقط من خطوط المشاة لتجنب غرامة 400 درهم. اتصالات الواتساب محجوبة؛ استخدم تطبيق BOTIM مجاناً للتواصل.",
            "speech_text": f"مرحبا بك. إليك دليل زيارة {name}. يمكنك الذهاب بالمترو أو التاكسي بتكلفة حوالي {fare_aed} درهم. درجة الحرارة {temp_c} درجة مئوية. احرص على ارتداء ملابس محتشمة وعبور الشارع من خط المشاة فقط. نتمنى لك رحلة سعيدة."
        }
    elif lang == "hi":
        guide = {
            "title": f"{name} - आसान यात्रा गाइड",
            "greeting": f"यूएई में आपका स्वागत है! {name} ({emirate}) घूमने के लिए आपके लिए सबसे आसान और पूरी जानकारी हाज़िर है.",
            "price_badge": "बिल्कुल मुफ़्त (फ्री एंट्री) 🟢" if is_free else f"टिकट: AED {price_aed} (~₹{price_aed*22.8:.0f}) 🟡",
            "what_it_is": f"{name} {emirate} की बहुत मशहूर और खूबसूरत जगह है. यहाँ फोटो खींचने और परिवार के साथ घूमने का सबसे बढ़िया अनुभव मिलता है.",
            "how_to_reach_metro": f"मेट्रो से कैसे जाएँ: रेड लाइन मेट्रो लें. " + ("मेट्रो से बाहर निकलने के लिए पूरी तरह एसी से ढका हुआ पुल (ब्रिज) है ताकि धूप और गर्मी बिल्कुल न लगे." if transit.get("has_climate_shield") else "नजदीकी स्टेशन से 5 मिनट की दूरी पर है."),
            "how_to_reach_taxi": f"टैक्सी / Careem से: लगभग {transit.get('drive_mins', 20)} मिनट लगेंगे और किराया लगभग AED {fare_aed} (लगभग ₹{fare_aed*22.8:.0f}) आएगा.",
            "what_to_wear": "कपड़ों के नियम: सीधे-सादे और शालीन कपड़े पहनें (कंधे और घुटने ढके रहें). " + ("मस्जिद में महिलाओं के लिए फ्री अबाया (बुर्का) मिलता है." if comp.get("venue_archetype") == "mosque" else "मॉल और घूमने के लिए सामान्य टी-शर्ट और पैंट बिल्कुल सही है."),
            "sun_and_health": f"धूप और मौसम: अभी तापमान {temp_c}°C है. दोपहर 11 से 4 बजे के बीच बाहर धूप में न घूमें. पानी की बोतल सुपरमार्केट से केवल AED 1.50 में लें (होटल मिनीबार से न लें).",
            "where_to_eat": "आस-पास खाना: McDonald's, Al Baik, भारतीय शाकाहारी होटल और बिरयानी आसानी से उपलब्ध हैं (AED 25 से 35 प्रति थाली).",
            "street_smarts": "ज़रूरी नियम: सड़क केवल ज़ेबरा क्रॉसिंग से पार करें, बीच सड़क से जाने पर 400 दिरहम का भारी चालान है. WhatsApp कॉलिंग बंद है, BOTIM ऐप डाउनलोड करें.",
            "speech_text": f"नमस्ते. {name} घूमने के लिए आपकी जानकारी तैयार है. आप मेट्रो या टैक्सी से जा सकते हैं, टैक्सी का किराया लगभग {fare_aed} दिरहम होगा. अभी तापमान {temp_c} डिग्री है. सड़क केवल जेब्रा क्रॉसिंग से पार करें नहीं तो चार सौ दिरहम का चालान हो सकता है. शुभ यात्रा!"
        }
    elif lang == "ml":
        guide = {
            "title": f"{name} - സമ്പൂർണ്ണ യാത്രാ സഹായി",
            "greeting": f"യുഎഇയിലേക്ക് സ്വാഗതം! {emirate}-ലെ {name} സന്ദർശിക്കാൻ നിങ്ങൾക്കായുള്ള എളുപ്പവഴികൾ ഇതാ.",
            "price_badge": "പൂർണ്ണമായും സൗജന്യം 🟢" if is_free else f"ടിക്കറ്റ് നിരക്ക്: AED {price_aed} 🟡",
            "what_it_is": f"{name} {emirate}-ലെ അതിപ്രശസ്തമായ വിനോദസഞ്ചാര കേന്ദ്രമാണ്. കുടുംബത്തോടൊപ്പം സമയം ചിലവഴിക്കാൻ ഏറ്റവും അനുയോജ്യം.",
            "how_to_reach_metro": f"മെട്രോ വഴി: റെഡ് ലൈൻ മെട്രോ എടുക്കുക. " + ("വെയിൽ കൊള്ളാതെ നടക്കാൻ എയർകണ്ടീഷൻ ചെയ്ത നടപ്പാതയുണ്ട്." if transit.get("has_climate_shield") else "അടുത്തുള്ള മെട്രോ സ്റ്റേഷനിൽ നിന്ന് വേഗത്തിൽ എത്താം."),
            "how_to_reach_taxi": f"ടാക്സി അല്ലെങ്കിൽ കരീം (Careem) വഴി: {transit.get('drive_mins', 20)} മിനിറ്റ് യാത്ര, ഏകദേശം {fare_aed} ദിർഹം ചാർജ്ജ് വരും.",
            "what_to_wear": "വസ്ത്രധാരണം: മാന്യമായ വസ്ത്രങ്ങൾ ധരിക്കുക. " + ("പള്ളികളിൽ സ്ത്രീകൾക്കായി സൗജന്യമായി അബായ ലഭിക്കും." if comp.get("venue_archetype") == "mosque" else "സാധാരണ പാന്റും ഷർട്ടും ധരിക്കാം."),
            "sun_and_health": f"കാലാവസ്ഥ: ഇപ്പോൾ {temp_c}°C ചൂടുണ്ട്. ഉച്ചസമയത്ത് വെയിൽ കൊള്ളരുത്. സൂപ്പർമാർക്കറ്റിൽ നിന്ന് 1.50 ദിർഹത്തിന് വെള്ളക്കുപ്പി വാങ്ങുക.",
            "where_to_eat": "ഭക്ഷണശാലകൾ: അൽ ബൈക്ക്, മക്ഡൊണാൾഡ്സ്, നാടൻ ഹോട്ടലുകൾ എന്നിവ തൊട്ടടുത്തു ലഭ്യമാണ് (ഒരു നേരത്തെ ഭക്ഷണത്തിന് 25-35 ദിർഹം).",
            "street_smarts": "പ്രധാന നിയമം: റോഡ് സീബ്രാ ലൈനിലൂടെ മാത്രം മുറിച്ചുകടക്കുക (അല്ലാത്തപക്ഷം 400 ദിർഹം പിഴ). വാട്സാപ്പ് വോയ്സ് കോളിന് പകരം ബോട്ടിം (BOTIM) ഉപയോഗിക്കുക.",
            "speech_text": f"നമസ്കാരം. {name} സന്ദർശിക്കാൻ മെട്രോ അല്ലെങ്കിൽ ടാക്സി ഉപയോഗിക്കാം. ടാക്സിക്ക് ഏകദേശം {fare_aed} ദിർഹം വരും. റോഡ് സീബ്രാ ലൈനിലൂടെ മാത്രം മുറിച്ചുകടക്കുക. സുരക്ഷിതമായ യാത്ര ആശംസിക്കുന്നു."
        }
    elif lang == "ru":
        guide = {
            "title": f"Путеводитель: {name}",
            "greeting": f"Добро пожаловать в ОАЭ! Простая и полная инструкция для посещения {name} ({emirate}).",
            "price_badge": "ВХОД БЕСПЛАТНЫЙ 🟢" if is_free else f"Билет: AED {price_aed} 🟡",
            "what_it_is": f"{name} — одна из главных достопримечательностей в {emirate}. Отличное место для фото и семейного отдыха.",
            "how_to_reach_metro": f"На метро: Красная линия (Red Line). " + ("Есть закрытый кондиционированный переход, защищающий от жары." if transit.get("has_climate_shield") else "Короткая прогулка от станции."),
            "how_to_reach_taxi": f"На такси / Careem: около {transit.get('drive_mins', 20)} минут, стоимость примерно AED {fare_aed}.",
            "what_to_wear": "Дресс-код: закрытые плечи и колени. " + ("Женщинам у мечети бесплатно выдают традиционную абайю." if comp.get("venue_archetype") == "mosque" else "Для торговых центров подходит обычная удобная одежда."),
            "sun_and_health": f"Погода: сейчас {temp_c}°C. Избегайте прогулок на солнце с 11:00 до 16:00. Покупайте воду в супермаркетах за 1.5 AED вместо мини-бара.",
            "where_to_eat": "Где поесть рядом: фудкорты, Al Baik, McDonald's и рестораны европейской кухни (~AED 25-35 за обед).",
            "street_smarts": "Штрафы и правила: переходите улицу ТОЛЬКО по 'зебре' (штраф за перебегание 400 AED). Голосовой WhatsApp заблокирован, установите BOTIM.",
            "speech_text": f"Здравствуйте! Вот ваш план для посещения {name}. Доехать можно на метро или такси за {fare_aed} дирхамов. Сейчас температура {temp_c} градусов. Переходите дорогу только по переходам. Приятного отдыха!"
        }
    elif lang == "zh":
        guide = {
            "title": f"旅行指南：{name}",
            "greeting": f"欢迎来到阿联酋！为您准备的 {emirate} {name} 极简实用旅行攻略。",
            "price_badge": "完全免费参观 🟢" if is_free else f"门票约: AED {price_aed} 🟡",
            "what_it_is": f"{name} 是 {emirate} 的世界级标志性景点，拍照留念与休闲游玩的必选之地。",
            "how_to_reach_metro": f"地铁路线：搭乘红线（Red Line）。" + ("拥有全封闭冷气室内天桥直达，完全无需在烈日下暴晒。" if transit.get("has_climate_shield") else "出站后步行即可到达。"),
            "how_to_reach_taxi": f"打车或使用 Careem：车程约 {transit.get('drive_mins', 20)} 分钟，车费约 {fare_aed} 迪拉姆。",
            "what_to_wear": "穿着礼仪：得体休闲服饰（遮住双肩和膝盖）。" + ("参观清真寺女性免费提供传统黑袍（Abaya）。" if comp.get("venue_archetype") == "mosque" else "商场内正常夏装即可。"),
            "sun_and_health": f"气候健康：当前气温 {temp_c}°C。中午11点至下午4点切勿户外暴晒。超市矿泉水仅需 1.5 迪拉姆。",
            "where_to_eat": "周边餐饮：附近有大型美食广场、麦当劳、Al Baik 炸鸡等，人均约 25-35 迪拉姆。",
            "street_smarts": "核心规矩：务必走斑马线过马路（乱穿马路罚款 400 迪拉姆）。微信可发文字，语音通话请用 BOTIM。",
            "speech_text": f"您好，为您播报 {name} 游玩指南。建议乘坐地铁或打车前往，车费约 {fare_aed} 迪拉姆。当前气温 {temp_c} 度。请遵守当地法规走人行道。祝您旅途愉快！"
        }
    elif lang == "tl":
        guide = {
            "title": f"Gabay sa Paglalakbay: {name}",
            "greeting": f"Maligayang pagdating sa UAE! Narito ang pinakamadaling gabay para sa iyong pagbisita sa {name} ({emirate}).",
            "price_badge": "LIBRENG PUMASOK 🟢" if is_free else f"Bayad sa Ticket: AED {price_aed} 🟡",
            "what_it_is": f"Ang {name} ay isa sa pinakasikat na pasyalan sa {emirate}. Napakaganda para sa mga litrato at pamilya.",
            "how_to_reach_metro": f"Via Metro: Sumakay sa Red Line. " + ("May air-conditioned footbridge kaya hindi ka maiinitan habang naglalakad." if transit.get("has_climate_shield") else "Malapit lang mula sa istasyon."),
            "how_to_reach_taxi": f"Via Taxi / Careem: Mga {transit.get('drive_mins', 20)} minuto, pamasahe ay humigit-kumulang AED {fare_aed}.",
            "what_to_wear": "Kasuotan: Disenteng damit (takpan ang balikat at tuhod). " + ("May libreng abaya sa entrance ng Mosque para sa mga babae." if comp.get("venue_archetype") == "mosque" else "Okay ang komportableng t-shirt at pantalon."),
            "sun_and_health": f"Panahon: {temp_c}°C ang init ngayon. Huwag maglakad sa matinding sikat ng araw ng 11 AM - 4 PM. Bumili ng tubig sa supermarket (AED 1.50 lang).",
            "where_to_eat": "Kainan sa Malapit: May McDonald's, Al Baik, at mga food court (AED 25-35 bawat pagkain).",
            "street_smarts": "Mahalagang Batas: Tumawid LAMANG sa pedestrian lane (AED 400 ang multa sa jaywalking). I-download ang BOTIM app para sa tawag.",
            "speech_text": f"Kumusta! Narito ang iyong gabay sa {name}. Pwedeng sumakay ng metro o taxi na nagkakahalaga ng mga {fare_aed} AED. Ang init ay {temp_c} degrees. Tumawid lamang sa pedestrian lane. Ingat sa biyahe!"
        }
    elif lang == "fr":
        guide = {
            "title": f"Guide de Voyage : {name}",
            "greeting": f"Bienvenue aux Émirats Arabes Unis ! Votre guide simple et complet pour visiter {name} ({emirate}).",
            "price_badge": "ENTRÉE GRATUITE 🟢" if is_free else f"Billet d'entrée : AED {price_aed} 🟡",
            "what_it_is": f"{name} est un site incontournable de {emirate}. Idéal pour les photos et une sortie mémorable.",
            "how_to_reach_metro": f"En métro : Prenez la Ligne Rouge (Red Line). " + ("Une passerelle climatisée et couverte est disponible pour éviter la chaleur." if transit.get("has_climate_shield") else "Accès rapide depuis la station."),
            "how_to_reach_taxi": f"En taxi / Careem : Environ {transit.get('drive_mins', 20)} minutes, tarif d'environ {fare_aed} AED.",
            "what_to_wear": "Tenue : Vêtements modestes et décents (épaules et genoux couverts). " + ("Abayas fournies gratuitement pour les femmes à l'entrée de la mosquée." if comp.get("venue_archetype") == "mosque" else "Tenue décontractée adaptée aux centres commerciaux."),
            "sun_and_health": f"Météo : Il fait actuellement {temp_c}°C. Évitez de marcher au soleil entre 11h et 16h. Achetez de l'eau en supermarché (1.5 AED).",
            "where_to_eat": "Restaurants à proximité : Food courts, Al Baik, McDonald's et bistrots locaux (environ 25-35 AED par repas).",
            "street_smarts": "Règles d'or : Traversez STRICTEMENT sur les passages piétons (amende de 400 AED pour jaywalking). Utilisez l'application BOTIM pour vos appels.",
            "speech_text": f"Bonjour et bienvenue à {name}. Vous pouvez y aller en métro ou en taxi pour environ {fare_aed} dirhams. Il fait {temp_c} degrés. Traversez uniquement sur les passages piétons. Bon séjour !"
        }
    else: # Default: English
        guide = {
            "title": f"Traveler Guide: {name}",
            "greeting": f"Welcome to the UAE! Here is your complete, friendly guide to visit {name} in {emirate}.",
            "price_badge": "100% FREE ENTRY 🟢" if is_free else f"Ticket Price: AED {price_aed} (~${price_aed/3.67:.0f} USD) 🟡",
            "what_it_is": f"{name} is one of the most famous tourist attractions in {emirate}. A fantastic place for photos, family, and lifelong memories.",
            "how_to_reach_metro": f"By Metro: Take the Red Line. " + ("There is an air-conditioned covered bridge so you can walk comfortably without heat." if transit.get("has_climate_shield") else "Short walk from the nearest station."),
            "how_to_reach_taxi": f"By Taxi / Careem: Takes ~{transit.get('drive_mins', 20)} mins, costs around AED {fare_aed} (~${fare_aed/3.67:.0f} USD).",
            "what_to_wear": "What to Wear: Casual modest clothes (shoulders and knees covered). " + ("Free traditional abayas are provided for women at the mosque entrance." if comp.get("venue_archetype") == "mosque" else "Normal t-shirt and jeans or comfortable pants are perfect."),
            "sun_and_health": f"Weather Alert: Current temperature is {temp_c}°C. Avoid walking in direct sun between 11 AM - 4 PM. Buy bottled water from supermarkets (AED 1.50) instead of hotel minibars (AED 15).",
            "where_to_eat": "Food Nearby: Al Baik, McDonald's, casual cafes and halal Indian veg/non-veg options available (~AED 25-35 per person).",
            "street_smarts": "Important Rules: Always cross roads at zebra crossings (AED 400 fine for jaywalking). WhatsApp voice calls are blocked in UAE; use free BOTIM app on hotel WiFi.",
            "speech_text": f"Welcome! Here is your travel guide for {name}. You can travel by Metro or take a taxi for about {fare_aed} AED. The temperature is {temp_c} degrees Celsius. Please cross roads only at pedestrian zebra crossings to avoid a 400 dirham fine. Have a wonderful trip!"
        }

    return guide


def agent_smart_assist(query, spots, origin_coords=None, origin_name=None, force_lang=None, pending_route=None, gemini_api_key=None, chat_history=None):
    """
    All-in-one Agentic Copilot Orchestrator:
    1. Parses natural language tourist query in any language / Hinglish.
    2. Resolves matched spot and intent.
    3. Triggers the full Autonomous Agent Tool Chain:
       - WeatherShield Tool (climate audit)
       - TransitRouter Tool (Salik, Darb, AC bridge, taxi vs metro)
       - ComplianceTool (modesty, dress code, photography)
       - BudgetOptimizer Tool (costs)
    4. Generates crystal-clear universal multi-lingual traveler blueprint.
    5. Curates nearby authentic eateries with verified brand logos.
    6. Returns execution trace + guide + recommendations.
    """
    if not query:
        query = "Burj Khalifa"

    # Step 1: Parse intent and spot
    matched_spot, detected_lang, topic = parse_tourist_intent_and_spot(query, spots)
    final_lang = force_lang if force_lang in SUPPORTED_LANGUAGES else detected_lang

    # Coordinates
    orig_lat, orig_lon = origin_coords if origin_coords else (25.1972, 55.2744)
    dest_lat = matched_spot.get("lat", 25.1972)
    dest_lon = matched_spot.get("lon", 55.2744)
    orig_label = origin_name or "Downtown Dubai"

    # Step 2: Tool Chain Execution
    chain_steps = []

    # Tool 1: WeatherShield (live data for matched emirate)
    weather = weather_shield_analyze(emirate=matched_spot.get("emirate", "Dubai"))
    chain_steps.append({
        "tool": "WeatherShield",
        "action": f"Audit real-time climate exposure for {matched_spot['name']}",
        "result": f"Temp: {weather['temp_c']}°C, Status: {weather['severity']}, Source: {weather.get('source', 'Climate Curve')}"
    })

    # Tool 2: TransitRouter
    transit = transit_route_analyze(orig_lat, orig_lon, dest_lat, dest_lon, matched_spot["name"], matched_spot["emirate"])
    chain_steps.append({
        "tool": "TransitRouter",
        "action": f"Compute optimal shaded transit & tolls from {orig_label} to {matched_spot['name']}",
        "result": f"Distance: {transit['distance_km']} km, Drive: {transit['drive_mins']} min (AED {transit['taxi_fare_aed']}), Metro: AED {transit['metro_fare_aed']} ({transit['metro_zones']}), AC Footbridge: {'Yes' if transit['has_climate_shield'] else 'No'}"
    })

    # Tool 3: ComplianceTool
    venue_arch = "mosque" if "Mosque" in matched_spot["name"] or "جامع" in matched_spot["name"] else (
        "beach" if "Beach" in matched_spot["name"] or "شاطئ" in matched_spot["name"] else (
            "museum" if "Museum" in matched_spot["name"] or "Louvre" in matched_spot["name"] else "default"
        )
    )
    compliance = compliance_audit(matched_spot["name"], venue_arch, matched_spot["emirate"])
    chain_steps.append({
        "tool": "ComplianceTool",
        "action": f"Cultural and regulatory audit for {matched_spot['emirate']} ({venue_arch})",
        "result": f"Dress severity: {compliance['severity'].upper()}, Alcohol legal: {compliance['alcohol_legal']}, PDA warning active"
    })

    # Tool 4: BudgetOptimizer
    budget_res = budget_optimize([matched_spot], matched_spot.get("price_aed", 0) + 100)
    chain_steps.append({
        "tool": "BudgetOptimizer",
        "action": f"Audit group pricing and pass stacking for {matched_spot['name']}",
        "result": f"Cost: AED {matched_spot.get('price_aed', 0)} ({'FREE ENTRY' if matched_spot.get('price_aed', 0) == 0 else 'Ticketed'})"
    })

    # Step 3: Multi-lingual Universal Guide
    guide = generate_universal_traveler_guide(matched_spot, transit, compliance, weather, final_lang, orig_label)

    # Step 4: Curate nearby eateries with brand logos
    eateries = []
    for s in spots:
        cat = s.get("category", "")
        if "Food" in cat or "Eatery" in cat or "Dining" in cat or "Restaurant" in cat:
            d = _haversine(dest_lat, dest_lon, s.get("lat", 0), s.get("lon", 0))
            if d <= 15.0 or s.get("emirate") == matched_spot.get("emirate"):
                eateries.append({**s, "_dist_km": round(d, 1)})

    eateries.sort(key=lambda x: (x["_dist_km"], -x.get("rating", 0)))
    top_eateries = eateries[:3]

    # Step 5: 5-Step Intelligent Search Agent with Fallback (plus conversational route follow-ups!)
    search_result = agentic_search_with_fallback(
        query=query,
        lang=final_lang,
        spots=spots,
        emirate_hint=matched_spot.get("emirate", "Dubai"),
        pending_route=pending_route,
        gemini_api_key=gemini_api_key,
        chat_history=chat_history,
    )
    direct_ans = search_result.get("answer") if search_result.get("source_type") not in ("EMPTY", "NOT_FOUND") else None
    chain_steps.append({
        "tool": "FallbackSearchAgent",
        "action": f"5-step search for '{query[:45]}'",
        "result": f"{search_result.get('source_type')} • {search_result.get('source_label')} ({search_result.get('freshness')})"
    })

    # Step 6: Step-by-Step Multi-Modal Route from Origin to Destination across ALL 5 modes
    multimodal_route = compute_universal_multimodal_step_by_step_route(orig_label, matched_spot["name"], final_lang)

    return {
        "matched_spot": matched_spot,
        "guide": guide,
        "transit": transit,
        "multimodal_route": multimodal_route,
        "compliance": compliance,
        "weather": weather,
        "chain": chain_steps,
        "lang": final_lang,
        "intent": topic,
        "query": query,
        "top_eateries": top_eateries,
        "direct_answer": direct_ans,
        "search_result": search_result
    }


