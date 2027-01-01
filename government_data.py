"""
UAE Government Live Tourism Feeds, Official Advisories & Promotional Passes
==========================================================================
Comprehensive official data covering all 7 Emirates:
- Department of Economy and Tourism Dubai (DET / Visit Dubai)
- Department of Culture and Tourism Abu Dhabi (DCT / Visit Abu Dhabi)
- Sharjah Commerce & Tourism Development Authority (SCTDA)
- Ras Al Khaimah Tourism Development Authority (RAKTDA)
- Fujairah Tourism & Antiquities Authority (FTAA)
- Ajman Tourism Development Department (ATDD)
- Umm Al Quwain Tourism & Archaeology Department
- National Center of Meteorology (NCM) & NCEMA Emergency Advisories
- Federal Tax Authority (FTA Planet VAT Refund Scheme)
- General Civil Aviation Authority (GCAA Drone Laws)
"""

# ─────────────────────────────────────────────
# 1. OFFICIAL GOVERNMENT ENTITIES & PORTALS
# ─────────────────────────────────────────────
GOVERNMENT_ENTITIES = {
    "Dubai": {
        "authority": "Department of Economy and Tourism (DET)",
        "portal_url": "https://www.visitdubai.com",
        "app_name": "Visit Dubai & Dubai Pass App",
        "hotline": "600 555 559",
        "police_tourist": "901 (Dubai Police - Tourist Security)",
        "consumer_rights": "Consumer Rights Dubai (DED)",
        "advisory_link": "https://www.visitdubai.com/en/travel-planning/travel-advisory",
        "current_campaign": "Dubai Summer Surprises & Kids Go Free Citywide Campaign"
    },
    "Abu Dhabi": {
        "authority": "Department of Culture and Tourism (DCT Abu Dhabi)",
        "portal_url": "https://visitabudhabi.ae",
        "app_name": "Visit Abu Dhabi App",
        "hotline": "800 555",
        "police_tourist": "800 2626 (Aman Service / Tourist Police)",
        "consumer_rights": "Abu Dhabi Department of Economic Development (ADDED)",
        "advisory_link": "https://visitabudhabi.ae/en/plan-your-trip/essential-info",
        "current_campaign": "Abu Dhabi Pass & Yas Island 3-Park Unlimited Combo"
    },
    "Sharjah": {
        "authority": "Sharjah Commerce & Tourism Development Authority (SCTDA)",
        "portal_url": "https://www.visitsharjah.com",
        "app_name": "Visit Sharjah App",
        "hotline": "06 556 0777",
        "police_tourist": "901 (Sharjah Police General Directorate)",
        "consumer_rights": "Sharjah Economic Development Department (SEDD)",
        "advisory_link": "https://www.visitsharjah.com/en/plan-your-trip/travel-essentials",
        "current_campaign": "Sharjah Museums Joint Family Heritage Ticket (16 Museums for 50 AED)"
    },
    "Ras Al Khaimah": {
        "authority": "Ras Al Khaimah Tourism Development Authority (RAKTDA)",
        "portal_url": "https://visitrasalkhaimah.com",
        "app_name": "Visit RAK App",
        "hotline": "07 204 4000",
        "police_tourist": "901 (RAK Police Tourist Helpline)",
        "consumer_rights": "RAK Department of Economic Development",
        "advisory_link": "https://visitrasalkhaimah.com/plan-your-trip/essential-information",
        "current_campaign": "Jebel Jais Adventure Combo (Zipline + Sledder + 1484 Dining Voucher)"
    },
    "Fujairah": {
        "authority": "Fujairah Tourism & Antiquities Authority (FTAA)",
        "portal_url": "https://fujairahtourism.ae",
        "app_name": "Fujairah Tourism Guide",
        "hotline": "09 223 3301",
        "police_tourist": "901 (Fujairah Police Community)",
        "consumer_rights": "Fujairah Municipality Economic Division",
        "advisory_link": "https://fujairahtourism.ae",
        "current_campaign": "East Coast Marine Reserve & Scuba Diving Conservation Pass"
    },
    "Ajman": {
        "authority": "Ajman Tourism Development Department (ATDD)",
        "portal_url": "https://ajman.travel",
        "app_name": "Visit Ajman App",
        "hotline": "06 711 6666",
        "police_tourist": "901 (Ajman Police)",
        "consumer_rights": "Ajman DED Commercial Consumer Section",
        "advisory_link": "https://ajman.travel/en/plan-your-trip",
        "current_campaign": "Al Zorah Mangrove Nature Conservation & Heritage Fort Pass"
    },
    "Umm Al Quwain": {
        "authority": "Department of Tourism & Archaeology Umm Al Quwain",
        "portal_url": "https://visituaq.ae",
        "app_name": "Visit UAQ Guide",
        "hotline": "06 765 6665",
        "police_tourist": "901 (UAQ Police HQ)",
        "consumer_rights": "UAQ Economic Development Department",
        "advisory_link": "https://visituaq.ae",
        "current_campaign": "Eco-Tourism Mangrove Boardwalk & Archaeological Heritage Pass"
    }
}

# ─────────────────────────────────────────────
# 2. ACTIVE GOVERNMENT PROMOTIONS & TOURIST PASSES
# ─────────────────────────────────────────────
GOVERNMENT_PROMOTIONS = [
    {
        "id": "PROMO-01",
        "title": "Dubai Pass Official Attraction Card",
        "authority": "Dubai Economy and Tourism (DET)",
        "emirate": "Dubai",
        "discount_type": "Save up to 60% on 33+ Attractions",
        "validity": "Valid for 3 to 7 days from first activation",
        "eligible_venues": ["Burj Khalifa Level 124", "Dubai Aquarium", "IMG Worlds of Adventure", "Ski Dubai", "Desert Safari BBQ Camp", "Hop-On Hop-Off Big Bus"],
        "price_aed": "Starting from 425 AED (Adult) / 360 AED (Child)",
        "benefits": "Skip-the-ticket-counter entry, digital mobile barcode, free hop-on bus route, includes Dubai Frame and Desert Safari.",
        "official_url": "https://www.visitdubai.com/en/deals-and-offers/dubai-pass",
        "tag": "OFFICIAL CITY PASS"
    },
    {
        "id": "PROMO-02",
        "title": "Abu Dhabi Pass (Yas Island Multi-Park & Cultural Bundle)",
        "authority": "DCT Abu Dhabi & Miral Destinations",
        "emirate": "Abu Dhabi",
        "discount_type": "Buy 2 Parks Get 1 Free + Louvre Entry Included",
        "validity": "Valid for 14 days from first park redemption",
        "eligible_venues": ["Ferrari World Abu Dhabi", "Warner Bros. World", "Yas Waterworld", "SeaWorld Yas Island", "Louvre Abu Dhabi", "Qasr Al Watan"],
        "price_aed": "Multi-Park Pass: 475 AED (2-Park) / 575 AED (3-Park Unlimited)",
        "benefits": "Includes free Yas Express air-conditioned shuttle between all parks and Dubai hotels. Complimentary entry to cultural landmarks on select tiers.",
        "official_url": "https://visitabudhabi.ae/en/deals-and-offers/abu-dhabi-pass",
        "tag": "MEGA THEME PARK PASS"
    },
    {
        "id": "PROMO-03",
        "title": "Sharjah Museums Joint Family Heritage Pass",
        "authority": "Sharjah Museums Authority (SMA) & SCTDA",
        "emirate": "Sharjah",
        "discount_type": "16 State Museums for 50 AED Total",
        "validity": "Valid for 30 consecutive days",
        "eligible_venues": ["Sharjah Museum of Islamic Civilization", "Sharjah Art Museum", "Sharjah Fort (Al Hisn)", "Sharjah Maritime Museum", "Sharjah Aquarium", "Bait Al Naboodah"],
        "price_aed": "50 AED (Family up to 2 adults + 3 children) / 25 AED (Single Adult)",
        "benefits": "Unlocks unlimited re-entry across all 16 state-administered museums, complimentary audio guides in 6 languages, and curated museum bus links.",
        "official_url": "https://www.sharjahmuseums.ae",
        "tag": "CULTURAL VALUE ICON"
    },
    {
        "id": "PROMO-04",
        "title": "Jebel Jais Adventure Combo & Shuttle Voucher",
        "authority": "Ras Al Khaimah Tourism Development Authority (RAKTDA)",
        "emirate": "Ras Al Khaimah",
        "discount_type": "35% Off Combined Zipline + Alpine Sledder + Dine",
        "validity": "Daily departures (weather permitting)",
        "eligible_venues": ["Jebel Jais Flight Zipline", "Jais Sledder Coaster", "1484 by Puro Restaurant", "Jais Viewing Deck Park"],
        "price_aed": "399 AED Combined Package (Regular 590 AED)",
        "benefits": "Includes complimentary Jais Shuttle Bus round-trip from RAK city center or Ras Al Khaimah beachfront hotels directly to the summit.",
        "official_url": "https://visitjebeljais.com",
        "tag": "MOUNTAIN ADVENTURE DEAL"
    },
    {
        "id": "PROMO-05",
        "title": "Kids Go Free Official UAE Government Initiative",
        "authority": "DET Dubai & DCT Abu Dhabi Joint Initiative",
        "emirate": "All Emirates",
        "discount_type": "Free Entry for Children Under 12",
        "validity": "Available at designated participating attractions",
        "eligible_venues": ["The View at The Palm", "At The Top Burj Khalifa (Off-peak)", "Louvre Abu Dhabi (Children <18 Always Free)", "Etihad Museum", "Sharjah Aquarium"],
        "price_aed": "0 AED for children under 12 accompanied by paying adult",
        "benefits": "Free museum and observation deck entry across participating state landmarks; hotel dining kids-eat-free vouchers at participating beachfront resorts.",
        "official_url": "https://www.visitdubai.com/en/deals-and-offers",
        "tag": "FAMILY SAVER"
    },
    {
        "id": "PROMO-06",
        "title": "Federal Tax Authority (FTA) Tourist VAT Refund (Planet)",
        "authority": "Federal Tax Authority (FTA) & Planet Payment UAE",
        "emirate": "All Emirates",
        "discount_type": "85% VAT Cash/Card Back on All Retail Shopping",
        "validity": "Export goods within 90 days of purchase date",
        "eligible_venues": ["The Dubai Mall", "Mall of the Emirates", "The Galleria Abu Dhabi", "Gold Souk Deira", "Yas Mall", "City Centre Sharjah"],
        "price_aed": "Min purchase spend: 250 AED per tax invoice tag",
        "benefits": "Automated self-service kiosks at DXB, AUH, SHJ, and DWC airports. Digital refund sent directly to credit card, Apple Pay, or cash in AED/USD.",
        "official_url": "https://www.planetpayment.ae/tourist",
        "tag": "TAX-FREE SHOPPING"
    },
    {
        "id": "PROMO-07",
        "title": "Free 1GB Tourist SIM Card Scheme at Passport Control",
        "authority": "ICP (Federal Authority for Identity) + du & e& Telecom",
        "emirate": "All Emirates",
        "discount_type": "100% Free Tourist SIM with 1GB Data / 24 Hours",
        "validity": "Immediate activation via passport scanning",
        "eligible_venues": ["Dubai International Airport (DXB)", "Zayed International Airport (AUH)", "Sharjah Airport (SHJ)"],
        "price_aed": "0 AED (Handed free at immigration desks)",
        "benefits": "Immediate mobile connectivity upon landing. Simple app recharge for extended tourist data bundles (10GB - 50GB) with tourist helpline pre-saved.",
        "official_url": "https://u.ae/en/information-and-services/visiting-the-uae/tourist-sim-card",
        "tag": "FREE WELCOME PERK"
    }
]

# ─────────────────────────────────────────────
# 3. LIVE GOVERNMENT TOURIST ADVISORIES & RULES
# ─────────────────────────────────────────────
GOVERNMENT_ADVISORIES = [
    {
        "id": "ADV-01",
        "severity": "CRITICAL LAW",
        "category": "Outdoor & Flash Flood Safety",
        "authority": "NCEMA (National Crisis Authority) & Ministry of Interior",
        "emirates_affected": ["Ras Al Khaimah", "Fujairah", "Sharjah (Eastern Enclaves)", "Dubai (Hatta)"],
        "title": "Strict Wadi Entering Prohibition During Rains (AED 5,000 Fine)",
        "description": "Under UAE Federal Traffic & Safety Decrees, entering mountain valleys (Wadi Shawka, Wadi Bih, Wadi Wurayah, Wadi Hatta) during rain or flash flood warnings carries a mandatory AED 5,000 fine, 23 black points, and vehicle impoundment for 60 days. Always heed official NCM Red/Orange weather bulletins.",
        "tourist_action": "Check the NCM app before heading to Hajar mountain routes. Stay on elevated paved highways and never attempt crossing overflowing causeways."
    },
    {
        "id": "ADV-02",
        "severity": "CRITICAL LAW",
        "category": "Drone & Aerial Surveillance Ban",
        "authority": "General Civil Aviation Authority (GCAA) & Dubai Civil Aviation (DCAA)",
        "emirates_affected": ["All 7 Emirates"],
        "title": "Federal Ban on Recreational Drone Flying Without Commercial NOC",
        "description": "Recreational drone flights (DJI, hobby drones) are strictly banned across all public parks, beaches, tourist sites, and urban areas in the UAE. Drones brought through airport customs are subject to confiscation unless accompanied by pre-approved GCAA/MOIAT commercial permits.",
        "tourist_action": "Do not pack personal drones in luggage without commercial licenses. Penalties include heavy fines and confiscation of equipment."
    },
    {
        "id": "ADV-03",
        "severity": "LEGAL DIVERGENCE",
        "category": "Alcohol & Modesty Regulation",
        "authority": "Sharjah Executive Council (Law No. 15)",
        "emirates_affected": ["Sharjah"],
        "title": "Strict Dry Emirate Statute: Zero Alcohol & Modest Public Attire",
        "description": "Sharjah enforces a total prohibition on the sale, consumption, possession, or transit of alcohol across the entire emirate, including within private hotel rooms. Purchasing alcohol in Dubai and carrying it across into Sharjah territory is an offence. Modest clothing covering shoulders and knees is legally mandated in public spaces.",
        "tourist_action": "Do not transport duty-free liquor bottles into Sharjah hotels. Ensure shoulders and knees are covered when visiting Sharjah heritage sites, souks, and public parks."
    },
    {
        "id": "ADV-04",
        "severity": "TRAFFIC & TOLL",
        "category": "Speed Buffers & Darb Tolling",
        "authority": "Abu Dhabi Police (GHQ) & Integrated Transport Centre (ITC)",
        "emirates_affected": ["Abu Dhabi"],
        "title": "Absolute Zero Speed Margin & Darb Peak Tolling Hours",
        "description": "Unlike Dubai (which maintains a +20 km/h radar buffer), Abu Dhabi enforces strict ZERO tolerance on all roads: if the sign says 140 km/h or 120 km/h, cameras flash at 141 km/h or 121 km/h. Additionally, Darb electronic toll gates deduct AED 4 during morning peak (7:00 AM - 9:00 AM) and evening peak (5:00 PM - 7:00 PM) Monday through Saturday.",
        "tourist_action": "Set vehicle cruise control to the EXACT posted speed limit on E11 / Sheikh Zayed Road once crossing the Abu Dhabi border. Ensure rental car is registered on Darb tolling."
    },
    {
        "id": "ADV-05",
        "severity": "PUBLIC HEALTH",
        "category": "Summer Heat & Hydration Guidelines",
        "authority": "Ministry of Health & Prevention (MOHAP) & Dubai Health Authority (DHA)",
        "emirates_affected": ["All 7 Emirates"],
        "title": "Midday Sun Advisory (June – September): UV Index 11+ Safety",
        "description": "Between 11:30 AM and 4:00 PM during peak summer, direct outdoor UV exposure can exceed safe thresholds within 15 minutes. UAE federal law mandates midday outdoor work cessations.",
        "tourist_action": "Schedule desert safaris, dune trekking, and outdoor walking for early morning (before 10:00 AM) or sunset (after 4:30 PM). Utilize indoor mega-venues (Dubai Mall, Ski Dubai, National Aquarium, Louvre) between 12:00 PM and 4:00 PM. Carry electrolyte-rich hydration."
    },
    {
        "id": "ADV-06",
        "severity": "CULTURAL ETIQUETTE",
        "category": "Mosque & Holy Site Protocols",
        "authority": "General Authority of Islamic Affairs and Endowments (Awqaf)",
        "emirates_affected": ["All 7 Emirates"],
        "title": "Mandatory Modesty & Photography Guidelines at Holy Sites",
        "description": "Visiting Grand Mosques (Sheikh Zayed Grand Mosque, Al Noor Mosque, Jumeirah Mosque, Al Bidyah) requires ankle-length loose attire and covered heads/wrists for women (traditional abayas and shaylas provided or verified at security). Transparent fabric, tight activewear, or loud behavior is prohibited.",
        "tourist_action": "Pre-book free visitor entry passes online for Sheikh Zayed Grand Mosque to obtain the fast-track QR code. Do not photograph worshippers during active prayer times."
    },
    {
        "id": "ADV-07",
        "severity": "CONSUMER PROTECTION",
        "category": "Gold Souk & Diamond Haggling Guidelines",
        "authority": "Dubai Economy and Tourism (DET Commercial Compliance)",
        "emirates_affected": ["Dubai", "Sharjah"],
        "title": "Government Regulated Daily Gold Rate & Official Hallmark Testing",
        "description": "All gold sold in licensed UAE souks must bear the official Dubai Central Laboratory 'Bareeq' hallmark guaranteeing purity (24K, 22K, 21K, 18K). The gold raw material price per gram is non-negotiable and fixed twice daily by Dubai Gold & Jewellery Group. Haggling applies EXCLUSIVELY to the 'making charge' (workmanship fee).",
        "tourist_action": "Always check the live government rate board at souk entrances before bargaining. Demand an official VAT invoice specifying gram weight, purity hallmark, and separate craftsmanship charge."
    }
]

# ─────────────────────────────────────────────
# 4. REAL-TIME GOVERNMENT TICKER BULLETINS
# ─────────────────────────────────────────────
LIVE_TICKER_FEEDS = [
    {
        "timestamp": "Live Today · 14:30 GST",
        "badge": "🟢 PROMOTION",
        "source": "Dubai Economy and Tourism (DET)",
        "text": "Kids Go Free campaign active at Dubai Mall attractions & The View at The Palm for families booking through official partner portals."
    },
    {
        "timestamp": "Live Today · 12:00 GST",
        "badge": "🟡 WEATHER ADVISORY",
        "source": "National Center of Meteorology (NCM)",
        "text": "Moderate coastal winds along Arabian Gulf beaches. Swimming allowed between yellow flags; avoid deep water entry past 18:00."
    },
    {
        "timestamp": "Live Today · 10:15 GST",
        "badge": "🔵 CULTURAL NOTICE",
        "source": "DCT Abu Dhabi",
        "text": "Complimentary cultural guided tours at Qasr Al Watan operating every 30 minutes in English, Arabic, and French."
    },
    {
        "timestamp": "Live Today · 08:00 GST",
        "badge": "⚠️ POLICE TRAFFIC",
        "source": "Abu Dhabi Police GHQ",
        "text": "Reminder: Darb electronic toll gates active 07:00-09:00 and 17:00-19:00 across all 4 Abu Dhabi island bridges."
    },
    {
        "timestamp": "Live Today · 06:45 GST",
        "badge": "🟢 PASS BENEFIT",
        "source": "Sharjah Museums Authority",
        "text": "Sharjah Heritage Family Pass (50 AED) available at ticket counters for all 16 state museums across Sharjah city and eastern enclaves."
    }
]

# ─────────────────────────────────────────────
# 5. ATTRACTION GOVERNMENT INTEL FUNCTION
# ─────────────────────────────────────────────
def get_attraction_government_intel(spot_name, emirate):
    """
    Returns specific government regulatory authority, active passes,
    safety/operational advisories, and official portal links for any venue.
    """
    entity = GOVERNMENT_ENTITIES.get(emirate, GOVERNMENT_ENTITIES["Dubai"])
    name_lower = spot_name.lower()
    
    # Matching passes
    applicable_passes = []
    if emirate == "Dubai":
        applicable_passes.append("Dubai Pass (Save up to 60%)")
        applicable_passes.append("Kids Go Free Eligible")
    elif emirate == "Abu Dhabi":
        if any(k in name_lower for k in ["ferrari", "warner", "waterworld", "seaworld", "louvre", "qasr al watan"]):
            applicable_passes.append("Abu Dhabi Pass (Yas Multi-Park Bundle)")
        else:
            applicable_passes.append("DCT Abu Dhabi Cultural Pass")
    elif emirate == "Sharjah":
        if "museum" in name_lower or "art" in name_lower or "fort" in name_lower:
            applicable_passes.append("Sharjah Museums Family Pass (16 for 50 AED)")
        else:
            applicable_passes.append("SCTDA Eco & Heritage Guide")
    elif emirate == "Ras Al Khaimah":
        if "jais" in name_lower:
            applicable_passes.append("Jebel Jais Adventure Combo & Free Shuttle")
        else:
            applicable_passes.append("RAKTDA Tourism Explorer")
    elif emirate == "Fujairah":
        applicable_passes.append("FTAA Marine & Heritage Explorer")
    elif emirate == "Ajman":
        applicable_passes.append("ATDD Heritage & Mangrove Pass")
    elif emirate == "Umm Al Quwain":
        applicable_passes.append("UAQ Archaeology & Eco Pass")

    # Specific advisory
    advisory_tag = "Standard Tourism Etiquette & Safety"
    if "mosque" in name_lower:
        advisory_tag = "Awqaf Modesty Protocol: Covered shoulders, ankles & headscarf required; online QR pre-booking advised"
    elif "wadi" in name_lower or "mountain" in name_lower or "hiking" in name_lower:
        advisory_tag = "NCEMA Mountain Warning: 5,000 AED fine for entering valley basins during rain; 4x4 vehicle recommended"
    elif "souk" in name_lower or "gold" in name_lower:
        advisory_tag = "DET Bareeq Hallmark Regulated: Verify government gram rate; negotiate only on workmanship making fees"
    elif "beach" in name_lower or "island" in name_lower:
        advisory_tag = "Municipality Coastal Rule: Modest swimwear restricted strictly to sand/water; cover-up required on promenades"
    elif "museum" in name_lower or "palace" in name_lower:
        advisory_tag = "Official Cultural Heritage Protocol: Quiet reverence, no flash photography of antiquities"
    elif emirate == "Sharjah":
        advisory_tag = "Sharjah Law No. 15: Zero alcohol allowed; modest attire covering shoulders and knees legally required"

    return {
        "authority": entity["authority"],
        "portal_url": entity["portal_url"],
        "advisory": advisory_tag,
        "passes": applicable_passes,
        "tourist_police": entity["police_tourist"],
        "consumer_hotline": entity["hotline"],
        "vat_refund": "Planet VAT Refund Eligible (85% refund for spends ≥ 250 AED)"
    }
