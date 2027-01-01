"""
Comprehensive UAE Tourist Attractions to Nearby Eateries Mapping
================================================================
Spanning budget fast-food chains (McDonald's, KFC, Subway, Hardee's, Al Baik),
casual local institutions, and fine-dining icons across all 7 Emirates.
"""

NEARBY_EATERIES = [
    # ── DUBAI ──
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "McDonald's (Dubai Mall Food Court)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "KFC (Dubai Mall Food Court)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Subway (Dubai Mall Food Court)",
        "cuisine": "Sandwiches / Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Hardee's (Dubai Mall Food Court)",
        "cuisine": "Fast Food / Burgers",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Al Baik (Dubai Mall Food Court)",
        "cuisine": "Fast Food / Broasted Chicken",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Cult Favorite / Budget",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Shake Shack (Dubai Mall 1st Floor)",
        "cuisine": "Gourmet Burgers",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 65,
        "rating_status": "Highly Rated Fast Casual",
        "category": "Fast Casual"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Five Guys (Dubai Mall Promenade)",
        "cuisine": "Burgers & Fries",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 75,
        "rating_status": "Highly Rated Fast Casual",
        "category": "Fast Casual"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Panda Chinese (Dubai Mall Food Court)",
        "cuisine": "Indo-Chinese / Asian Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Food Court",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Texas Roadhouse (Dubai Mall Lower Ground)",
        "cuisine": "American Steakhouse",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 120,
        "rating_status": "Family Favorite Casual",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Cheesecake Factory (Dubai Mall Ground Floor)",
        "cuisine": "American / Casual Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 130,
        "rating_status": "Popular Tourist Favorite",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Din Tai Fung (Dubai Mall Chinatown)",
        "cuisine": "Taiwanese / Dumplings",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 95,
        "rating_status": "Bib Gourmand / Highly Rated",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "Karam Beirut (Dubai Mall Concourse)",
        "cuisine": "Lebanese Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 110,
        "rating_status": "Highly Rated Middle Eastern",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "The Dubai Mall / Burj Khalifa",
        "eatery": "At.mosphere (Burj Khalifa Level 122)",
        "cuisine": "High-End European / Fine Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 650,
        "rating_status": "World's Highest Restaurant",
        "category": "Fine Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Downtown Dubai / Souk Al Bahar",
        "eatery": "Time Out Market Dubai",
        "cuisine": "Curated Gourmet Food Hall",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 120,
        "rating_status": "Highly Rated Curated Hub",
        "category": "Food Hall"
    },
    {
        "emirate": "Dubai",
        "landmark": "Downtown Dubai / Souk Al Bahar",
        "eatery": "Abd El Wahab (Souk Al Bahar)",
        "cuisine": "Lebanese Seafood / Terrace",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 180,
        "rating_status": "Iconic Fountain View",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Al Fahidi Historical Neighborhood",
        "eatery": "Arabian Tea House",
        "cuisine": "Traditional Emirati & Breakfast",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 85,
        "rating_status": "Iconic Cultural Heritage",
        "category": "Cultural Heritage"
    },
    {
        "emirate": "Dubai",
        "landmark": "Al Fahidi Historical Neighborhood",
        "eatery": "Al Khayma Heritage Restaurant",
        "cuisine": "Emirati & Bedouin Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 170,
        "rating_status": "Michelin Bib Gourmand",
        "category": "Cultural Heritage"
    },
    {
        "emirate": "Dubai",
        "landmark": "Al Fahidi Historical Neighborhood",
        "eatery": "Local House Restaurant",
        "cuisine": "Camel Burgers / Emirati",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 85,
        "rating_status": "Popular Tourist Spot",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Gold Souk & Spice Souk (Deira)",
        "eatery": "Rabbash Cafeteria (Deira / Mansoor)",
        "cuisine": "Local Cafeteria / Juice & Wraps",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 20,
        "rating_status": "Authentic Street Food",
        "category": "Street Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Gold Souk & Spice Souk (Deira)",
        "eatery": "McDonald's (Al Rigga / Deira)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Gold Souk & Spice Souk (Deira)",
        "eatery": "Subway (Al Ras Metro)",
        "cuisine": "Sandwiches / Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Gold Souk & Spice Souk (Deira)",
        "eatery": "Al Ustad Special Kabab (Meena Bazaar)",
        "cuisine": "Iranian Kebabs",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 45,
        "rating_status": "Legendary Heritage Spot",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Gold Souk & Spice Souk (Deira)",
        "eatery": "Aroos Damascus (Al Muraqqabat)",
        "cuisine": "Syrian / Levantine Feast",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 55,
        "rating_status": "Local Institution",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Meena Bazaar / Al Fahidi",
        "eatery": "Sangeetha Vegetarian Restaurant",
        "cuisine": "South Indian Pure Veg",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 30,
        "rating_status": "Highly Rated Pure Veg",
        "category": "Pure Vegetarian"
    },
    {
        "emirate": "Dubai",
        "landmark": "Meena Bazaar / Al Fahidi",
        "eatery": "Saravanaa Bhavan (Bur Dubai)",
        "cuisine": "South Indian Vegetarian",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 30,
        "rating_status": "Global Veg Icon",
        "category": "Pure Vegetarian"
    },
    {
        "emirate": "Dubai",
        "landmark": "Al Shindagha Museum",
        "eatery": "Bait Al Wakeel",
        "cuisine": "Middle Eastern Waterfront",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 80,
        "rating_status": "Historic Waterfront Terrace",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Museum of the Future / DIFC",
        "eatery": "Zuma Dubai (DIFC)",
        "cuisine": "Contemporary Japanese",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 450,
        "rating_status": "Michelin Selected / World's 50 Best",
        "category": "Fine Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Museum of the Future / DIFC",
        "eatery": "BOCA (DIFC)",
        "cuisine": "Mediterranean / Sustainable",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 220,
        "rating_status": "Michelin Green Star",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Museum of the Future / DIFC",
        "eatery": "Pret A Manger (DIFC Gate)",
        "cuisine": "Sandwiches / Grab & Go",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 45,
        "rating_status": "Popular Quick Bite",
        "category": "Fast Casual"
    },
    {
        "emirate": "Dubai",
        "landmark": "Museum of the Future / DIFC",
        "eatery": "SALT (Museum of the Future Food Truck)",
        "cuisine": "Gourmet Sliders / Shakes",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 55,
        "rating_status": "Iconic Local Burger Brand",
        "category": "Fast Casual"
    },
    {
        "emirate": "Dubai",
        "landmark": "Jumeirah Beach / Kite Beach",
        "eatery": "SALT Kite Beach",
        "cuisine": "Beach Sliders / Fast Casual",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 65,
        "rating_status": "Cult Classic Beach Spot",
        "category": "Fast Casual"
    },
    {
        "emirate": "Dubai",
        "landmark": "Jumeirah Beach / Kite Beach",
        "eatery": "KFC (Jumeirah Beach Road)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Jumeirah Beach / Kite Beach",
        "eatery": "McDonald's Drive-Thru (Jumeirah)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Jumeirah Fishing Harbour",
        "eatery": "3Fils",
        "cuisine": "Modern Asian / Seafood",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 180,
        "rating_status": "Michelin Selected / MENA 50 Best",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Jumeirah Fishing Harbour",
        "eatery": "Brix Dessert Bar",
        "cuisine": "Artisanal Desserts & Pastry",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 75,
        "rating_status": "Acclaimed Dessert Bar",
        "category": "Dessert & Cafe"
    },
    {
        "emirate": "Dubai",
        "landmark": "Jumeirah (Wasl 51)",
        "eatery": "Orfali Bros Bistro",
        "cuisine": "Modern Levantine / Global",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 280,
        "rating_status": "1 Michelin Star / MENA No. 1",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Jumeirah (Villa Area)",
        "eatery": "11 Woodfire",
        "cuisine": "Open Woodfire Gastronomy",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 385,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Bulgari Resort / Jumeirah Bay",
        "eatery": "Il Ristorante - Niko Romito",
        "cuisine": "Contemporary Italian",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 1000,
        "rating_status": "2 Michelin Stars",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Burj Al Arab & Madinat Jumeirah",
        "eatery": "Al Muntaha (Burj Al Arab)",
        "cuisine": "French Fine Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 950,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Burj Al Arab & Madinat Jumeirah",
        "eatery": "Pierchic (Jumeirah Al Qasr)",
        "cuisine": "Overwater Italian Seafood",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 500,
        "rating_status": "Iconic Romantic Setting",
        "category": "Fine Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Madinat Jumeirah",
        "eatery": "Trattoria Toscana (Madinat Souk)",
        "cuisine": "Italian Canalside",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 180,
        "rating_status": "Highly Rated Casual",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Atlantis The Palm)",
        "eatery": "FZN by Björn Frantzén",
        "cuisine": "Nordic / Japanese Fusion",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 2200,
        "rating_status": "3 Michelin Stars",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Atlantis The Palm)",
        "eatery": "Hakkasan",
        "cuisine": "Modern Cantonese",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 600,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Atlantis The Palm)",
        "eatery": "Ossiano (Underwater Restaurant)",
        "cuisine": "Progressive Seafood Tasting",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 1250,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Atlantis The Palm)",
        "eatery": "Bread Street Kitchen by Gordon Ramsay",
        "cuisine": "British Gastropub",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 250,
        "rating_status": "Celebrity Chef Classic",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Atlantis The Royal)",
        "eatery": "Dinner by Heston Blumenthal",
        "cuisine": "Historic British Gastronomy",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 850,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Atlantis The Royal)",
        "eatery": "La Mar by Gastón Acurio",
        "cuisine": "Peruvian Cebicherie Pisco",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 450,
        "rating_status": "Highly Rated Peruvian",
        "category": "Fine Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Nakheel Mall)",
        "eatery": "Tresind Studio (St. Regis Gardens)",
        "cuisine": "Modern Avant-Garde Indian",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 1150,
        "rating_status": "3 Michelin Stars",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Nakheel Mall)",
        "eatery": "McDonald's (Nakheel Mall Food Court)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (Nakheel Mall)",
        "eatery": "Subway (Nakheel Mall)",
        "cuisine": "Fast Food / Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (The Pointe / West Beach)",
        "eatery": "Koko Bay (Palm West Beach)",
        "cuisine": "Balinese / Coastal Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 220,
        "rating_status": "Iconic Sunset Spot",
        "category": "Beach Club & Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Palm Jumeirah (One&Only The Palm)",
        "eatery": "STAY by Yannick Alléno",
        "cuisine": "Classic French Haute Cuisine",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 1200,
        "rating_status": "2 Michelin Stars",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Marina / Grosvenor House",
        "eatery": "Row on 45",
        "cuisine": "17-Course Modern Tasting",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 1600,
        "rating_status": "3 Michelin Stars",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Marina Mall",
        "eatery": "KFC (Dubai Marina Mall Food Court)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Marina Mall",
        "eatery": "McDonald's (Dubai Marina Mall)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "JBR The Beach / Walk",
        "eatery": "Shake Shack (JBR Walk)",
        "cuisine": "Burgers & Frozen Custard",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 65,
        "rating_status": "Highly Rated Fast Casual",
        "category": "Fast Casual"
    },
    {
        "emirate": "Dubai",
        "landmark": "JBR The Beach / Walk",
        "eatery": "Catch 22 (JBR The Beach)",
        "cuisine": "International Comfort & Burgers",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 130,
        "rating_status": "Beachfront Dining",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "JLT (Near Marina Metro)",
        "eatery": "Bait Maryam",
        "cuisine": "Levantine Home-style Dishes",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 110,
        "rating_status": "Michelin Bib Gourmand",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Hills Estate",
        "eatery": "Avatāra",
        "cuisine": "Progressive Indian Vegetarian",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 615,
        "rating_status": "1 Michelin Star (Pure Veg)",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Miracle Garden & Butterfly Garden",
        "eatery": "Hardee's (Miracle Garden Kiosk)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Miracle Garden & Butterfly Garden",
        "eatery": "Subway (Miracle Garden)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Global Village Dubai",
        "eatery": "Al Baik (Global Village)",
        "cuisine": "Fast Food / Broasted Chicken",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Cult Favorite / Budget",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Global Village Dubai",
        "eatery": "Floating Market Street Food Stalls",
        "cuisine": "Thai, Asian & Street Snacks",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 45,
        "rating_status": "Authentic Street Food Hub",
        "category": "Street Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Global Village Dubai",
        "eatery": "Bosnian House (Global Village)",
        "cuisine": "Bosnian Cevapi Kebabs",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 55,
        "rating_status": "Highly Rated Local Favorite",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "IMG Worlds of Adventure",
        "eatery": "Tony's Skydeck (Marvel Zone)",
        "cuisine": "Casual Seafood & Steaks",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 110,
        "rating_status": "Theme Park Casual",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Parks and Resorts (Motiongate / Legoland)",
        "eatery": "McDonald's (Riverland Dubai)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Dubai",
        "landmark": "Dubai Parks and Resorts (Motiongate / Legoland)",
        "eatery": "Viva Ristorante (Riverland)",
        "cuisine": "Italian Family Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 90,
        "rating_status": "Riverland Casual",
        "category": "Casual Dining"
    },
    {
        "emirate": "Dubai",
        "landmark": "Hatta Dam & Wadi Hub",
        "eatery": "Sedr Bites (Hatta Wadi Hub)",
        "cuisine": "Food Truck Burgers & Shakes",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 55,
        "rating_status": "Adventure Park Kiosk",
        "category": "Fast Casual"
    },
    {
        "emirate": "Dubai",
        "landmark": "Hatta Dam & Wadi Hub",
        "eatery": "Al Hajarain Restaurant (Hatta Heritage Village)",
        "cuisine": "Traditional Emirati Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 85,
        "rating_status": "Cultural Heritage Dining",
        "category": "Cultural Heritage"
    },
    {
        "emirate": "Dubai",
        "landmark": "Al Qudra Lakes / Love Lake",
        "eatery": "Last Exit Al Qudra (Food Trucks)",
        "cuisine": "Sliders, Burgers, Karak & Karak Fries",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 50,
        "rating_status": "Desert Food Truck Hub",
        "category": "Street Food"
    },

    # ── ABU DHABI ──
    {
        "emirate": "Abu Dhabi",
        "landmark": "Sheikh Zayed Grand Mosque",
        "eatery": "McDonald's (Souq Al Jami - Mosque Plaza)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Sheikh Zayed Grand Mosque",
        "eatery": "Subway (Souq Al Jami - Mosque Plaza)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Sheikh Zayed Grand Mosque",
        "eatery": "Al Baik (Souq Al Jami - Mosque Plaza)",
        "cuisine": "Broasted Chicken & Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Cult Favorite / Budget",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Sheikh Zayed Grand Mosque",
        "eatery": "Al Marmar (Airport Road)",
        "cuisine": "Traditional Shawarma & Grills",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Local Spot",
        "category": "Street Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Louvre Abu Dhabi & Saadiyat Cultural District",
        "eatery": "Fouquet's Abu Dhabi (Inside Louvre)",
        "cuisine": "Classic French Haute Brasserie",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 320,
        "rating_status": "Michelin Selected / Fine Dining",
        "category": "Fine Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Louvre Abu Dhabi & Saadiyat Cultural District",
        "eatery": "Beirut Sur Mer (Mamsha Saadiyat)",
        "cuisine": "Lebanese Seafood & Mezze",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 190,
        "rating_status": "Michelin Bib Gourmand",
        "category": "Casual Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Louvre Abu Dhabi & Saadiyat Cultural District",
        "eatery": "Antonia (Mamsha Saadiyat)",
        "cuisine": "Roman Pizza al Taglio & Italian",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 135,
        "rating_status": "Michelin Bib Gourmand",
        "category": "Casual Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Louvre Abu Dhabi & Saadiyat Cultural District",
        "eatery": "Pickl (Mamsha Saadiyat)",
        "cuisine": "Gourmet Cheeseburgers / Nashville Hot Chicken",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 65,
        "rating_status": "Award-Winning Burger Joint",
        "category": "Fast Casual"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Qasr Al Hosn / Cultural Foundation",
        "eatery": "Erth (Qasr Al Hosn)",
        "cuisine": "Modern Emirati Fine Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 420,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Qasr Al Hosn / Cultural Foundation",
        "eatery": "KFC (Hamdan Street)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Qasr Al Hosn / Cultural Foundation",
        "eatery": "Al Arish (Tourist Club / Corniche)",
        "cuisine": "Traditional Lebanese & Arabic Mezze",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 75,
        "rating_status": "Highly Rated Budget Gem",
        "category": "Casual Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Qasr Al Hosn / Cultural Foundation",
        "eatery": "Bheema Restaurant (Hamdan Street)",
        "cuisine": "North / South Indian Pure Veg Thali",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 25,
        "rating_status": "Authentic Indian Spot",
        "category": "Pure Vegetarian"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Qasr Al Watan / Emirates Palace",
        "eatery": "Talea by Antonio Guida (Emirates Palace)",
        "cuisine": "Preparata Italiana Fine Dining",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 650,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Qasr Al Watan / Emirates Palace",
        "eatery": "Hakkasan Abu Dhabi (Emirates Palace)",
        "cuisine": "High-End Cantonese",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 550,
        "rating_status": "1 Michelin Star",
        "category": "Michelin Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Qasr Al Watan / Emirates Palace",
        "eatery": "Le Café (Emirates Palace)",
        "cuisine": "Famous 24K Gold Flake Palace Cappuccino",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 110,
        "rating_status": "Iconic Luxury Tourist Ritual",
        "category": "Dessert & Cafe"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "The Corniche Beach / Heritage Village",
        "eatery": "McDonald's (Corniche Beach Front)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "The Corniche Beach / Heritage Village",
        "eatery": "Hardee's (Corniche Road)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Yas Island (Ferrari World / Warner Bros / SeaWorld)",
        "eatery": "McDonald's (Yas Mall Food Court)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Yas Island (Ferrari World / Warner Bros / SeaWorld)",
        "eatery": "KFC (Yas Mall Food Court)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Yas Island (Ferrari World / Warner Bros / SeaWorld)",
        "eatery": "Subway (Yas Mall)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Yas Island (Ferrari World / Warner Bros / SeaWorld)",
        "eatery": "Hardee's (Yas Mall)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Yas Island (Ferrari World / Warner Bros / SeaWorld)",
        "eatery": "Al Baik (Yas Mall)",
        "cuisine": "Broasted Chicken / Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Cult Favorite / Budget",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Yas Island (Ferrari World / Warner Bros / SeaWorld)",
        "eatery": "Texas Roadhouse (Yas Mall Cascade)",
        "cuisine": "American Steakhouse",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 120,
        "rating_status": "Family Casual",
        "category": "Casual Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Yas Island (Ferrari World / Warner Bros / SeaWorld)",
        "eatery": "Mamma Rossella (Inside Ferrari World)",
        "cuisine": "Certified Neapolitan Pizza",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 110,
        "rating_status": "Award-Winning Theme Park Dining",
        "category": "Casual Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Al Qana Waterfront & National Aquarium",
        "eatery": "Otoro (Al Qana)",
        "cuisine": "Modern Japanese / Omakase",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 210,
        "rating_status": "Michelin Selected",
        "category": "Casual Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Al Qana Waterfront & National Aquarium",
        "eatery": "Oii (Al Qana)",
        "cuisine": "Mediterranean / Tapas",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 170,
        "rating_status": "Michelin Selected",
        "category": "Casual Dining"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Al Qana Waterfront & National Aquarium",
        "eatery": "Cartel Coffee Roasters (Al Qana)",
        "cuisine": "Specialty Coffee & Bakes",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 45,
        "rating_status": "Artisanal Roaster",
        "category": "Dessert & Cafe"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Al Ain Oasis & Al Jahili Fort",
        "eatery": "McDonald's (Al Ain Mall)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Al Ain Oasis & Al Jahili Fort",
        "eatery": "KFC (Main Street Al Ain)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Al Ain Oasis & Al Jahili Fort",
        "eatery": "Al Fanar Restaurant & Cafe (Souq Zafarana)",
        "cuisine": "Traditional Emirati Cuisine",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 85,
        "rating_status": "Authentic Heritage Chain",
        "category": "Cultural Heritage"
    },
    {
        "emirate": "Abu Dhabi",
        "landmark": "Jebel Hafit Peak",
        "eatery": "Mercure Grand Peak Restaurant",
        "cuisine": "Buffet & Mountain Terrace",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 135,
        "rating_status": "Panoramic Mountain View",
        "category": "Casual Dining"
    },

    # ── SHARJAH ──
    {
        "emirate": "Sharjah",
        "landmark": "Sharjah Museum of Islamic Civ. & Souks",
        "eatery": "Al Baik (Al Majaz Waterfront)",
        "cuisine": "Fast Food / Broasted Chicken",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Cult Favorite / Budget",
        "category": "Fast Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Sharjah Museum of Islamic Civ. & Souks",
        "eatery": "McDonald's (Corniche Street)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Sharjah Museum of Islamic Civ. & Souks",
        "eatery": "KFC (King Faisal Street)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Sharjah Museum of Islamic Civ. & Souks",
        "eatery": "Subway (Buhaira Corniche)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Heart of Sharjah & Bank Street",
        "eatery": "Al Bahar Restaurant",
        "cuisine": "Charcoal Shawarma & Arabic Kebabs",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Authentic Heritage Street Eat",
        "category": "Street Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Al Noor Island & Rain Room",
        "eatery": "Noor Island Cafe (Inside Island)",
        "cuisine": "Artisan Salads, Pastries & Coffee",
        "dietary": "Strictly Vegetarian",
        "avg_cost_aed": 55,
        "rating_status": "Artistic Nature Retreat",
        "category": "Dessert & Cafe"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Al Majaz Waterfront",
        "eatery": "Shababeek",
        "cuisine": "Upscale Lebanese & Levantine",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 160,
        "rating_status": "Highly Rated Waterfront",
        "category": "Casual Dining"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Al Majaz Waterfront",
        "eatery": "Zahr El-Laymoun",
        "cuisine": "Traditional Oriental Lebanese",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 110,
        "rating_status": "Popular Waterfront Terrace",
        "category": "Casual Dining"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Al Majaz Waterfront",
        "eatery": "Marrybrown (Al Majaz)",
        "cuisine": "House-Grilled Fast-Food Chicken",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Casual",
        "category": "Fast Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Sharjah Safari & Mleiha Desert",
        "eatery": "Zanzibar Restaurant (Inside Sharjah Safari)",
        "cuisine": "African & International Buffet",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 85,
        "rating_status": "Safari Park Dining",
        "category": "Casual Dining"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Sharjah Safari & Mleiha Desert",
        "eatery": "Bystro Cafe (Mleiha Archaeological Centre)",
        "cuisine": "Gourmet Bistro & Desert Views",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 75,
        "rating_status": "Desert Archaeology Cafe",
        "category": "Casual Dining"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Khorfakkan Amphitheatre & Waterfall",
        "eatery": "McDonald's (Khorfakkan Corniche)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Khorfakkan Amphitheatre & Waterfall",
        "eatery": "KFC (Khorfakkan Beach)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Khorfakkan Amphitheatre & Waterfall",
        "eatery": "Al Marsa Floating Restaurant",
        "cuisine": "Fresh Gulf Seafood Grill",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 120,
        "rating_status": "Floating Marine Seafood",
        "category": "Casual Dining"
    },
    {
        "emirate": "Sharjah",
        "landmark": "Al Rafisah Dam (Khorfakkan)",
        "eatery": "Al Rafisah Dam Rest Area Cafe",
        "cuisine": "Cafeteria, Burgers & Arabic Tea",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Scenic Mountain Lake Cafe",
        "category": "Street Food"
    },

    # ── RAS AL KHAIMAH ──
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Jebel Jais Peak & World's Longest Zipline",
        "eatery": "1484 by Puro (Jebel Jais)",
        "cuisine": "International Alpine Bistro",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 185,
        "rating_status": "Highest Restaurant in UAE",
        "category": "Casual Dining"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Jebel Jais Peak & World's Longest Zipline",
        "eatery": "Puro Express (Viewing Deck)",
        "cuisine": "Coffee, Sandwiches & Snacks",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 45,
        "rating_status": "Mountain Deck Kiosk",
        "category": "Fast Casual"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Al Marjan Island & Beachfront",
        "eatery": "McDonald's (Al Hamra Mall)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Al Marjan Island & Beachfront",
        "eatery": "KFC (Al Hamra)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Al Marjan Island & Beachfront",
        "eatery": "Subway (Al Hamra)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Al Marjan Island & Beachfront",
        "eatery": "Marina Muse (Al Hamra Marina)",
        "cuisine": "British Gastropub & Seafood",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 150,
        "rating_status": "Highly Rated Waterfront",
        "category": "Casual Dining"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Al Marjan Island & Beachfront",
        "eatery": "Ula Ras Al Khaimah (Mövenpick Resort)",
        "cuisine": "Mediterranean Beach Club",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 220,
        "rating_status": "Trendy Coastal Dining",
        "category": "Beach Club & Dining"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Dhayah Fort & Old Town RAK",
        "eatery": "Al Saad Cafeteria (Al Rams / RAK)",
        "cuisine": "Local Cafeteria / Burgers & Karak",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 15,
        "rating_status": "Authentic Local Street Food",
        "category": "Street Food"
    },
    {
        "emirate": "Ras Al Khaimah",
        "landmark": "Jazirat Al Hamra (Ghost Town)",
        "eatery": "Hardee's (Sheikh Mohammed Bin Salem Rd)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },

    # ── FUJAIRAH ──
    {
        "emirate": "Fujairah",
        "landmark": "Snoopy Island (Al Aqah Beach)",
        "eatery": "Snoopy Island Bar & Grill (Sandy Beach)",
        "cuisine": "Beach BBQ, Pizza & Seafood",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 110,
        "rating_status": "Panoramic Island Beach View",
        "category": "Casual Dining"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Snoopy Island (Al Aqah Beach)",
        "eatery": "Waves Restaurant (Le Méridien Al Aqah)",
        "cuisine": "Oceanfront Seafood & Grill",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 240,
        "rating_status": "Upscale Resort Dining",
        "category": "Casual Dining"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Al Badiyah Mosque & Dibba Coast",
        "eatery": "McDonald's (Dibba Fujairah)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Al Badiyah Mosque & Dibba Coast",
        "eatery": "KFC (Dibba)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Al Badiyah Mosque & Dibba Coast",
        "eatery": "Dibba Rock Restaurant",
        "cuisine": "Local Seafood & Arabic Grills",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 60,
        "rating_status": "Local Coastal Gem",
        "category": "Casual Dining"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Fujairah Fort & City Centre",
        "eatery": "McDonald's (Fujairah City Centre)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Fujairah Fort & City Centre",
        "eatery": "Subway (Fujairah Mall)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Fujairah Fort & City Centre",
        "eatery": "KFC (Fujairah City Centre)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Fujairah Fort & Waterfront",
        "eatery": "Meshwar Restaurant",
        "cuisine": "Lebanese Grills & Mezze",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 65,
        "rating_status": "Highly Rated City Favorite",
        "category": "Casual Dining"
    },
    {
        "emirate": "Fujairah",
        "landmark": "Fujairah Fort & Waterfront",
        "eatery": "Wadi Al Neel Seafood",
        "cuisine": "Fresh Catch Arabian Seafood",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 90,
        "rating_status": "Beloved Local Catch Spot",
        "category": "Casual Dining"
    },

    # ── AJMAN ──
    {
        "emirate": "Ajman",
        "landmark": "Ajman Museum & Heritage District",
        "eatery": "McDonald's (Ajman Corniche)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Ajman",
        "landmark": "Ajman Museum & Heritage District",
        "eatery": "KFC (Sheikh Khalifa Bin Zayed St)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Ajman",
        "landmark": "Ajman Museum & Heritage District",
        "eatery": "Subway (Ajman City Centre)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Ajman",
        "landmark": "Ajman Museum & Heritage District",
        "eatery": "Al Baik (Ajman City Centre)",
        "cuisine": "Fast Food / Broasted Chicken",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Cult Favorite / Budget",
        "category": "Fast Food"
    },
    {
        "emirate": "Ajman",
        "landmark": "Ajman Museum & Heritage District",
        "eatery": "Al Safeenah Restaurant (Old Town Souk)",
        "cuisine": "Traditional Arabic & Local Grills",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 40,
        "rating_status": "Authentic Local Heritage",
        "category": "Street Food"
    },
    {
        "emirate": "Ajman",
        "landmark": "Al Zorah Nature Reserve & Marina 1",
        "eatery": "The View Restaurant (Al Zorah Marina)",
        "cuisine": "Contemporary Mediterranean Waterfront",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 140,
        "rating_status": "Scenic Mangrove Dining",
        "category": "Casual Dining"
    },
    {
        "emirate": "Ajman",
        "landmark": "Al Zorah Nature Reserve & Marina 1",
        "eatery": "Shakespeare and Co. (Al Zorah Marina)",
        "cuisine": "European Bistro & Cafe",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 95,
        "rating_status": "Waterfront Cafe",
        "category": "Casual Dining"
    },
    {
        "emirate": "Ajman",
        "landmark": "Ajman Corniche",
        "eatery": "Sultan Saray",
        "cuisine": "Authentic Turkish Charcoal Grills",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 80,
        "rating_status": "Highly Rated Corniche",
        "category": "Casual Dining"
    },

    # ── UMM AL QUWAIN ──
    {
        "emirate": "Umm Al Quwain",
        "landmark": "Dreamland Aqua Park",
        "eatery": "Dreamland Aqua Park Snack Bar",
        "cuisine": "Burgers, Fries & Soft Drinks",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 45,
        "rating_status": "Waterpark Food Court",
        "category": "Fast Food"
    },
    {
        "emirate": "Umm Al Quwain",
        "landmark": "Dreamland Aqua Park",
        "eatery": "McDonald's (King Faisl St, UAQ)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Umm Al Quwain",
        "landmark": "Dreamland Aqua Park",
        "eatery": "KFC (Etihad Road, UAQ)",
        "cuisine": "Fast Food",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 35,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Umm Al Quwain",
        "landmark": "Dreamland Aqua Park",
        "eatery": "Subway (UAQ Mall)",
        "cuisine": "Sandwiches",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 30,
        "rating_status": "Popular Global Chain",
        "category": "Fast Food"
    },
    {
        "emirate": "Umm Al Quwain",
        "landmark": "Kite Beach Center UAQ",
        "eatery": "Kite Beach Center Café",
        "cuisine": "Wood-Fired Pizza & Healthy Bowls",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 75,
        "rating_status": "Highly Rated Bohemian Eco-Café",
        "category": "Casual Dining"
    },
    {
        "emirate": "Umm Al Quwain",
        "landmark": "Umm Al Quwain Fort & Old Town",
        "eatery": "Wadi Al Neel UAQ",
        "cuisine": "Fresh Fried & Grilled Fish",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 65,
        "rating_status": "Popular Local Seafood",
        "category": "Casual Dining"
    },
    {
        "emirate": "Umm Al Quwain",
        "landmark": "Umm Al Quwain Mangrove Beach",
        "eatery": "Mangrove Beach Kiosk & Cafe",
        "cuisine": "Clean Shawarma, Karak & Fresh Juices",
        "dietary": "Veg & Non-Veg",
        "avg_cost_aed": 25,
        "rating_status": "Eco-Tourism Kiosk",
        "category": "Street Food"
    }
]

# ─────────────────────────────────────────────
# BRAND LOGO & VISUAL IDENTITY MAPPINGS
# ─────────────────────────────────────────────
import urllib.parse

BRAND_DOMAINS = {
    # Global & Regional Fast-Food & Casual Giants
    "mcdonald": ("McDonald's", "mcdonalds.com", "🍔"),
    "kfc": ("KFC", "kfc.com", "🍗"),
    "subway": ("Subway", "subway.com", "🥪"),
    "hardee": ("Hardee's", "hardees.com", "⭐"),
    "al baik": ("Al Baik", "al-baik.com", "🍗"),
    "shake shack": ("Shake Shack", "shakeshack.com", "🍔"),
    "five guys": ("Five Guys", "fiveguys.com", "🍔"),
    "texas roadhouse": ("Texas Roadhouse", "texasroadhouse.com", "🥩"),
    "cheesecake factory": ("The Cheesecake Factory", "thecheesecakefactory.com", "🍰"),
    "din tai fung": ("Din Tai Fung", "dintaifungusa.com", "🥟"),
    "marrybrown": ("Marrybrown", "marrybrown.com", "🍗"),
    "pret a manger": ("Pret A Manger", "pret.com", "☕"),
    "starbucks": ("Starbucks", "starbucks.com", "☕"),
    "tim horton": ("Tim Hortons", "timhortons.com", "☕"),
    "pizza hut": ("Pizza Hut", "pizzahut.com", "🍕"),
    "cinnabon": ("Cinnabon", "cinnabon.com", "🥮"),
    "baskin robbins": ("Baskin Robbins", "baskinrobbins.com", "🍦"),
    "dunkin": ("Dunkin'", "dunkindonuts.com", "🍩"),
    "nando": ("Nando's", "nandos.com", "🐔"),
    "burger king": ("Burger King", "burgerking.com", "🍔"),
    "wendy": ("Wendy's", "wendys.com", "🍔"),
    "popeye": ("Popeyes", "popeyes.com", "🍗"),
    "papa john": ("Papa John's", "papajohns.com", "🍕"),
    "domino": ("Domino's", "dominos.com", "🍕"),
    "krispy kreme": ("Krispy Kreme", "krispykreme.com", "🍩"),
    "texas chicken": ("Texas Chicken", "texaschicken.com", "🍗"),
    "wagamama": ("Wagamama", "wagamama.com", "🍜"),
    "caffe nero": ("Caffè Nero", "caffenero.com", "☕"),
    "caribou": ("Caribou Coffee", "cariboucoffee.com", "☕"),
    "costa": ("Costa Coffee", "costacoffee.ae", "☕"),
    "chili": ("Chili's", "chilis.com", "🌶️"),
    "pf chang": ("P.F. Chang's", "pfchangs.com", "🥢"),
    
    # Acclaimed Local & International Flagships
    "al fanar": ("Al Fanar Emirati Restaurant", "alfanarrestaurant.com", "🏺"),
    "arabian tea house": ("Arabian Tea House", "arabianteahouse.com", "🫖"),
    "zuma": ("Zuma", "zumarestaurant.com", "🍣"),
    "3fils": ("3Fils", "3fils.com", "🍱"),
    "11 woodfire": ("11 Woodfire", "11woodfire.com", "🔥"),
    "timeout market": ("Time Out Market", "timeoutmarket.com", "🍽️"),
    "time out market": ("Time Out Market", "timeoutmarket.com", "🍽️"),
    "gordon ramsay": ("Bread Street Kitchen by Gordon Ramsay", "gordonramsayrestaurants.com", "👨‍🍳"),
    "bread street kitchen": ("Bread Street Kitchen", "gordonramsayrestaurants.com", "👨‍🍳"),
    "1484 by puro": ("1484 by Puro", "visitjebeljais.com", "🏔️"),
    "puro": ("Puro Jebel Jais", "visitjebeljais.com", "🏔️"),
    "mamma rossella": ("Mamma Rossella Trattoria", "ferrariworldabudhabi.com", "🏎️"),
    "at.mosphere": ("At.mosphere Burj Khalifa", "burjkhalifa.ae", "🏙️"),
    "ossiano": ("Ossiano Underwater Dining", "atlantis.com", "🦈"),
    "dinner by heston": ("Dinner by Heston Blumenthal", "atlantis.com", "✨"),
    "la mar": ("La Mar by Gastón Acurio", "atlantis.com", "🐟"),
    "al muntaha": ("Al Muntaha Burj Al Arab", "jumeirah.com", "⛵"),
    "pierchic": ("Pierchic Overwater Restaurant", "jumeirah.com", "🌊"),
    "saravanaa": ("Saravanaa Bhavan", "saravanabhavan.com", "🌿"),
    "sangeetha": ("Sangeetha Vegetarian", "sangeethaveg.com", "🌿"),
    "boca": ("BOCA DIFC", "boca.ae", "🍷"),
    "catch 22": ("Catch 22", "catch22.ae", "🍔"),
    "koko bay": ("Koko Bay", "kokobay.co", "🏖️"),
    "zaatar w zeit": ("Zaatar W Zeit", "zaatarwzeit.net", "🥙"),
    "panda chinese": ("Panda Chinese", "pandachinese.ae", "🥡"),
    "fouquet": ("Fouquet's Abu Dhabi", "louvreabudhabi.ae", "🏛️"),
    "hakkasan": ("Hakkasan", "mandarinoriental.com", "🏮"),
    "le café": ("Le Café Emirates Palace", "mandarinoriental.com", "☕"),
    "erth": ("Erth Qasr Al Hosn", "erth.ae", "👑"),
    "last exit": ("Last Exit Food Trucks", "lastexit.ae", "🚚"),
    "snoopy island bar": ("Snoopy Island Bar & Grill", "sandybeach.ae", "🏝️"),
    "al rafisah": ("Al Rafisah Dam Cafe", "shurooq.gov.ae", "🚣"),
    "noor island cafe": ("Noor Island Cafe", "alnoorisland.ae", "🦋"),
    "sedr bites": ("Sedr Bites Hatta", "visithatta.com", "⛰️"),
    "the view restaurant": ("The View Restaurant", "theviewpalm.ae", "🌴"),
    "pickl": ("Pickl", "eatpickl.com", "🍔"),
    "salt": ("SALT", "find-salt.com", "🍔"),
    "bosnian house": ("Bosnian House", "bosnianhouse.net", "🥩"),
    "dreamland": ("Dreamland Aqua Park Cafe", "dreamlanduae.com", "🏊"),
    "ula": ("Ula Beach Lounge", "ularasalkhaimah.com", "🌅"),
}

def get_eatery_brand_info(e):
    """
    Returns authentic brand logo URL, clean brand name,
    themed emblem, and Google Maps search query for any UAE eatery.
    """
    name = e["eatery"]
    name_lower = name.lower()
    
    brand_name = name.split(" (")[0]
    domain = None
    emblem_icon = "🍴"
    
    for k, (b_name, b_domain, b_icon) in BRAND_DOMAINS.items():
        if k in name_lower:
            brand_name = b_name
            domain = b_domain
            emblem_icon = b_icon
            break
            
    if domain:
        logo_url = f"https://www.google.com/s2/favicons?domain={domain}&sz=128"
    else:
        # Fallback to category / cuisine logo
        cuisine = e.get("cuisine", "").lower()
        if "vegetarian" in cuisine or e.get("dietary") == "Strictly Vegetarian":
            domain = "saravanabhavan.com"
            emblem_icon = "🌱"
        elif "seafood" in cuisine or "fish" in cuisine:
            domain = "jumeirah.com"
            emblem_icon = "🐟"
        elif "burger" in cuisine or "fast food" in cuisine:
            domain = "mcdonalds.com"
            emblem_icon = "🍔"
        elif "coffee" in cuisine or "cafe" in cuisine or "tea" in cuisine:
            domain = "starbucks.com"
            emblem_icon = "☕"
        elif "steak" in cuisine or "grill" in cuisine:
            domain = "texasroadhouse.com"
            emblem_icon = "🥩"
        elif "chinese" in cuisine or "asian" in cuisine or "japanese" in cuisine:
            domain = "dintaifungusa.com"
            emblem_icon = "🥢"
        elif "italian" in cuisine or "pizza" in cuisine:
            domain = "pizzahut.com"
            emblem_icon = "🍕"
        else:
            domain = "alfanarrestaurant.com"
            emblem_icon = "🏺"
            
        logo_url = f"https://www.google.com/s2/favicons?domain={domain}&sz=128"
        
    query_str = f"{e['eatery']} {e.get('landmark', '')} {e.get('emirate', '')} UAE"
    maps_url = f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote_plus(query_str)}"
    
    return {
        "brand_name": brand_name,
        "logo_url": logo_url,
        "emblem_icon": emblem_icon,
        "maps_url": maps_url
    }
