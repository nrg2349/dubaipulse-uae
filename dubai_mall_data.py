"""
Dubai Mall Internal Must-See Attractions & Floor Navigator
==========================================================
Data curated from the official Dubai Mall directory (thedubaimall.com).
Includes Major Paid & Ticketed Attractions and Free & Public Highlights.
"""

DUBAI_MALL_PAID_ATTRACTIONS = [
    {
        "name": "Dubai Aquarium & Underwater Zoo",
        "category": "Marine & Zoo",
        "floor": "Ground Floor & Level 2",
        "price_aed": 199,
        "rating": 4.6,
        "highlights": "10-million-liter main suspended tank, 48-meter walk-through underwater acrylic tunnel, King Croc, and 33,000+ aquatic animals.",
        "best_for": "Families, marine enthusiasts, all ages",
        "url": "https://thedubaimall.com/en/entertain/dubai-aquarium-underwater-zoo",
        "video_url": "https://www.youtube.com/embed/b16svfEIYLo",
        "image_url": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Dubai+Aquarium+%26+Underwater+Zoo+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Dubai+Aquarium+%26+Underwater+Zoo+Dubai+Mall+UAE"
    },
    {
        "name": "Play DXB (VR Park)",
        "category": "Virtual Reality & Gaming",
        "floor": "Level 2 (Near Reel Cinemas)",
        "price_aed": 100,
        "rating": 4.4,
        "highlights": "Massive indoor VR amusement park featuring Burj Drop, VR rollercoasters, immersive multiplayer arcades, and thrill rides.",
        "best_for": "Teens, gamers, thrill seekers",
        "url": "https://thedubaimall.com/en/entertain/play-dxb",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1593508512255-86ab42a8e620?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Play+DXB+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Play+DXB+Dubai+Mall+UAE"
    },
    {
        "name": "KidZania Dubai",
        "category": "Children Edutainment",
        "floor": "Level 2 (Entertainment Zone)",
        "price_aed": 195,
        "rating": 4.7,
        "highlights": "7,000 sq m interactive miniature city where children role-play 40+ professions (pilots, firefighters, surgeons, chocolatiers) earning 'KidZos'.",
        "best_for": "Kids aged 4 to 16",
        "url": "https://thedubaimall.com/en/entertain/kidzania",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1502086223501-7ea6ecd79368?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=KidZania+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=KidZania+Dubai+Mall+UAE"
    },
    {
        "name": "Dubai Ice Rink",
        "category": "Ice Skating",
        "floor": "Ground Floor (Central Concourse)",
        "price_aed": 120,
        "rating": 4.5,
        "highlights": "Olympic-sized indoor ice arena hosting public open skating, snowfall sessions, DJ disco nights, and skating academy.",
        "best_for": "Cooling off, beginners & sports skaters",
        "url": "https://thedubaimall.com/en/entertain/dubai-ice-rink",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1551698618-1dfe5d97d256?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Dubai+Ice+Rink+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Dubai+Ice+Rink+Dubai+Mall+UAE"
    },
    {
        "name": "ARTE Museum Dubai",
        "category": "Digital Media Art",
        "floor": "Level 2 (Opposite Galeries Lafayette)",
        "price_aed": 129,
        "rating": 4.8,
        "highlights": "Acclaimed immersive media art exhibition exploring 'Eternal Nature' through soundscapes, custom scent design, and hyper-realistic digital waves.",
        "best_for": "Art lovers, photography, couples",
        "url": "https://dubai.artemuseum.com",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=ARTE+Museum+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=ARTE+Museum+Dubai+Mall+UAE"
    },
    {
        "name": "House of Hype",
        "category": "Immersive Playground",
        "floor": "Level 2 (Near Zabeel Bridge Link)",
        "price_aed": 139,
        "rating": 4.7,
        "highlights": "Massive 100,000 sq ft multi-sensory physical-digital gaming wonderland blending interactive NFT fashion, neon worlds, and music studios.",
        "best_for": "Gen-Z, content creators, gamers",
        "url": "https://www.house-of-hype.com",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=House+of+Hype+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=House+of+Hype+Dubai+Mall+UAE"
    },
    {
        "name": "Trampo Extreme",
        "category": "Active Trampoline Park",
        "floor": "Level 2 (Adjacent to Reel Cinemas)",
        "price_aed": 90,
        "rating": 4.4,
        "highlights": "Energetic indoor obstacle park featuring 16+ jump zones, foam pits, ninja warrior courses, and climbing walls.",
        "best_for": "Active kids, teens, high energy fun",
        "url": "https://thedubaimall.com/en/entertain/trampo-extreme",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1574629810360-7efbbe195018?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Trampo+Extreme+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Trampo+Extreme+Dubai+Mall+UAE"
    },
    {
        "name": "Hysteria Haunted Experience",
        "category": "Horror & Thrill",
        "floor": "Level 2 (Near Food Court)",
        "price_aed": 105,
        "rating": 4.3,
        "highlights": "Intense haunted maze built with live scare actors, animatronics, and psychological suspense. Not for the faint-hearted.",
        "best_for": "Adults, horror fans, adrenaline junkies",
        "url": "https://thedubaimall.com/en/entertain/hysteria",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1509248961158-e54f6934749c?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Hysteria+Haunted+Experience+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Hysteria+Haunted+Experience+Dubai+Mall+UAE"
    },
    {
        "name": "Reel Cinemas Luxury Dine-In",
        "category": "Cinema & Dining",
        "floor": "Level 2",
        "price_aed": 85,
        "rating": 4.6,
        "highlights": "22-screen flagship megaplex featuring Dolby Cinema, ScreenX 270-degree viewing, and Platinum Suites with gourmet dine-in service.",
        "best_for": "Movie buffs, luxury date nights",
        "url": "https://www.reelcinemas.com",
        "video_url": None,
        "image_url": "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Reel+Cinemas+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Reel+Cinemas+Dubai+Mall+UAE"
    }
]

DUBAI_MALL_FREE_HIGHLIGHTS = [
    {
        "name": "The Dubai Fountain",
        "category": "Outdoor Choreographed Fountain",
        "floor": "Lower Ground (Burj Lake Boardwalk)",
        "price_aed": 0,
        "rating": 4.8,
        "highlights": "World's largest choreographed musical fountain system shooting 22,000 gallons of water 140 meters into the air, set against Burj Khalifa.",
        "timings": "Afternoon: 1:00 PM & 1:30 PM (Fri 1:30 & 2:00 PM); Evening: Every 30 mins from 6:00 PM to 11:00 PM",
        "tip": "Best viewed from Waterfront Promenade or Souk Al Bahar bridge.",
        "image_url": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=The+Dubai+Fountain+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=The+Dubai+Fountain+Dubai+Mall+UAE"
    },
    {
        "name": "Dubai Dino (Diplodocus Skeleton)",
        "category": "Paleontology Exhibit",
        "floor": "Ground Floor (The Souk Atrium)",
        "price_aed": 0,
        "rating": 4.7,
        "highlights": "Authentic, 155-million-year-old original fossilized skeleton of a Diplodocus longus dinosaur measuring 24.4m long and 7.6m high.",
        "timings": "Mall operating hours (10 AM to 12 AM)",
        "tip": "Completely free public exhibit with informative educational plaque panels.",
        "image_url": "https://images.unsplash.com/photo-1461360370896-922624d12aa1?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Dubai+Dino+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Dubai+Dino+Dubai+Mall+UAE"
    },
    {
        "name": "The Human Waterfall",
        "category": "Architectural Art",
        "floor": "Spanning all 4 levels (LG to Level 2)",
        "price_aed": 0,
        "rating": 4.8,
        "highlights": "Breathtaking 24-meter-high indoor water cascade adorned with fiberglass life-size human pearl diver sculptures plunging downward.",
        "timings": "Open all mall hours",
        "tip": "Prime photography backdrop; cafes line the base on the Lower Ground floor.",
        "image_url": "https://images.unsplash.com/photo-1518684079-3c830dcef090?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=The+Human+Waterfall+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=The+Human+Waterfall+Dubai+Mall+UAE"
    },
    {
        "name": "Aquarium Free Viewing Panel",
        "category": "Public Marine Window",
        "floor": "Ground Floor (Main Mall Concourse)",
        "price_aed": 0,
        "rating": 4.7,
        "highlights": "Guinness record 32.8m × 8.3m giant acrylic viewing panel allowing shoppers to watch sand tiger sharks, rays, and giant groupers for free.",
        "timings": "Open all mall hours",
        "tip": "Stand near the center barrier for unobstructed shark photo opportunities.",
        "image_url": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Dubai+Aquarium+Viewing+Panel+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Dubai+Aquarium+Viewing+Panel+Dubai+Mall+UAE"
    },
    {
        "name": "Chinatown Dubai Mall",
        "category": "Themed Cultural District",
        "floor": "Level 1 (Opposite Dubai Ice Rink)",
        "price_aed": 0,
        "rating": 4.7,
        "highlights": "Vibrant neon-lit Asian shopping and dining precinct featuring authentic street food stalls, tea houses, spa wellness, and cyberpunk decor.",
        "timings": "Open all mall hours",
        "tip": "Great for affordable Asian noodles, bubble tea, and futuristic aesthetic photos.",
        "image_url": "https://images.unsplash.com/photo-1514565131-fce0801e5785?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Chinatown+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Chinatown+Dubai+Mall+UAE"
    },
    {
        "name": "Fashion Avenue Atrium & Luxury Walk",
        "category": "Haute Couture & Architecture",
        "floor": "Ground & Level 1 (Fashion Avenue Wing)",
        "price_aed": 0,
        "rating": 4.8,
        "highlights": "Expansive marble-clad luxury atrium housing flagship boutiques from Gucci, Chanel, Louis Vuitton, and Hermes, featuring kinetic art installations.",
        "timings": "Open all mall hours",
        "tip": "Features dedicated VIP valet, personal shopper lounges, and al-fresco terrace cafes.",
        "image_url": "https://images.unsplash.com/photo-1580674684081-7617fbf3d745?auto=format&fit=crop&w=800&q=80",
        "google_maps_photos_url": "https://www.google.com/maps/search/?api=1&query=Fashion+Avenue+Dubai+Mall+UAE",
        "google_images_url": "https://www.google.com/search?tbm=isch&q=Fashion+Avenue+Dubai+Mall+UAE"
    }
]

DUBAI_MALL_FLOORS = {
    "Lower Ground (LG)": [
        "Waterfront Promenade & Dubai Fountain Viewing",
        "Food Court (Lower Concourse)",
        "At The Top, Burj Khalifa Ticket Counter & Entry Point",
        "Lake Ride Abra Embarkation Point"
    ],
    "Ground Floor (G)": [
        "Dubai Aquarium Main Viewing Panel",
        "Dubai Ice Rink (Main Arena Entrance)",
        "The Souk & Dubai Dino Exhibit",
        "Fashion Avenue Flagship Boutiques",
        "Grand Atrium & Guest Services"
    ],
    "Level 1 (First Floor)": [
        "Chinatown (Food Street & Neon Walk)",
        "Electronics Hub & Virgin Megastore",
        "Zabeel Extension Air-Conditioned Bridge Link",
        "Fashion Avenue Mezzanine"
    ],
    "Level 2 (Second Floor)": [
        "Dubai Aquarium Underwater Zoo Entrance",
        "KidZania Dubai",
        "Play DXB (VR Park)",
        "ARTE Museum Dubai",
        "House of Hype",
        "Reel Cinemas Megaplex & Dine-In",
        "Trampo Extreme & Hysteria"
    ]
}
