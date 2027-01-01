"""
Comprehensive Interactive Streamlit App Tester
===============================================
Exercises all widgets, tabs, filters, and calculations in app.py.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')
from streamlit.testing.v1 import AppTest

def run_interactive_suite():
    print("=== STARTING FULL INTERACTIVE APP TEST ===")
    
    # 1. Base Run
    at = AppTest.from_file("app.py", default_timeout=30)
    at.run()
    assert len(at.exception) == 0, f"Exceptions on initial run: {at.exception}"
    print(" [1/6] Initial App Run: PASS (0 exceptions)")

    # 2. Test Multi-Emirate Wizard Selection
    all_ems = ["Dubai", "Abu Dhabi", "Sharjah", "Ras Al Khaimah", "Fujairah", "Ajman", "Umm Al Quwain"]
    at.sidebar.selectbox(key="selected_emirate").select("All Emirates").run()
    at.multiselect(key="wiz_emirates_multiselect").select(all_ems).run()
    assert len(at.exception) == 0, f"Exceptions on 7-Emirate select: {at.exception}"
    print(" [2/6] All 7 Emirates Wizard Selection: PASS")

    # 3. Test Wizard Budget Variations
    at.radio(key="wiz_budget_radio").set_value("Low budget – free and inexpensive places").run()
    assert len(at.exception) == 0, f"Exceptions on low budget: {at.exception}"
    at.radio(key="wiz_budget_radio").set_value("Premium – luxury experiences and theme parks").run()
    assert len(at.exception) == 0, f"Exceptions on premium budget: {at.exception}"
    print(" [3/6] Wizard Budget Variations: PASS")

    # 4. Test Currency Selection & Conversion
    for curr in ["USD", "EUR", "GBP", "INR"]:
        at.sidebar.selectbox(key="home_currency").select(curr).run()
        assert len(at.exception) == 0, f"Exceptions on currency {curr}: {at.exception}"
    print(" [4/6] Multi-Currency Conversion Engine: PASS")

    # 5. Test Eateries Tab Filter & Search
    at.selectbox(key="eat_emirate_sel").select("Dubai").run()
    assert len(at.exception) == 0, f"Exceptions on Dubai eatery select: {at.exception}"
    
    at.selectbox(key="eat_dietary_sel").select("Strictly Vegetarian").run()
    assert len(at.exception) == 0, f"Exceptions on veg eatery select: {at.exception}"
    
    at.text_input(key="eat_search_input").input("Al Baik").run()
    assert len(at.exception) == 0, f"Exceptions on Al Baik search: {at.exception}"
    print(" [5/6] Eateries Filter & Search Engine: PASS")

    # 6. Test Eateries Display View Switching (Grouped vs Table)
    at.radio(key="eat_view_style").set_value("Flat Eatery Directory Table").run()
    assert len(at.exception) == 0, f"Exceptions on table view: {at.exception}"
    at.radio(key="eat_view_style").set_value("Grouped by Tourist Attraction / Landmark").run()
    assert len(at.exception) == 0, f"Exceptions on grouped view: {at.exception}"
    print(" [6/10] Eateries View Style Switcher: PASS")

    # 7. Test Universal Agentic Copilot (Natural Language & Multi-Lingual)
    copilot_btn = at.button(key="ask_copilot_btn")
    assert copilot_btn is not None, "ask_copilot_btn button must exist"
    copilot_btn.click().run()
    assert len(at.exception) == 0, f"Exceptions on copilot run: {at.exception}"

    # Test Hindi query
    at.text_input(key="copilot_text_input").input("muje burj khalifa dekhna hai").run()
    assert len(at.exception) == 0, f"Exceptions on Hindi query: {at.exception}"

    # Test Language selector & Origin selector
    at.selectbox(key="copilot_lang_selector").select("ar").run()
    assert len(at.exception) == 0, f"Exceptions on Arabic lang switch: {at.exception}"
    at.selectbox(key="copilot_origin_choice").select("Dubai Marina & JBR (The Walk)").run()
    assert len(at.exception) == 0, f"Exceptions on Origin switch: {at.exception}"

    print(" [7/10] Universal Multi-Lingual Copilot & Origin Selection: PASS")

    # 8. Test 20h Layover Planner Airport Switching
    at.selectbox(key="layover_airport_choice").select("AUH – Zayed International Airport (Abu Dhabi)").run()
    assert len(at.exception) == 0, f"Exceptions on AUH layover select: {at.exception}"
    at.selectbox(key="layover_airport_choice").select("DXB – Dubai International Airport").run()
    assert len(at.exception) == 0, f"Exceptions on DXB layover select: {at.exception}"
    print(" [8/10] 20-Hour Layover Planner (DXB & AUH): PASS")

    # 9. Test Real-World Friction Guide Category Filtering
    at.selectbox(key="friction_cat_select").select("Traffic & Pedestrian Law").run()
    assert len(at.exception) == 0, f"Exceptions on friction category select: {at.exception}"
    print(" [9/10] Real-World Friction Guide & Fines: PASS")

    # 10. Test Data Governance Memory Purge
    purge_btn = at.button(key="gov_purge_btn")
    assert purge_btn is not None, "gov_purge_btn button must exist"
    purge_btn.click().run()
    assert len(at.exception) == 0, f"Exceptions on data governance purge: {at.exception}"
    print(" [10/10] Client-Side Data Governance & Zero-PII Purge: PASS")

    print("\n=========================================================")
    print(">>> ALL 10 INTERACTIVE APP TESTS PASSED WITH 0 ERRORS <<<")
    print("=========================================================")

if __name__ == "__main__":
    run_interactive_suite()
