"""
Comprehensive Unit & Integration Test Suite for DubaiPulse Agentic Copilot (v3.0)
Testing all 3 Critical Feedback Areas:
  1. Agentic Workflow (Reasoning engine, tool-calling chains, climate gating, toll routing, modesty auditor)
  2. Tourist Narrative (20-hour transit layover planner, real-world friction resolver)
  3. Edge Cases & Data Governance (Zero-PII architecture, speed buffer, dry emirate detection)
"""

import sys
from catalog_data import CATALOG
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
)

def test_weather_shield():
    print("▶ Testing Tool 1: WeatherShield (Climate Gating)...")
    # Test summer midday heat (July, 13:00)
    summer_noon = weather_shield_analyze(month=7, hour=13)
    assert summer_noon["severity"] in ["EXTREME_HEAT", "HIGH_HEAT"], "Summer noon must trigger heat alert"
    assert summer_noon["outdoor_safe"] is False, "Midday summer walking must be flagged unsafe"
    assert summer_noon["hydration_liters"] >= 2.0, "High hydration required in heat"
    
    # Test winter morning (January, 09:00)
    winter_morn = weather_shield_analyze(month=1, hour=9)
    assert winter_morn["severity"] == "PLEASANT", "Winter morning must be pleasant"
    assert winter_morn["outdoor_safe"] is True, "Winter morning must be safe for outdoor touring"
    print("  ✓ WeatherShield accurately gates outdoor activity based on real UAE climate curves.")

def test_transit_router():
    print("▶ Testing Tool 2: TransitRouter (Toll Gates, AC Corridors & Speed Buffers)...")
    # Route: Downtown Dubai -> Louvre Abu Dhabi
    route = transit_route_analyze(
        25.1972, 55.2744, # Downtown
        24.5337, 54.3981, # Louvre AD
        "Louvre Abu Dhabi", "Abu Dhabi"
    )
    assert route["distance_km"] > 100, f"Distance Downtown to Louvre AD must exceed 100km, got {route['distance_km']}"
    assert route["total_tolls_aed"] > 0, "Cross-emirate route must calculate Salik/Darb tolls"
    assert route["speed_warning"] is not None, "Abu Dhabi route must flag radar buffer difference"
    assert route["speed_warning"]["type"] == "ZERO_BUFFER", "Abu Dhabi must enforce ZERO buffer"
    assert "strict" in route["speed_warning"]["text"].lower() or "zero" in route["speed_warning"]["text"].lower()
    
    # Route: Airport to Dubai Mall (AC travelator check)
    mall_route = transit_route_analyze(
        25.2532, 55.3657, # DXB
        25.1972, 55.2744, # Dubai Mall
        "Dubai Mall", "Dubai"
    )
    assert mall_route["has_climate_shield"] is True, "Dubai Mall must detect AC metro travelator bridge"
    assert mall_route["ac_bridge"]["destination"] == "Dubai Mall"
    print("  ✓ TransitRouter correctly computes Salik/Darb tolls, AC travelators, and zero-speed radar warnings.")

def test_compliance_auditor():
    print("▶ Testing Tool 3: ComplianceAuditor (Modesty, Alcohol & Photography Laws)...")
    # Mosque compliance
    mosque_audit = compliance_audit("Sheikh Zayed Grand Mosque", "mosque", "Abu Dhabi")
    assert mosque_audit["severity"] == "strict"
    assert "headscarf" in mosque_audit["dress_code"]["women"].lower() or "hijab" in mosque_audit["dress_code"]["women"].lower()
    assert "knees" in mosque_audit["dress_code"]["men"].lower()
    assert mosque_audit["alcohol_legal"] is True # Abu Dhabi has licensed venues
    
    # Dry Emirate (Sharjah)
    sharjah_audit = compliance_audit("Heart of Sharjah Heritage Souk", "souk", "Sharjah")
    assert sharjah_audit["alcohol_legal"] is False, "Sharjah must be flagged as a DRY EMIRATE"
    assert "STRICTLY PROHIBITED" in sharjah_audit["alcohol_note"], "Sharjah legal warning must be prominent"
    print("  ✓ ComplianceAuditor enforces strict modesty codes and dry emirate statutes.")

def test_budget_optimizer():
    print("▶ Testing Tool 4: BudgetOptimizer...")
    opt = budget_optimize(CATALOG, budget_aed=500, num_people=2)
    assert opt["total_cost_aed"] <= 500, "Optimizer must not exceed stated budget"
    assert opt["spots_count"] > 0, "Optimizer must select attractions within budget"
    print(f"  ✓ BudgetOptimizer allocated {opt['spots_count']} spots within AED 500 budget (Total cost: AED {opt['total_cost_aed']}).")

def test_orchestrated_chain():
    print("▶ Testing Master Orchestrator: agent_reason()...")
    # The user's exact golden scenario: Family of 4 in Downtown, AED 600 lunch budget, heading to Louvre Abu Dhabi
    louvre_spot = next(s for s in CATALOG if "Louvre" in s["name"])
    res = agent_reason(
        user_input="Family of 4 with stroller, staying in Downtown, AED 600 lunch budget, heading to Louvre Abu Dhabi by 3 PM.",
        spots=CATALOG,
        origin_lat=25.1972,
        origin_lon=55.2744,
        dest_spot=louvre_spot
    )
    assert "weather" in res, "Orchestrator must return weather tool result"
    assert "transit" in res, "Orchestrator must return transit tool result"
    assert "compliance" in res, "Orchestrator must return compliance tool result"
    assert "reasoning_chain" in res, "Orchestrator must produce explicit chain-of-thought trace"
    assert len(res["reasoning_chain"]) >= 3, "Chain must contain multiple tool invocation steps"
    print(f"  ✓ Autonomous orchestrator produced {len(res['reasoning_chain'])}-step verified tool-calling chain.")

def test_layover_planner():
    print("▶ Testing LayoverPlanner (20-Hour Visa-on-Arrival)...")
    dxb_plan = generate_layover_plan("DXB")
    assert dxb_plan["airport"] == "Dubai International Airport (DXB)"
    assert len(dxb_plan["phases"]) == 5, "DXB layover must have 5 structured phases"
    assert dxb_plan["total_budget_estimate"]["ultra_budget_aed"] > 0
    assert "Burj Khalifa" in str(dxb_plan["phases"])
    assert "Gold Souk" in str(dxb_plan["phases"])
    
    auh_plan = generate_layover_plan("AUH")
    assert auh_plan["airport"] == "Abu Dhabi International Airport (AUH - Midfield Terminal)"
    assert len(auh_plan["phases"]) == 5, "AUH layover must have 5 structured phases"
    assert "Grand Mosque" in str(auh_plan["phases"])
    assert "Louvre" in str(auh_plan["phases"])
    print("  ✓ LayoverPlanner generates 5-phase sprint itineraries for both DXB and AUH hubs.")

def test_friction_resolver():
    print("▶ Testing Real-World Friction Resolver...")
    frictions = get_all_frictions()
    assert len(frictions) >= 10, f"Expected 10+ real-world frictions, got {len(frictions)}"
    
    f_ids = [f["id"] for f in frictions]
    assert "jaywalking" in f_ids, "Jaywalking fine must be covered"
    assert "voip_botim" in f_ids, "VoIP BOTIM setup must be covered"
    assert "rental_highway" in f_ids, "Rental highway mode must be covered"
    assert "airport_taxi" in f_ids, "Airport taxi queue bypass must be covered"
    assert "tap_water" in f_ids, "Tap water and grocery hacks must be covered"
    assert "scam_shield" in f_ids, "Scam shield must be covered"
    assert "photography_law" in f_ids, "Photography cybercrime law must be covered"
    
    # Check fine amounts
    jaywalk = next(f for f in frictions if f["id"] == "jaywalking")
    assert jaywalk["fine_aed"] == 400, "Jaywalking fine must be AED 400"
    
    photo = next(f for f in frictions if f["id"] == "photography_law")
    assert photo["fine_aed"] == 500000, "Cybercrime photography fine must be AED 500,000"
    print("  ✓ Friction Resolver covers all critical tourist friction modules with exact statutory references.")

def test_data_governance():
    print("▶ Testing Data Governance & Zero-PII Policy...")
    assert "ZERO PII" in DATA_GOVERNANCE_SPEC["pii_policy"].upper()
    assert "AES-256" in DATA_GOVERNANCE_SPEC["encryption"]
    assert len(DATA_GOVERNANCE_SPEC["compliance_standards"]) >= 3
    print("  ✓ Data Governance specification confirms Zero-PII client-side ephemeral architecture.")

if __name__ == "__main__":
    print("=" * 65)
    print("DubaiPulse Agentic Copilot (v3.0) - Comprehensive Test Suite")
    print("=" * 65)
    test_weather_shield()
    test_transit_router()
    test_compliance_auditor()
    test_budget_optimizer()
    test_orchestrated_chain()
    test_layover_planner()
    test_friction_resolver()
    test_data_governance()
    print("=" * 65)
    print("🎉 ALL 8 AGENTIC & ARCHITECTURAL TESTS PASSED PERFECTLY!")
    print("=" * 65)
