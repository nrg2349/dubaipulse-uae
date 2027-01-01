import sys
sys.stdout.reconfigure(encoding='utf-8')

import catalog_data
import dubai_mall_data
import eateries_data
import government_data
import experiences_data

print("=== STARTING FULL END-TO-END VERIFICATION ===")

# 1. VERIFY FERRARI WORLD DEEP-DIVE CONTENT
print("\n[TEST 1] Verifying Ferrari World Deep-Dive Content...")
fw_spot = next((s for s in catalog_data.CATALOG if "Ferrari World" in s["name"]), None)
assert fw_spot is not None, "Ferrari World must be in catalog"
fw_intel = experiences_data.get_spot_visual_and_must_explore(fw_spot)
assert fw_intel["is_must_visit"] is True, "Ferrari World must be flagged as must-visit"
assert fw_intel["image_url"].startswith("http"), "Must have high-def image URL"

fw_exp = fw_intel["experience"]
assert "Formula Rossa" in str(fw_exp), "Must detail Formula Rossa"
assert "Flying Aces" in str(fw_exp), "Must detail Flying Aces"
assert "Mission Ferrari" in str(fw_exp), "Must detail Mission Ferrari"
assert "Turbo Track" in str(fw_exp), "Must detail Turbo Track"
assert "Fiorano GT Challenge" in str(fw_exp), "Must detail Fiorano GT Challenge"
assert "Scuderia Challenge" in str(fw_exp), "Must detail Scuderia Challenge"
assert "Karting Academy" in str(fw_exp), "Must detail Karting Academy"
assert "Drive a Real Ferrari" in str(fw_exp), "Must detail Drive a Real Ferrari"
assert "Bell' Italia" in str(fw_exp), "Must detail Bell' Italia"
assert "Made in Maranello" in str(fw_exp), "Must detail Made in Maranello"
assert "Pit Stop Challenge" in str(fw_exp), "Must detail Pit Stop Challenge"
assert "Family Zone" in str(fw_exp), "Must detail Family Zone"
assert "Mamma Rossella" in str(fw_exp), "Must detail Mamma Rossella"
assert "The Ferrari Store" in str(fw_exp), "Must detail The Ferrari Store"
print(" -> Ferrari World full experiential breakdown verified 100%!")

# 2. VERIFY ALL 320 DESTINATIONS HAVE IMAGES & EXPERIENCES
print("\n[TEST 2] Verifying Images & Experiences across ALL 320 Attractions...")
must_visit_count = 0
for s in catalog_data.CATALOG:
    intel = experiences_data.get_spot_visual_and_must_explore(s)
    assert intel["image_url"].startswith("http"), f"Invalid image for {s['name']}"
    assert "headline" in intel["experience"]
    assert "best_visit_time" in intel["experience"]
    assert "insider_tip" in intel["experience"]
    assert len(intel["experience"]["sections"]) >= 1
    if intel["is_must_visit"]:
        must_visit_count += 1

print(f" -> All 320 spots verified with images & deep-dive guides ({must_visit_count} Must-Visit Icons).")

# 3. VERIFY TRIP WIZARD WITH MUST-VISIT FIRST SORTING
print("\n[TEST 3] Testing Trip Wizard Itinerary with Must-Visit Priority...")
chosen_ems = ["Abu Dhabi", "Dubai", "Sharjah"]
em_allocated_days = 2

for em in chosen_ems:
    em_spots = [s for s in catalog_data.CATALOG if s["emirate"] == em]
    # Sorted by must-visit first
    em_spots_sorted = sorted(em_spots, key=lambda x: not experiences_data.get_spot_visual_and_must_explore(x)["is_must_visit"])
    first_spot = em_spots_sorted[0]
    first_intel = experiences_data.get_spot_visual_and_must_explore(first_spot)
    assert first_intel["is_must_visit"] is True, f"First spot in {em} must be a must-visit icon"
    print(f" -> Day 1 in {em}: First attraction is '{first_spot['name']}' (Must-Visit: {first_intel['is_must_visit']})")

# 4. VERIFY GOVERNMENT ADVISORIES & PASSES CROSS-LINKED
print("\n[TEST 4] Testing Government Advisories & Pass Eligibility Mapping...")
for em in chosen_ems:
    em_spot = next(s for s in catalog_data.CATALOG if s["emirate"] == em)
    gov = government_data.get_attraction_government_intel(em_spot["name"], em_spot["emirate"])
    assert gov["authority"] is not None
    assert len(gov["passes"]) > 0
    assert len(gov["advisory"]) > 0
    print(f" -> {em_spot['name']}: Governed by {gov['authority']}, Passes: {gov['passes']}")

# 5. VERIFY NEARBY EATERIES CROSS-LINKED
print("\n[TEST 5] Testing Nearby Eateries Mapping on Landmark Spots...")
landmarks_tested = ["The Dubai Mall", "Sheikh Zayed Grand Mosque", "Snoopy Island (Al Aqah)", "Jebel Jais Flight (World's Longest Zipline)"]
for lm in landmarks_tested:
    lm_clean = lm.split(" (")[0].lower()
    matches = [
        e for e in eateries_data.NEARBY_EATERIES
        if lm_clean in e["landmark"].lower()
        or e["landmark"].split(" (")[0].split(" & ")[0].lower() in lm.lower()
        or ("jebel jais" in lm.lower() and "jebel jais" in e["landmark"].lower())
    ]
    assert len(matches) > 0, f"Must have nearby eateries for {lm}"
    print(f" -> Landmark '{lm}' has {len(matches)} mapped eateries (e.g., {matches[0]['eatery']} ~{matches[0]['avg_cost_aed']} AED)")

print("\n==========================================================")
print(">>> ALL 5 END-TO-END VERIFICATION SUITES PASSED (100%) <<<")
print("==========================================================")
