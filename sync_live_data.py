"""
DubaiPulse Phase 1: Automated Live Data Orchestration
=====================================================
Periodically fetches real-time UAE public data across all 7 Emirates and saves
it into `data/live_cache.json` with timestamps and source attribution:
  - Live current & tomorrow weather for all 7 Emirates (Open-Meteo API)
  - Live AED exchange rates for USD, EUR, GBP, INR, SAR (open.er-api.com)
  - Freshness metadata for local feeds & advisories

Can be run manually, triggered from the app sidebar, or scheduled every 2 hours
via Windows Task Scheduler (`setup_scheduler.bat`).
"""

import json
import os
import urllib.request
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CACHE_PATH = os.path.join(DATA_DIR, "live_cache.json")

EMIRATE_COORDS = {
    "Dubai": (25.2048, 55.2708),
    "Abu Dhabi": (24.4539, 54.3773),
    "Sharjah": (25.3463, 55.4209),
    "Ras Al Khaimah": (25.7895, 55.9432),
    "Fujairah": (25.1288, 56.3265),
    "Ajman": (25.4052, 55.5136),
    "Umm Al Quwain": (25.5647, 55.5552),
}

WMO_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Hazy / fog",
    51: "Light drizzle",
    61: "Light rain",
    63: "Moderate rain",
    80: "Rain showers",
    95: "Thunderstorm",
}

DEFAULT_SPOT_RATES = {
    "USD": 3.6725,
    "EUR": 4.01,
    "GBP": 4.68,
    "INR": 0.0440,
    "SAR": 0.9793,
}


def _fetch_json(url: str, timeout: int = 8) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "DubaiPulse-Orchestrator/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_uae_weather() -> dict:
    """Fetches current + today + tomorrow forecast for all 7 Emirates in one fast batch call."""
    weather_by_emirate = {}
    em_names = list(EMIRATE_COORDS.keys())
    lats = ",".join(str(EMIRATE_COORDS[e][0]) for e in em_names)
    lons = ",".join(str(EMIRATE_COORDS[e][1]) for e in em_names)
    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lats}&longitude={lons}"
            f"&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m"
            f"&daily=temperature_2m_max,temperature_2m_min,weather_code"
            f"&timezone=Asia%2FDubai&forecast_days=2"
        )
        payload = _fetch_json(url, timeout=12)
        items = payload if isinstance(payload, list) else [payload]
        for emirate, data in zip(em_names, items):
            cur = data.get("current", {})
            daily = data.get("daily", {})
            dates = daily.get("time", [])
            max_t = daily.get("temperature_2m_max", [])
            min_t = daily.get("temperature_2m_min", [])
            w_codes = daily.get("weather_code", [])

            cur_code = int(cur.get("weather_code", 0))
            tomorrow = {}
            if len(dates) >= 2:
                tmrw_code = int(w_codes[1]) if len(w_codes) > 1 else 0
                tomorrow = {
                    "date": dates[1],
                    "temp_max_c": round(float(max_t[1]), 1) if len(max_t) > 1 else None,
                    "temp_min_c": round(float(min_t[1]), 1) if len(min_t) > 1 else None,
                    "condition": WMO_CODES.get(tmrw_code, "Clear / sunny"),
                }

            weather_by_emirate[emirate] = {
                "temp_c": round(float(cur.get("temperature_2m", 25)), 1),
                "humidity_pct": int(round(float(cur.get("relative_humidity_2m", 55)))),
                "wind_kmh": round(float(cur.get("wind_speed_10m", 12)), 1),
                "condition": WMO_CODES.get(cur_code, "Clear sky"),
                "today_max_c": round(float(max_t[0]), 1) if max_t else None,
                "today_min_c": round(float(min_t[0]), 1) if min_t else None,
                "tomorrow": tomorrow,
                "source": "Open-Meteo Live Weather API",
                "status": "LIVE",
            }
    except Exception as exc:
        for emirate in em_names:
            weather_by_emirate[emirate] = {"status": "ERROR", "error": str(exc)}
    return weather_by_emirate


def fetch_aed_rates() -> dict:
    """Fetches live AED exchange rates (AED per 1 unit of foreign currency)."""
    try:
        data = _fetch_json("https://open.er-api.com/v6/latest/AED")
        rates = data.get("rates", {})
        spot_rates = {}
        for ccy, fallback in DEFAULT_SPOT_RATES.items():
            per_aed = rates.get(ccy)
            if per_aed and per_aed > 0:
                spot_rates[ccy] = round(1.0 / float(per_aed), 5)
            else:
                spot_rates[ccy] = fallback
        return {
            "spot_rates": spot_rates,
            "source": "ExchangeRate-API (open.er-api.com)",
            "provider_updated": data.get("time_last_update_utc", ""),
            "status": "LIVE",
        }
    except Exception as exc:
        return {
            "spot_rates": dict(DEFAULT_SPOT_RATES),
            "source": "Fallback Static Rates",
            "status": "FALLBACK",
            "error": str(exc),
        }


def run_sync() -> dict:
    """Runs all live data collectors and writes `data/live_cache.json`."""
    os.makedirs(DATA_DIR, exist_ok=True)
    existing = {}
    if os.path.exists(CACHE_PATH):
        try:
            with open(CACHE_PATH, "r", encoding="utf-8") as f:
                existing = json.load(f)
        except Exception:
            existing = {}

    now_iso = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    weather = fetch_uae_weather()
    # Preserve last known live weather for any emirate that failed transiently
    prev_weather = existing.get("weather_by_emirate", {})
    for em, val in weather.items():
        if val.get("status") != "LIVE" and prev_weather.get(em, {}).get("status") == "LIVE":
            weather[em] = {**prev_weather[em], "status": "CACHED"}

    forex = fetch_aed_rates()
    if forex.get("status") != "LIVE" and existing.get("forex", {}).get("status") == "LIVE":
        forex = {**existing["forex"], "status": "CACHED"}

    live_weather_ok = sum(1 for v in weather.values() if v.get("status") == "LIVE")

    cache_payload = {
        "last_sync_local": now_iso,
        "last_sync_utc": now_utc,
        "orchestration_schedule": {
            "weather": "Every 2 hours (Open-Meteo)",
            "forex": "Every 6 hours (ExchangeRate-API)",
            "events_and_gov": "Every 6 hours (Curated + Web Fallback)",
            "eateries_and_rules": "Daily verification",
        },
        "weather_summary": f"{live_weather_ok}/7 Emirates live",
        "weather_by_emirate": weather,
        "forex": forex,
    }

    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(cache_payload, f, indent=2, ensure_ascii=False)

    return cache_payload


if __name__ == "__main__":
    result = run_sync()
    print(f"[DubaiPulse Sync] {result['last_sync_local']} | Weather: {result['weather_summary']} | Forex: {result['forex']['status']}")
    dubai_wx = result["weather_by_emirate"].get("Dubai", {})
    if dubai_wx:
        print(f"  Dubai Now: {dubai_wx.get('temp_c')}C, {dubai_wx.get('humidity_pct')}% humidity, {dubai_wx.get('condition')}")
    print(f"  Forex Rates (AED per 1 unit): {result['forex'].get('spot_rates')}")
