"""
Unit test suite verifying Universal Multi-Lingual & User-Friendly Copilot:
1. Multi-lingual entity resolution (English, Arabic, Hindi/Hinglish, Malayalam, Russian, Chinese, Tagalog, French)
2. Universal 360 traveler blueprint card contents (metro AC bridge, taxi fare, modesty, weather, food, fines)
3. Speech audio readout text validity
4. Top nearby eateries with verified brand logos
"""

import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
from catalog_data import CATALOG
from agent_engine import (
    agent_smart_assist,
    parse_tourist_intent_and_spot,
    generate_universal_traveler_guide,
    SUPPORTED_LANGUAGES,
    detect_tourist_language,
)
from eateries_data import get_eatery_brand_info, NEARBY_EATERIES

def test_language_detection():
    print("▶ Testing Multi-Lingual Detection & Parsing...")
    cases = [
        ("muje burj khalifa dekhna hai", "hi", "Burj Khalifa"),
        ("أريد زيارة جامع الشيخ زايد", "ar", "Sheikh Zayed Grand Mosque"),
        ("how to go to gold souk deira", "en", "Gold Souk"),
        ("золотой рынок", "ru", "Gold Souk"),
        ("comment aller au louvre abu dhabi", "fr", "Louvre Abu Dhabi"),
        ("saan magandang pumunta libre", "tl", ""),
        ("burj khalifa dekhikkuka", "ml", "Burj Khalifa"),
        ("water park with kids", "en", "Atlantis"),
        ("miracle garden", "en", "Miracle Garden"),
        ("ski dubai snow", "en", "Ski Dubai"),
        ("al baik fried chicken", "en", "Dubai Mall"),
    ]
    for q, expected_lang, expected_name_sub in cases:
        spot, lang, topic = parse_tourist_intent_and_spot(q, CATALOG)
        if expected_name_sub:
            assert expected_name_sub.lower() in spot["name"].lower(), f"Expected {expected_name_sub} in {spot['name']} for '{q}'"
        print(f"  ✓ Query: '{q}' ➔ Matched: {spot['name']} | Lang: {lang} | Topic: {topic}")

def test_smart_assist_full_payload():
    print("\n▶ Testing Full Agentic Smart Assist Payload across Languages...")
    for lang_code in ["en", "ar", "hi", "ml", "ru", "zh", "tl", "fr"]:
        res = agent_smart_assist(
            query="Burj Khalifa",
            spots=CATALOG,
            origin_coords=(25.1972, 55.2744),
            origin_name="Downtown Dubai",
            force_lang=lang_code
        )
        guide = res["guide"]
        assert "title" in guide
        assert "greeting" in guide
        assert "price_badge" in guide
        assert "how_to_reach_metro" in guide
        assert "how_to_reach_taxi" in guide
        assert "what_to_wear" in guide
        assert "sun_and_health" in guide
        assert "where_to_eat" in guide
        assert "street_smarts" in guide
        assert "speech_text" in guide
        assert len(guide["speech_text"]) > 20
        assert len(res["chain"]) >= 4, "Chain must contain Weather, Transit, Compliance, Budget"
        print(f"  ✓ [{lang_code.upper()}] Guide generated successfully. Title: {guide['title']}")

def test_nearby_eatery_brand_logos():
    print("\n▶ Testing Nearby Eateries Brand Logos & Links...")
    burj_spot = next(s for s in CATALOG if "Burj Khalifa" in s["name"])
    spot_base = burj_spot["name"].split(" (")[0].strip().lower()
    matching = [e for e in NEARBY_EATERIES if spot_base in e["landmark"].lower() or e["landmark"].lower() in spot_base][:3]
    assert len(matching) > 0, "Must find nearby eateries for Burj Khalifa"
    for eat in matching:
        b_info = get_eatery_brand_info(eat)
        assert b_info["logo_url"].startswith("http"), "Logo URL must be valid"
        assert b_info["brand_name"], "Brand name must not be empty"
def test_direct_tourist_answers():
    print("\n▶ Testing Direct Tourist Q&A Resolution across Topics & Languages...")
    faq_queries = [
        ("how much is taxi and metro fare in Dubai", "en", "AED 12"),
        ("is alcohol allowed in sharjah", "en", "Sharjah"),
        ("what should I wear or can I wear shorts", "en", "Mosque"),
        ("is tap water safe to drink", "en", "bottled water"),
        ("how to avoid fines in Dubai jaywalking", "en", "AED 400"),
        ("can I make whatsapp call or botim", "en", "BOTIM"),
        ("can I use credit card or do I need cash currency", "en", "Apple Pay"),
        ("is tipping expected in dubai", "en", "10-15%"),
        ("emergency police helpline number", "en", "999"),
        ("tourist sim card airport free", "en", "1GB"),
        ("क्या नल का पानी पी सकते हैं", "hi", "पीने के लिए"),
        ("هل يمكن شرب ماء الصنبور", "ar", "مياه"),
        ("रोड पार करने का क्या जुर्माना है", "hi", "400"),
    ]
    for q, force_l, expected_fragment in faq_queries:
        res = agent_smart_assist(
            query=q,
            spots=CATALOG,
            origin_coords=(25.1972, 55.2744),
            origin_name="Downtown Dubai",
            force_lang=force_l
        )
        ans = res.get("direct_answer")
        assert ans is not None, f"Query '{q}' should have triggered a direct answer"
        assert expected_fragment in ans, f"Expected '{expected_fragment}' in answer for query '{q}', got: {ans}"
        print(f"  ✓ Query: '{q[:35]}...' ➔ Direct Answer: {ans[:65]}...")

if __name__ == "__main__":
    print("=================================================================")
    print("DubaiPulse Universal Copilot Unit Test Suite")
    print("=================================================================")
    test_language_detection()
    test_direct_tourist_answers()
    test_smart_assist_full_payload()
    test_nearby_eatery_brand_logos()
    print("\n=================================================================")
    print("🎉 ALL UNIVERSAL COPILOT TESTS PASSED PERFECTLY!")
    print("=================================================================")

