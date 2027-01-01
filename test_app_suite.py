import sys
import catalog_data
import dubai_mall_data
import eateries_data
import government_data

sys.stdout.reconfigure(encoding='utf-8')

# 1. Test Catalog
print(f"[TEST 1] Catalog Count: {len(catalog_data.CATALOG)} spots")
assert len(catalog_data.CATALOG) == 320, "Catalog count must be 320"

# 2. Test Dubai Mall Data
print(f"[TEST 2] Dubai Mall Paid: {len(dubai_mall_data.DUBAI_MALL_PAID_ATTRACTIONS)} attractions")
print(f"[TEST 2] Dubai Mall Free: {len(dubai_mall_data.DUBAI_MALL_FREE_HIGHLIGHTS)} highlights")
print(f"[TEST 2] Dubai Mall Floors: {len(dubai_mall_data.DUBAI_MALL_FLOORS)} levels")

# 3. Test Nearby Eateries
print(f"[TEST 3] Nearby Eateries: {len(eateries_data.NEARBY_EATERIES)} eateries")
assert len(eateries_data.NEARBY_EATERIES) == 150, "Eateries count must be 150"

# 4. Test Dietary Filters
veg_eats = [e for e in eateries_data.NEARBY_EATERIES if e['dietary'] == 'Strictly Vegetarian']
print(f"[TEST 4] Strictly Vegetarian Eateries: {len(veg_eats)} venues")

# 5. Test Fast Food Chains
chains = ["McDonald's", "KFC", "Subway", "Hardee's", "Al Baik"]
fast_food = [e for e in eateries_data.NEARBY_EATERIES if any(c in e['eatery'] for c in chains)]
print(f"[TEST 5] Global/Regional Fast-Food Chains: {len(fast_food)} venues")

# 6. Test Emirates Coverage in Eateries
emirates_covered = sorted(list(set(e['emirate'] for e in eateries_data.NEARBY_EATERIES)))
print(f"[TEST 6] Emirates with Eateries: {len(emirates_covered)} / 7 -> {emirates_covered}")
assert len(emirates_covered) == 7, "All 7 Emirates must be covered"

# 7. Check spot-to-eatery cross links
linked_spots = 0
for s in catalog_data.CATALOG:
    matches = [
        e for e in eateries_data.NEARBY_EATERIES
        if e['emirate'] == s['emirate'] and (
            s['name'].lower() in e['landmark'].lower()
            or e['landmark'].lower() in s['name'].lower()
            or ("Dubai Mall" in s['name'] and "Dubai Mall" in e['landmark'])
            or ("Burj Khalifa" in s['name'] and "Burj Khalifa" in e['landmark'])
        )
    ]
    if matches:
        linked_spots += 1
print(f"[TEST 7] Spots with Cross-Linked Nearby Eateries: {linked_spots} attractions")

# 8. Test Government Entities
gov_entities = government_data.GOVERNMENT_ENTITIES
print(f"[TEST 8] Official Tourism Authorities Covered: {len(gov_entities)} Emirates")
assert len(gov_entities) == 7, "All 7 Emirates must have official tourism authorities"

# 9. Test Government Promotions & Passes
gov_promos = government_data.GOVERNMENT_PROMOTIONS
print(f"[TEST 9] Active Government Tourist Passes & Deals: {len(gov_promos)} schemes")
assert len(gov_promos) >= 7, "Must have all 7 major official pass schemes"

# 10. Test Official Government Advisories
gov_adv = government_data.GOVERNMENT_ADVISORIES
print(f"[TEST 10] Official Government Legal & Safety Decrees: {len(gov_adv)} categories")
assert len(gov_adv) >= 7, "Must have all 7 major advisory categories"

# 11. Test Venue Intel Generator
sample_spots = [
    ("Burj Khalifa (At The Top Level 124 & 125)", "Dubai"),
    ("Sheikh Zayed Grand Mosque", "Abu Dhabi"),
    ("Wadi Shawka Pools & Dam Trail", "Ras Al Khaimah"),
    ("Rain Room Sharjah", "Sharjah")
]
for name, em in sample_spots:
    intel = government_data.get_attraction_government_intel(name, em)
    assert intel["authority"], f"Missing authority for {name}"
    assert intel["advisory"], f"Missing advisory for {name}"
    assert len(intel["passes"]) > 0, f"Missing passes for {name}"
print(f"[TEST 11] Venue-by-Venue Government Intel Generator: Verified across sample attractions")

print("\n>>> ALL 11 SYSTEM & GOVERNMENT DATA TESTS PASSED SUCCESSFULLY! <<<")
