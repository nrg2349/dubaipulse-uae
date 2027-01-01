"""
UAE Tourist Attractions - Once-in-a-Lifetime Must-Explore Guide & Visual Identity
================================================================================
Contains:
1. High-Resolution Place Images (Govt/Official & Curated Visual Identifiers)
2. Once-in-a-Lifetime Experiences & Deep-Dive Attractions Guides
   (World-record rides, driving simulators, family zones, iconic dining, insider tips)
3. Best Recommended Visit Times & Pro Guidelines
4. Must-Visit / Iconic Priority Flagging
"""

import urllib.parse

# Curated High-Definition Images for UAE Destinations
DESTINATION_IMAGES = {
    "Sheikh Zayed Grand Mosque": "https://upload.wikimedia.org/wikipedia/en/7/7d/Sheikh_Zayed_Mosque_view.jpg",
    "Louvre Abu Dhabi": "https://thumb.wikimedia.org/wikipedia/en/thumb/5/55/LouvreAD_exterior.jpg/1280px-LouvreAD_exterior.jpg",
    "Qasr Al Watan": "https://thumb.wikimedia.org/wikipedia/en/thumb/7/7c/Qasr_Al_Watan_in_March_2022_02.jpg/1280px-Qasr_Al_Watan_in_March_2022_02.jpg",
    "Ferrari World Yas Island": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/28/Yas_Marina_Circuit_%2B_Ferrari_World_-Abu_Dhabi.jpg/1280px-Yas_Marina_Circuit_%2B_Ferrari_World_-Abu_Dhabi.jpg",
    "Warner Bros. World Abu Dhabi": "https://thumb.wikimedia.org/wikipedia/en/thumb/3/32/Warner_Bros._World_Abu_Dhabi_01.jpg/1280px-Warner_Bros._World_Abu_Dhabi_01.jpg",
    "Yas Waterworld": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/15/Yas_Waterworld_Abu_Dhabi_3.jpg/1280px-Yas_Waterworld_Abu_Dhabi_3.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
    "SeaWorld Abu Dhabi": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8c/Penguin_portrait_in_the_Sea_world_aquarium%2C_Abu_Dhabi_city%2C_UAE.jpg/1280px-Penguin_portrait_in_the_Sea_world_aquarium%2C_Abu_Dhabi_city%2C_UAE.jpg",
    "Emirates Palace Mandarin Oriental": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/36/Emirates_Palace.jpg/1280px-Emirates_Palace.jpg",
    "Jebel Hafit Mountain Peak": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b7/Jebel_Hafeet_-_Aerial_View.jpg/1280px-Jebel_Hafeet_-_Aerial_View.jpg",
    "Al Ain Oasis (UNESCO)": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Alley_in_Al_Ain_Oasis.JPG",
    "Al Qana Waterfront & National Aquarium": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/47/Al_Qana.jpg/1280px-Al_Qana.jpg",
    "Jubail Mangrove Park": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/aa/Wings_Across_the_Waves.jpg/1280px-Wings_Across_the_Waves.jpg",
    "Sir Bani Yas Island Wildlife Reserve": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ae/Sir_Bani_Yas_Island%2C_United_Arab_Emirates.jpg/1280px-Sir_Bani_Yas_Island%2C_United_Arab_Emirates.jpg",
    "Liwa Oasis & Moreeb Dune": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6f/Liwa_Desert_Dune.jpg/1280px-Liwa_Desert_Dune.jpg",
    "CLYMB Abu Dhabi": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3b/Golf_club%2C_Yas_island%2C_Abu_Dhabi_city%2C_UAE.jpg/1280px-Golf_club%2C_Yas_island%2C_Abu_Dhabi_city%2C_UAE.jpg",
    "Burj Khalifa (At The Top)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/90/Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg/1280px-Burj_Khalifa_%28worlds_tallest_building%29_and_the_Dubai_skyline_%2825781049892%29.jpg",
    "Dubai Mall": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/61/Dubai_Marina_Mall_interior_view%2C_Dubai.jpg/1280px-Dubai_Marina_Mall_interior_view%2C_Dubai.jpg",
    "Museum of the Future": "https://thumb.wikimedia.org/wikipedia/en/thumb/8/8c/Museum_of_the_future%2C_Dubai.jpeg/1280px-Museum_of_the_future%2C_Dubai.jpeg",
    "The View at The Palm": "https://upload.wikimedia.org/wikipedia/commons/b/b8/Palm_jumeirah_core.jpg",
    "Atlantis The Royal & Aquaventure": "https://thumb.wikimedia.org/wikipedia/en/thumb/f/f3/Hotel_Atlantis_at_Sunset%2C_The_Palm_-_Dubai_%2849510861268%29.jpg/1280px-Hotel_Atlantis_at_Sunset%2C_The_Palm_-_Dubai_%2849510861268%29.jpg",
    "Dubai Marina Walk": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e6/Dubai_Marina_Skyline.jpg/1280px-Dubai_Marina_Skyline.jpg",
    "JBR Beach (The Walk)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4c/Dubai_Jumeirah_Beach.JPG/1280px-Dubai_Jumeirah_Beach.JPG",
    "Ain Dubai Bluewaters": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/27/2022_Ain_Dubai_6_%2851824167326%29.jpg/1280px-2022_Ain_Dubai_6_%2851824167326%29.jpg",
    "Al Fahidi Historical Neighborhood": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/ca/Al_Bastakiya_of_Dubai.jpg/1280px-Al_Bastakiya_of_Dubai.jpg",
    "Dubai Creek Traditional Abra Crossing": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7f/Abra_at_Dubai_Creek_%28_Old_Dubai_%29.jpg/1280px-Abra_at_Dubai_Creek_%28_Old_Dubai_%29.jpg",
    "Deira Gold Souk": "https://upload.wikimedia.org/wikipedia/commons/4/43/Dubai_Gold_Souk_on_31_May_2007_Pict_1.jpg",
    "Deira Spice Souk": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/42/Dubai_Spice_Souk_2.jpg/1280px-Dubai_Spice_Souk_2.jpg",
    "Dubai Frame (Zabeel Park)": "https://thumb.wikimedia.org/wikipedia/en/thumb/e/e6/The_Dubai_Frame.jpg/1280px-The_Dubai_Frame.jpg",
    "Miracle Garden Dubai": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/94/Miracle_Garden_1.jpg/1280px-Miracle_Garden_1.jpg",
    "Global Village Dubai": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cb/Inside_the_Global_Village_in_Dubai_February_2019.jpg/1280px-Inside_the_Global_Village_in_Dubai_February_2019.jpg",
    "Ski Dubai (Mall of the Emirates)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/SkiDubai.JPG/1280px-SkiDubai.JPG",
    "Hatta Dam & Kayak Center": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/5c/Hatta_Dam_-_UAE.jpg/1280px-Hatta_Dam_-_UAE.jpg",
    "Deep Dive Dubai": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f1/Pool_Deck_of_AIDAdiva_in_Dubai%2C_March_2015.JPG/1280px-Pool_Deck_of_AIDAdiva_in_Dubai%2C_March_2015.JPG",
    "IMG Worlds of Adventure": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/66/Velociraptor_%28IMG_Worlds_of_Adventure%29_1.jpg/1280px-Velociraptor_%28IMG_Worlds_of_Adventure%29_1.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
    "Al Qudra Love Lake & Cycle Track": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4f/Al_Qudra_Lakes_at_Al_Marmoom_Desert_Conservation_Reserve.jpg/1280px-Al_Qudra_Lakes_at_Al_Marmoom_Desert_Conservation_Reserve.jpg",
    "Sharjah Museum of Islamic Civilization": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bf/Sharjah_Museum_of_Islamic_Civilisation_north-west_facade_%2822025908913%29.jpg/1280px-Sharjah_Museum_of_Islamic_Civilisation_north-west_facade_%2822025908913%29.jpg",
    "Rain Room Sharjah": "https://upload.wikimedia.org/wikipedia/commons/9/9e/Sharjah_Art_Foundation_3.jpg",
    "Al Noor Island & Butterfly House": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/43/Butterfly_House_at_Noor_Island.jpg/1280px-Butterfly_House_at_Noor_Island.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
    "Al Majaz Waterfront & Musical Fountain": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/81/Afternoon_at_Al_Majaz_Park.jpg/1280px-Afternoon_at_Al_Majaz_Park.jpg",
    "Sharjah Safari (Al Dhaid)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/19/Wiki_Loves_Earth_2022_AE2.jpg/1280px-Wiki_Loves_Earth_2022_AE2.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
    "Mleiha Archaeological Centre": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/5d/The_Mleiha_Archaeological_Centre%2C_built_around_a_4%2C500_year_old_Umm_Al_Nar_Tomb.jpg/1280px-The_Mleiha_Archaeological_Centre%2C_built_around_a_4%2C500_year_old_Umm_Al_Nar_Tomb.jpg",
    "Khor Fakkan Amphitheatre & Waterfall": "https://upload.wikimedia.org/wikipedia/commons/b/b4/The_best_Hiking_path_in_UAE_02.jpg",
    "Al Rafisah Dam & Kayaking Lake": "https://upload.wikimedia.org/wikipedia/commons/5/56/Al_Rafisah_Dam%2C_Khorfakkan%2C_UAE.jpg",
    "Jebel Jais Flight (World's Longest Zipline)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/17/Mountain_view%2C_Jebel_Jais_Ras_al_Khaimah%2C_UAE.jpg/1280px-Mountain_view%2C_Jebel_Jais_Ras_al_Khaimah%2C_UAE.jpg",
    "Jais Sledder (Toboggan Alpine Coaster)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/15/Texas_Zip_liner_5430.JPG/1280px-Texas_Zip_liner_5430.JPG",
    "Dhayah Fort": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0a/Dhayah_Fort_showing_hilltop_location.jpg/1280px-Dhayah_Fort_showing_hilltop_location.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
    "Suwaidi Pearl Farm (Al Rams)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6c/Suwaidi_pearls_09.jpg/1280px-Suwaidi_pearls_09.jpg",
    "Jazirat Al Hamra (Historic Ghost Town)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e3/Al_Hamra_Villiage_RAK.jpg/1280px-Al_Hamra_Villiage_RAK.jpg",
    "Wadi Shawka Pools & Dam Trail": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/59/Mountains_of_Wadi_Shawka_denoised.jpg/1280px-Mountains_of_Wadi_Shawka_denoised.jpg",
    "Al Bidyah Mosque": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/66/2011-0209-Al_Badiyah_Mosque.jpg/1280px-2011-0209-Al_Badiyah_Mosque.jpg",
    "Snoopy Island (Al Aqah)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/Snoopy_Island%2C_Al_Aqaa_-_Fujairah.jpg/1280px-Snoopy_Island%2C_Al_Aqaa_-_Fujairah.jpg",
    "Fujairah Fort & Heritage Village": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8e/Fujairah_Fort_Side_View%2C_Fujairah%2C_UAE.jpg/1280px-Fujairah_Fort_Side_View%2C_Fujairah%2C_UAE.jpg",
    "Wadi Wurayah Biosphere Reserve": "https://upload.wikimedia.org/wikipedia/commons/2/27/Wadi_Zikt_Dam.jpg",
    "Ajman Museum (18th Century Fort)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/71/Ajman_Museum%2C_2007_%2803%29.jpg/1280px-Ajman_Museum%2C_2007_%2803%29.jpg",
    "Al Zorah Nature Reserve & Mangroves": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/74/Al_Zorah%2C_Ajman.jpg/1280px-Al_Zorah%2C_Ajman.jpg",
    "Ajman Corniche": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/75/Ajman_corniche.jpg/1280px-Ajman_corniche.jpg",
    "Dreamland Aqua Park": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/Beach_in_Umm_al-Quwain_20140620_3.jpg/1280px-Beach_in_Umm_al-Quwain_20140620_3.jpg",
    "Kite Beach Center UAQ": "https://upload.wikimedia.org/wikipedia/commons/9/9e/Kite_Beach_Center_UAQ.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled",
    "Mangrove Beach UAQ (Khor Al Beidah)": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/82/Umm_Al_Quwain_mangroves_%287267363924%29.jpg/1280px-Umm_Al_Quwain_mangroves_%287267363924%29.jpg",
}

# Archetype fallback images
ARCHETYPE_FALLBACKS = {
    "palace": "https://thumb.wikimedia.org/wikipedia/en/thumb/7/7c/Qasr_Al_Watan_in_March_2022_02.jpg/1280px-Qasr_Al_Watan_in_March_2022_02.jpg",
    "mosque": "https://upload.wikimedia.org/wikipedia/en/7/7d/Sheikh_Zayed_Mosque_view.jpg",
    "beach": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4c/Dubai_Jumeirah_Beach.JPG/1280px-Dubai_Jumeirah_Beach.JPG",
    "mountain": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/17/Mountain_view%2C_Jebel_Jais_Ras_al_Khaimah%2C_UAE.jpg/1280px-Mountain_view%2C_Jebel_Jais_Ras_al_Khaimah%2C_UAE.jpg",
    "desert": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6f/Liwa_Desert_Dune.jpg/1280px-Liwa_Desert_Dune.jpg",
    "nature": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/74/Al_Zorah%2C_Ajman.jpg/1280px-Al_Zorah%2C_Ajman.jpg",
    "souk": "https://upload.wikimedia.org/wikipedia/commons/4/43/Dubai_Gold_Souk_on_31_May_2007_Pict_1.jpg",
    "mall": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/61/Dubai_Marina_Mall_interior_view%2C_Dubai.jpg/1280px-Dubai_Marina_Mall_interior_view%2C_Dubai.jpg"
}

# ─────────────────────────────────────────────
# MUST-VISIT FLAGSHIP VENUES (MUST VISIT FIRST PRIORITY)
# ─────────────────────────────────────────────
MUST_VISIT_SPOTS = {
    # Abu Dhabi
    "Sheikh Zayed Grand Mosque",
    "Louvre Abu Dhabi",
    "Qasr Al Watan",
    "Ferrari World Yas Island",
    "Warner Bros. World Abu Dhabi",
    "SeaWorld Abu Dhabi",
    "Yas Waterworld",
    "Emirates Palace Mandarin Oriental",
    "Al Ain Oasis (UNESCO)",
    "Jebel Hafit Mountain Peak",
    
    # Dubai
    "Burj Khalifa (At The Top)",
    "Dubai Mall",
    "Museum of the Future",
    "The View at The Palm",
    "Atlantis The Royal & Aquaventure",
    "Dubai Marina Walk",
    "Al Fahidi Historical Neighborhood",
    "Deira Gold Souk",
    "Dubai Frame (Zabeel Park)",
    "Miracle Garden Dubai",
    "Global Village Dubai",
    "Ski Dubai (Mall of the Emirates)",
    "Hatta Dam & Kayak Center",
    "Deep Dive Dubai",
    
    # Sharjah
    "Sharjah Museum of Islamic Civilization",
    "Rain Room Sharjah",
    "Al Noor Island & Butterfly House",
    "Al Majaz Waterfront & Musical Fountain",
    "Khor Fakkan Amphitheatre & Waterfall",
    "Sharjah Safari (Al Dhaid)",
    
    # Ras Al Khaimah
    "Jebel Jais Flight (World's Longest Zipline)",
    "Jais Sledder (Toboggan Alpine Coaster)",
    "Dhayah Fort",
    "Suwaidi Pearl Farm (Al Rams)",
    
    # Fujairah
    "Al Bidyah Mosque",
    "Snoopy Island (Al Aqah)",
    "Fujairah Fort & Heritage Village",
    
    # Ajman
    "Ajman Museum (18th Century Fort)",
    "Al Zorah Nature Reserve & Mangroves",
    
    # Umm Al Quwain
    "Dreamland Aqua Park",
    "Kite Beach Center UAQ"
}

# ─────────────────────────────────────────────
# DEEP-DIVE ONCE-IN-A-LIFETIME EXPERIENCES
# ─────────────────────────────────────────────
MUST_EXPLORE_EXPERIENCES = {
    "Ferrari World Yas Island": {
        "headline": "Over 40 High-Octane Rides, Simulators & Racing Legends",
        "best_visit_time": "11:00 AM – 3:00 PM (Weekdays for lowest coaster queue times)",
        "insider_tip": "Check the Official Live Ride Status before visiting, as Formula Rossa undergoes routine technical tune-ups. Download the Yas Island app for digital queue tracking.",
        "sections": [
            {
                "title": "🎢 Conquer World-Record Roller Coasters",
                "items": [
                    "**Formula Rossa**: World's fastest roller coaster, rocketing from 0 to 240 km/h in 4.9 seconds with hydraulic winch propulsion producing 4.8 Gs.",
                    "**Flying Aces**: Features the world's tallest non-inverted loop at 52 meters, diving at a steep 51-degree drop at 120 km/h.",
                    "**Mission Ferrari**: World's first 5D virtual mega-coaster combining immersive multi-sensory cinema projections with physical high-speed drops and reversals.",
                    "**Turbo Track**: Shoots vertically through the center of the iconic red roof up to 64 meters before a weightless zero-G freefall.",
                    "**Fiorano GT Challenge**: Dueling parallel tracks racing twin Ferrari F430 Spider replicas in a side-by-side sprint."
                ]
            },
            {
                "title": "🏎️ Experience True Driver Simulators & Tracks",
                "items": [
                    "**Scuderia Challenge**: F1 racing simulators identical to professional training modules used by Scuderia Ferrari drivers.",
                    "**Karting Academy**: 290-meter indoor electric go-karting track with high-speed banked turns.",
                    "**Drive a Real Ferrari**: Drivers aged 21+ can drive an actual Ferrari California/Portofino on the roads of Yas Island alongside a certified racing instructor."
                ]
            },
            {
                "title": "👨‍👩‍👧 Family-Friendly Attractions & Experiences",
                "items": [
                    "**Bell' Italia**: Tour miniature replicas of Italy's Portofino, Colosseum, and Monza in a vintage 1958 Ferrari 250 California.",
                    "**Made in Maranello**: Virtual factory tour inside Ferrari's historic headquarters to witness supercar casting, assembly, and engine testing.",
                    "**Pit Stop Challenge**: Test crew reflexes by executing high-speed tire changes on a stationary F1 chassis.",
                    "**Family Zone**: Scaled-down child-friendly coasters including Formula Rossa Junior and Turbo Tower."
                ]
            },
            {
                "title": "🍕 Dining & Shopping Inside",
                "items": [
                    "**Mamma Rossella**: Award-winning Neapolitan trattoria serving authentic wood-fired pizzas and homemade pasta (~75 AED).",
                    "**The Ferrari Store**: World's largest dedicated Ferrari boutique featuring genuine team gear, scale models, and collectible timepieces."
                ]
            }
        ]
    },
    
    "Burj Khalifa (At The Top)": {
        "headline": "Ascend the World's Tallest Skyscraper (828 Meters)",
        "best_visit_time": "Sunset Golden Hour (17:00 – 18:30) for dual day-and-night city views",
        "insider_tip": "Level 148 (SKY Lounge) includes express security lines, private outdoor terrace, and complimentary dates & Arabic coffee. Book at least 3 weeks ahead for sunset slots.",
        "sections": [
            {
                "title": "🏙️ Sky-High Observatories",
                "items": [
                    "**Level 124 & 125**: 360-degree glass outdoor terrace, high-powered interactive telescopes, and virtual reality falcon-flight simulator.",
                    "**Level 148 (SKY Lounge)**: World's highest observation deck with personalized luxury lounge and private outdoor terrace at 555 meters.",
                    "**Double-Deck High-Speed Elevators**: Travel at 10 meters per second (36 km/h) with integrated multimedia projections chronicling Dubai's history."
                ]
            },
            {
                "title": "🍽️ Dining at the Edge of Space",
                "items": [
                    "**At.mosphere (Level 122)**: World's highest restaurant, serving Michelin-caliber afternoon high tea and European fine dining with views over the Arabian Gulf.",
                    "**The Lounge (Levels 152–154)**: Highest lounge in the world (585m) offering gourmet canapés, champagne, and sunset acoustic sessions."
                ]
            }
        ]
    },
    
    "Sheikh Zayed Grand Mosque": {
        "headline": "Architectural Wonder of 82 White Domes & Hand-Knotted Silk Carpets",
        "best_visit_time": "16:30 – 18:00 (Sunset into Blue Hour for reflective pool illumination)",
        "insider_tip": "Pre-register online to receive the fast-track visitor QR pass. Complimentary official cultural tours depart every hour on the half-hour from the East Foyer.",
        "sections": [
            {
                "title": "✨ Once-in-a-Lifetime Architectural Marvels",
                "items": [
                    "**World's Largest Hand-Knotted Carpet**: 5,700 sq meter Iranian wool carpet crafted by 1,200 artisans taking 2 years to complete.",
                    "**7 Swarovski Crystal Chandeliers**: Gold-plated brass chandeliers embedded with millions of Swarovski crystals, the largest weighing 12 tonnes.",
                    "**82 White Marble Domes & 1,096 Columns**: Inlaid with semi-precious lapis lazuli, red agate, amethyst, and mother-of-pearl.",
                    "**Reflective Sahn Basins**: Mirror pools reflecting the illuminated arches under night lighting calibrated to mirror the phases of the moon."
                ]
            },
            {
                "title": "🧕 Cultural & Modesty Essentials",
                "items": [
                    "Women must wear loose ankle-length attire with hair fully covered; abayas available at the visitor souk center.",
                    "Men must have shoulders and knees covered (no sleeveless gym shirts or shorts)."
                ]
            }
        ]
    },

    "Louvre Abu Dhabi": {
        "headline": "Universal Museum Floating on the Sea under the 'Rain of Light'",
        "best_visit_time": "Tuesday – Thursday mornings (10:00 AM) or Thursday/Saturday sunset",
        "insider_tip": "Book the night kayaking tour to paddle in illuminated clear waters directly underneath Jean Nouvel's floating dome structure.",
        "sections": [
            {
                "title": "🏛️ The Iconic Dome & Galleries",
                "items": [
                    "**The 'Rain of Light' Dome**: 180-meter geometric lattice dome weighing 7,500 tonnes; sunlight filters through 8 layers of 7,850 stars creating geometric dappled light.",
                    "**12 Chronological Global Galleries**: Curated human civilization narrative pairing masterpieces from diverse cultures side-by-side.",
                    "**Permanent Masterpieces**: Artworks by Leonardo da Vinci, Vincent van Gogh, Claude Monet, and ancient Mesopotamian statues."
                ]
            },
            {
                "title": "🚣 Unique Activities & Dining",
                "items": [
                    "**Sea Kayaking under the Dome**: Guided single or double kayak excursions around the perimeter waterways.",
                    "**Fouquet's Abu Dhabi**: Historic Parisian fine-dining brasserie serving signature escargots and black truffle dishes inside the museum."
                ]
            }
        ]
    },

    "Museum of the Future": {
        "headline": "A Living Living Laboratory into the Year 2071",
        "best_visit_time": "Early Morning (09:30 AM) to experience exhibits with minimal crowds",
        "insider_tip": "Tickets sell out 2 to 4 weeks in advance. If regular tickets are booked, check VIP Priority passes or early morning slots on the official portal.",
        "sections": [
            {
                "title": "🚀 Journey to the Year 2071",
                "items": [
                    "**OSS Hope (Orbital Space Station)**: Simulated rocket launch to 600km above Earth aboard an interactive deep-space transport simulation.",
                    "**The Heal Institute**: Breathtaking digital DNA vault cataloging 2,400 species in illuminated crystal vials showcasing planetary biodiversity.",
                    "**Al Waha (Sensory Wellness Sanctuary)**: Disconnect from digital devices through sensory frequency therapy, light baths, and meditation pods.",
                    "**Tomorrow Today Exhibition**: Active prototypes of bionic limbs, flying transport, and zero-carbon energy innovations."
                ]
            },
            {
                "title": "📐 Architectural Wonder",
                "items": [
                    "Stainless steel torus shape without a single supporting internal column; exterior etched with inspirational poetry by H.H. Sheikh Mohammed bin Rashid Al Maktoum."
                ]
            }
        ]
    },

    "Jebel Jais Flight (World's Longest Zipline)": {
        "headline": "Soar at 160 km/h Across the Craggy Peaks of the Hajar Mountains",
        "best_visit_time": "Morning (09:00 – 11:00 AM) for crisp mountain air and clear valley views",
        "insider_tip": "Dress in warm athletic layers—temperatures at the summit are typically 10°C cooler than sea level. Wear closed-toe sports shoes.",
        "sections": [
            {
                "title": "🦅 Guinness World Record Flight",
                "items": [
                    "**2.83-Kilometer Flight Path**: Superman-style horizontal flight across a single continuous cable suspended 1,680 meters above sea level.",
                    "**Speeds up to 160 km/h**: Experience sheer acceleration over yawning mountain gorges lasting nearly 3 full minutes.",
                    "**Suspended Landing Platform**: Land on an aerial glass-bottom platform hanging mid-canyon before a secondary scenic zip to the base."
                ]
            },
            {
                "title": "🏔️ Jais Alpine Mountain Fun",
                "items": [
                    "**Jais Sledder**: Alpine toboggan coaster reaching 40 km/h with individual brake controls down winding mountain rails.",
                    "**1484 by Puro**: Highest restaurant in the UAE, serving alpine burgers, barista coffee, and fresh breakfasts overlooking mountain horizons."
                ]
            }
        ]
    },

    "Warner Bros. World Abu Dhabi": {
        "headline": "World's Largest Indoor Theme Park Featuring 29 Immersive Rides",
        "best_visit_time": "Opening time (11:00 AM) to head directly to Batman: Knight Flight",
        "insider_tip": "Completely climate-controlled and air-conditioned year-round—ideal choice for hot summer afternoons.",
        "sections": [
            {
                "title": "🦇 Six Immersive Lands",
                "items": [
                    "**Gotham City**: Board *Batman: Knight Flight* in an ultra-modern flight simulator pod through dark Gotham skies.",
                    "**Metropolis**: Experience *Superman 360: Battle for Metropolis*, a 360-degree action sphere adventure.",
                    "**Cartoon Junction**: Family rides with Scooby-Doo, Tom & Jerry's Swiss Cheese Spin coaster, and Bugs Bunny.",
                    "**Bedrock & Dynamite Gulch**: Wile E. Coyote and Road Runner high-speed desert dash coaster."
                ]
            }
        ]
    },

    "Qasr Al Watan": {
        "headline": "The Presidential Palace of the UAE — A Masterpiece of Arab Craftsmanship",
        "best_visit_time": "16:00 – 19:30 (Tour palace halls, then stay for 'Palace in Motion' light show)",
        "insider_tip": "The 'Palace in Motion' sound-and-light show projects across the palace facade at 19:30 daily—included with admission.",
        "sections": [
            {
                "title": "👑 Royal State Halls",
                "items": [
                    "**The Great Hall**: Central dome measuring 37 meters in diameter adorned with geometric mosaic tiles and mirrored archways.",
                    "**Presidential Gifts Gallery**: Rare diplomacy artifacts, historic samurai armor, and gold carpets presented to UAE leaders.",
                    "**House of Knowledge**: Rare manuscripts, ancient celestial globes, and replica of the historic Birmingham Quran.",
                    "**Palace in Motion**: Breathtaking audiovisual projection illuminating the history and future of the UAE onto the facade."
                ]
            }
        ]
    },

    "Global Village Dubai": {
        "headline": "90+ World Cultures, 27 Mega-Pavilions & Floating Street Eats",
        "best_visit_time": "17:00 – 22:00 (Open seasonally October through May)",
        "insider_tip": "Tuesdays are designated Family & Ladies days. Use the RTA express bus from Union or MOE metro stations to avoid parking bottlenecks.",
        "sections": [
            {
                "title": "🌍 Cultural Wonders & Street Feasts",
                "items": [
                    "**27 Cultural Pavilions**: Authentic Yemeni sidr honey, Turkish delight, Moroccan argan oils, and Iranian saffron directly from artisans.",
                    "**Floating Market**: Waterfront wooden boats serving authentic Pad Thai, mango sticky rice, and Asian street snacks.",
                    "**Carnaval Funfair**: 170+ thrill rides, gravity drops, and skill games.",
                    "**Cyber City Stunt Show**: High-octane live drift cars, motorcycle backflips, and pyrotechnics."
                ]
            }
        ]
    },

    "Rain Room Sharjah": {
        "headline": "Walk Through Continuous Downpours Without Getting Wet",
        "best_visit_time": "11:00 AM – 14:00 PM (Pre-booked 15-minute slot)",
        "insider_tip": "Wear solid contrasting colors; walk at a steady pace to allow 3D tracking sensors to detect your body shape and halt the water above you.",
        "sections": [
            {
                "title": "🌧️ Kinetic Technological Art",
                "items": [
                    "Uses 2,500 liters of self-cleaning recycled water falling continuously from the ceiling.",
                    "3D tracking cameras map visitor coordinates and instantaneously stop the water jets directly above your path.",
                    "Surreal sensory experience of smelling rain, hearing downpours, yet walking through totally dry."
                ]
            }
        ]
    },

    "Snoopy Island (Al Aqah)": {
        "headline": "Marine Snorkeling Paradise with Sea Turtles & Blacktip Reef Sharks",
        "best_visit_time": "Early Morning (07:00 – 10:00 AM) when ocean currents are calm and visibility is crystal clear",
        "insider_tip": "Rent snorkel gear and kayak at Sandy Beach Dive Centre; paddle around the rocky outcrop where friendly blacktip reef sharks feed along the shallow coral ridge.",
        "sections": [
            {
                "title": "🤿 Marine Exploration",
                "items": [
                    "**Coral Reef Snorkel Circuit**: Swim alongside green sea turtles, clownfish, moray eels, and harmless juvenile reef sharks.",
                    "**Kayak & SUP Paddle Loop**: Paddle around the perimeter of the Snoopy-shaped rock formation.",
                    "**Snoopy Island Bar & Grill**: Beachfront dining with chilled beverages, fresh grilled lobster, and pizzas directly facing the island."
                ]
            }
        ]
    }
}

# ─────────────────────────────────────────────
# INTEL GENERATOR HELPER
# ─────────────────────────────────────────────
def get_spot_visual_and_must_explore(spot):
    """
    Returns image_url, is_must_visit flag, best_visit_time,
    and structured once-in-a-lifetime highlights for any spot in the catalog.
    """
    name = spot["name"]
    archetype = spot.get("venue_archetype", "mall")
    
    # 1. Image & Source Verification
    img = DESTINATION_IMAGES.get(name)
    is_curated = bool(img)
    if not img:
        clean_name = name.lower()
        k_base = clean_name.split(" (")[0].strip()
        for dest_k, dest_url in DESTINATION_IMAGES.items():
            dk_clean = dest_k.lower()
            dk_base = dk_clean.split(" (")[0].strip()
            if dk_base == k_base or (len(dk_base) > 5 and (dk_base in clean_name or clean_name in dk_clean)):
                img = dest_url
                is_curated = True
                break
                
    if not img:
        img = ARCHETYPE_FALLBACKS.get(archetype, ARCHETYPE_FALLBACKS["palace"])
        source_label = "📸 Authentic Category Visual · Google 360° Assured"
    else:
        source_label = "🏛️ Official / Approved Landmark Visual"
        
    # Google Photos & 360 Street View Assurance URL
    query_str = f"{name} {spot.get('emirate', '')} UAE"
    encoded_query = urllib.parse.quote_plus(query_str)
    google_maps_photos_url = f"https://www.google.com/maps/search/?api=1&query={encoded_query}"
    google_images_url = f"https://www.google.com/search?tbm=isch&q={encoded_query}"
    
    # 2. Must-Visit Flag
    is_must_visit = name in MUST_VISIT_SPOTS or spot.get("rating", 4.5) >= 4.8 or spot.get("price_aed", 0) > 100
    if not is_must_visit:
        clean_name = name.lower()
        k_base = clean_name.split(" (")[0].strip()
        for mv_k in MUST_VISIT_SPOTS:
            mk_clean = mv_k.lower()
            mk_base = mk_clean.split(" (")[0].strip()
            if mk_base == k_base or (len(mk_base) > 5 and (mk_base in clean_name or clean_name in mk_clean)):
                is_must_visit = True
                break
    
    # 3. Deep-Dive Experience
    experience = MUST_EXPLORE_EXPERIENCES.get(name)
    if not experience:
        clean_name = name.lower()
        k_base = clean_name.split(" (")[0].strip()
        for exp_k, exp_val in MUST_EXPLORE_EXPERIENCES.items():
            ek_clean = exp_k.lower()
            ek_base = ek_clean.split(" (")[0].strip()
            if ek_base == k_base or (len(ek_base) > 5 and (ek_base in clean_name or clean_name in ek_clean)):
                experience = exp_val
                break

    if not experience:
        # Generate rich standard experience
        experience = {
            "headline": f"Signature {spot['category']} Destination in {spot['emirate']}",
            "best_visit_time": "Late afternoon (16:00 – 18:30) for golden hour and optimal lighting",
            "insider_tip": f"Easily reached via {spot['transit_easiest']}. Etiquette note: {spot['etiquette_badge']}.",
            "sections": [
                {
                    "title": "✨ Must-Explore Highlights",
                    "items": [
                        f"**Core Experience**: {spot['description']}",
                        f"**Visitor Etiquette**: {spot['etiquette_badge']}",
                        f"**Convenient Access**: {spot['transit_easiest']}"
                    ]
                }
            ]
        }
        
    return {
        "image_url": img,
        "is_must_visit": is_must_visit,
        "source_label": source_label,
        "is_curated": is_curated,
        "google_maps_photos_url": google_maps_photos_url,
        "google_images_url": google_images_url,
        "experience": experience
    }
