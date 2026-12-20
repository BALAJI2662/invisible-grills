"""All website text lives here. Edit the words, then run:  python build.py"""

# ---------------------------------------------------------------- services
# img = file name in images/ (without .jpg)
SERVICES = [
    {
        "slug": "invisible-grills-for-balcony",
        "name": "Invisible Grills for Balcony",
        "nav": "Balcony Invisible Grills",
        "img": "invisible-grill-balcony-cloudy",
        "alt": "Invisible grill installed on an apartment balcony with open city view",
        "card": "Keep kids and pets safe on the balcony without blocking the view, light or breeze.",
        "meta_title": "Invisible Grills for Balcony in {city} | Free Site Visit",
        "meta_desc": "Invisible grills for balconies in {city}. 316 stainless steel cables, child and pet safe, no blocked view. Call for a free site visit and quote.",
        "intro": [
            "Your balcony is the best part of your home: morning tea, evening breeze, the view. But on a high floor, an open balcony is a constant worry when you have small children or pets.",
            "Invisible grills solve this. Thin, strong stainless steel cables are fixed close together from top to bottom. From a few steps away they almost disappear, so the balcony still feels open, but it is closed for safety.",
        ],
        "benefits": [
            "Child safe: cable gap is small enough that a child cannot slip through",
            "Pet safe: cats and dogs cannot jump or fall out",
            "Full view: no heavy bars, no boxed-in feeling",
            "Light and air: nothing blocks the breeze or sunlight",
            "No rust: stainless steel cables, made for rain and sun",
            "Neat finish: cables run in aluminium tracks, fixed top and bottom",
        ],
        "ideal": ["High-rise apartments", "Homes with small children", "Homes with cats or dogs", "Senior citizens living alone"],
        "faqs": [
            ("Do I need society permission for balcony invisible grills?",
             "Most societies allow invisible grills because they do not change how the building looks from outside. If your society has rules, we can share photos and details for approval."),
            ("Can I still use my balcony for drying clothes and plants?",
             "Yes. The grill is on the outer side of the balcony, so you use the balcony exactly as before."),
        ],
    },
    {
        "slug": "invisible-grills-for-windows",
        "name": "Invisible Grills for Windows",
        "nav": "Window Invisible Grills",
        "img": "invisible-grill-window-duct",
        "alt": "Invisible grill cables fixed on a window with clips and cross wire",
        "card": "Safe windows for kids' rooms and bedrooms, without the jail look of iron grills.",
        "meta_title": "Invisible Grills for Windows in {city} | Child Safe Windows",
        "meta_desc": "Window invisible grills in {city}. Stop children falling from open windows. Stainless steel cables, clean look. Call for a free site visit.",
        "intro": [
            "Open windows on a high floor are a real risk for children who climb on beds, sofas and window sills. Old iron grills fix the risk but make the room look like a cage.",
            "Window invisible grills give the same safety with a clean, modern look. The cables sit inside the window frame, you can still open and close the window, and the room keeps its light.",
        ],
        "benefits": [
            "Stops children climbing out of open windows",
            "Window still opens and closes normally",
            "No dark shadows or bars across the room",
            "Fits sliding, casement and fixed windows",
            "Stainless steel cables, no rust and no painting",
            "Easy to clean, just wipe",
        ],
        "ideal": ["Kids' rooms", "Bedrooms on high floors", "Windows next to beds or sofas", "French windows"],
        "faqs": [
            ("Will a window grill stop me from opening the window?",
             "No. We fix the cables so the window opens and closes as usual. We check this during the site visit."),
            ("Can you fit grills on sliding windows?",
             "Yes. We fit invisible grills on sliding, casement and fixed windows."),
        ],
    },
    {
        "slug": "invisible-grills-for-duct-and-utility-area",
        "name": "Invisible Grills for Duct & Utility Area",
        "nav": "Duct & Utility Area Grills",
        "img": "invisible-grill-with-cloth-hanger",
        "alt": "Utility balcony with invisible grill and ceiling cloth hanger",
        "card": "Close open ducts and utility balconies safely, and keep them usable for drying clothes.",
        "meta_title": "Invisible Grills for Duct & Utility Area in {city}",
        "meta_desc": "Invisible grills for open ducts and utility balconies in {city}. Safe, clean and rust free. Call for a free site visit and quote.",
        "intro": [
            "Open ducts and utility balconies are often forgotten, but they are open drops too. Children, pets and even things like phones and clothes can fall through.",
            "An invisible grill closes the open side while keeping light and ventilation, which a duct and a utility area need.",
        ],
        "benefits": [
            "Closes open drops in ducts and utility areas",
            "Keeps ventilation and light for the kitchen and bathroom",
            "Works with ceiling cloth hangers",
            "Stops things from falling down the duct",
            "No rust in wet areas",
            "Neat look that matches the main balcony",
        ],
        "ideal": ["Open duct areas", "Utility balconies", "Kitchen-side balconies", "Service areas"],
        "faqs": [
            ("Will a grill in the duct area block ventilation?",
             "No. The cables are thin and spaced apart, so air and light pass through freely."),
        ],
    },
    {
        "slug": "invisible-grills-for-high-rise-apartments",
        "name": "Invisible Grills for High-Rise Apartments",
        "nav": "High-Rise Apartment Grills",
        "img": "invisible-grill-highrise-city-view",
        "alt": "Invisible grill on a high-rise apartment balcony overlooking the city",
        "card": "Made for high floors: strong cables, tight tension, and a view that stays open.",
        "meta_title": "Invisible Grills for High-Rise Apartments in {city}",
        "meta_desc": "Invisible grills for high-rise apartments in {city}. Strong tensioned stainless steel cables, child and pet safe, full view. Call now.",
        "intro": [
            "On the 10th, 20th or 30th floor, the view is the reason you bought the flat, and the height is the reason you worry.",
            "Our invisible grills are installed under high tension, so each cable stays straight and firm. You keep your skyline view and get a balcony that is safe for the whole family.",
        ],
        "benefits": [
            "Built for high floors and strong wind",
            "Each cable is tensioned so it stays firm",
            "Keeps the full skyline view",
            "Suits most gated community rules",
            "No change to how the building looks from outside",
            "Installed by a trained team",
        ],
        "ideal": ["Gated communities", "Towers above 5 floors", "New flats before moving in", "Rented flats with kids"],
        "faqs": [
            ("Are invisible grills safe on very high floors?",
             "Yes. They are made for high floors. The cables are fixed into strong aluminium tracks and tensioned so they stay firm in wind."),
        ],
    },
    {
        "slug": "invisible-grills-for-independent-houses-and-villas",
        "name": "Invisible Grills for Independent Houses & Villas",
        "nav": "Houses & Villas",
        "img": "invisible-grill-independent-house",
        "alt": "Invisible grill on the balcony of an independent house with coconut tree",
        "card": "Balconies, staircases and open sides of independent houses and villas, made safe.",
        "meta_title": "Invisible Grills for Independent Houses & Villas in {city}",
        "meta_desc": "Invisible grills for independent houses and villas in {city}. Balconies, open sides and staircases. Free site visit. Call now.",
        "intro": [
            "Independent houses and villas have more open sides: front balconies, back balconies, staircase landings and terraces.",
            "We cover each opening with invisible grills that match your home, so it stays beautiful from the road and safe from the inside.",
        ],
        "benefits": [
            "Covers balconies, open sides and landings",
            "Keeps the elevation of your house beautiful",
            "Works with any railing: steel, glass or concrete",
            "Child and pet safe",
            "Stainless steel, no rust and no painting",
            "Custom made for each opening",
        ],
        "ideal": ["Independent houses", "Villas and row houses", "Duplex homes", "Homes with garden views"],
        "faqs": [
            ("Can you match the grill to my railing?",
             "Yes. We fix the tracks so they sit neatly with your existing railing, whether it is steel, glass or concrete."),
        ],
    },
    {
        "slug": "horizontal-invisible-grills",
        "name": "Horizontal Invisible Grills",
        "nav": "Horizontal Invisible Grills",
        "img": "invisible-grill-horizontal-cables",
        "alt": "Horizontal invisible grill cables on a balcony with glass railing",
        "card": "Cables run side to side: a modern look for wide balconies and glass railings.",
        "meta_title": "Horizontal Invisible Grills in {city} | Modern Balcony Safety",
        "meta_desc": "Horizontal invisible grills in {city}. Modern look for wide balconies and glass railings. Stainless steel cables. Call for a free quote.",
        "intro": [
            "Most invisible grills run top to bottom. For some balconies, especially wide ones with glass railings, cables running side to side look better.",
            "Horizontal invisible grills give a clean, modern look and the same safety. We help you choose the right direction during the site visit.",
        ],
        "benefits": [
            "Modern, architectural look",
            "Great for wide balconies",
            "Pairs well with glass railings",
            "Same strength as vertical grills",
            "Stainless steel cables, no rust",
            "We advise the best direction for your space",
        ],
        "ideal": ["Wide balconies", "Glass railings", "Modern interiors", "Corner balconies"],
        "faqs": [
            ("Vertical or horizontal: which is better?",
             "Both are equally safe. Vertical is the most common and hardest to climb. Horizontal looks more modern on wide balconies. We help you choose during the site visit."),
        ],
    },
]

# ---------------------------------------------------------------- home page
HERO = {
    "badge": "Invisible Grills in {city}",
    "h1": 'Keep Your Family Safe.<br><span class="hl">Keep Your View.</span>',
    "sub": "Invisible grills for balconies and windows. Strong stainless steel cables that keep children and pets safe, without blocking the view, light or breeze.",
    "ticks": [
        "Child and pet safe balconies",
        "316 grade stainless steel, no rust",
        "Free site visit and measurement",
    ],
}

TRUST = [
    ("eye", "Full View", "No bars, no cage look"),
    ("child", "Child & Pet Safe", "Small cable gap"),
    ("shield", "Rust Free", "316 stainless steel"),
    ("ruler", "Free Site Visit", "Measure & quote"),
]

WHY = [
    ("View", "Thin cables, the view stays open", "Thick bars block the view"),
    ("Look", "Modern, clean, almost invisible", "Heavy, cage-like"),
    ("Light & air", "Full sunlight and breeze", "Bars cast shadows"),
    ("Rust", "Stainless steel, no rust", "Rusts, needs painting"),
    ("Maintenance", "Just wipe to clean", "Repainting every few years"),
    ("Emergency", "Cables can be cut open with a cutter", "Hard to cut through"),
    ("Building rules", "Usually allowed by societies", "Often not allowed"),
]

STEPS = [
    ("Call or WhatsApp", "Tell us your area and what you want covered: balcony, window or duct."),
    ("Free site visit", "We visit as early as possible, measure, and show you cable and spacing options."),
    ("Clear quote", "You get a simple price based on the area. No hidden charges."),
    ("Clean installation", "Our trained team installs, tensions each cable and cleans up after."),
]

FAQS = [
    ("What are invisible grills?",
     "Invisible grills are thin, high-strength stainless steel cables fixed close together in aluminium tracks. They act like a grill for safety, but because the cables are thin, they look almost invisible from a few steps away."),
    ("Are invisible grills safe for children and pets?",
     "Yes. That is what they are made for. The cables are fixed under tension with a small gap, so children and pets cannot slip through."),
    ("Will invisible grills block my view?",
     "No. The cables are only a few millimetres thick, so you keep your view, sunlight and breeze. Most guests do not notice them at first."),
    ("Do invisible grills rust?",
     "We use 316 grade stainless steel cables, which are made to resist rust in rain and sun. You never need to paint them."),
    ("How much do invisible grills cost?",
     "{price_line}The final price depends on the size of the area (in square feet), the cable thickness and the gap between cables. Call us for a free site visit and we will give you an exact quote."),
    ("How long does installation take?",
     "It depends on the size of the area. We tell you the exact time during the free site visit, and our team cleans up after the work."),
    ("Can invisible grills be cut in an emergency?",
     "Yes. In an emergency like a fire, the cables can be cut open with a cable cutter, which is much harder with iron grills."),
    ("Which areas do you serve?",
     "We serve homes across {city}, including {areas}. Call us to confirm your area."),
]

ABOUT = [
    "We are a {city} team that does one thing: invisible grills. Because we focus on a single product, we know it deeply, from choosing the right cable and spacing for your balcony to tensioning every cable correctly. We were formerly known as MSN Invisible Grills: same team, same phone number, new name.",
    "Most of our customers are families on high floors who want their children and pets safe, but do not want their balcony to feel like a cage. Every job starts with a free site visit, a clear price and a clean installation.",
]


# Short descriptions for each photo: used as alt text (for Google Images)
# and as the caption under each photo on the gallery page.
PHOTO_CAPTIONS = {
    "hero-invisible-grill-skyline-view": "Balcony invisible grill with an open city skyline view",
    "invisible-grill-apartment-balcony": "Invisible grill on an apartment balcony",
    "invisible-grill-balcony-cloudy": "Balcony invisible grill with a clear, open view",
    "invisible-grill-cable-detail": "Close-up of 316 stainless steel invisible grill cables",
    "invisible-grill-curved-balcony-sunset": "Invisible grill on a curved balcony at sunset",
    "invisible-grill-curved-balcony-wide": "Wide view of a curved balcony with invisible grills",
    "invisible-grill-highrise-city-view": "High-rise apartment balcony with invisible grills and city view",
    "invisible-grill-horizontal-cables": "Horizontal invisible grill cables on a balcony",
    "invisible-grill-independent-house": "Invisible grills on an independent house",
    "invisible-grill-independent-house-closeup": "Close-up of invisible grills on an independent house",
    "invisible-grill-night-premium": "Balcony invisible grill at night",
    "invisible-grill-night-premium-2": "Invisible grill balcony lit up at night",
    "invisible-grill-window-duct": "Invisible grill on a window and duct area",
    "invisible-grill-with-cloth-hanger": "Utility area invisible grill with cloth hanger",
    "invisible-grill-highrise-open-view": "High-rise balcony invisible grill with a wide open view",
    "invisible-grill-glass-railing-balcony": "Invisible grill above a glass railing balcony",
    "invisible-grill-horizontal-apartment-view": "Horizontal invisible grill cables on an apartment balcony",
}


# Unique local content for each area page. Keep it true: describe the area and
# how invisible grills suit its homes. Do not claim jobs in a place unless the
# client confirms them. "near" = real localities around the area.
# "links" = other area pages on this site that are close by.
AREA_INFO = {
    "Whitefield": {
        "meta": "Invisible grills in Whitefield for high-rise flats and villas near ITPL, Hoodi and Varthur. Child and pet safe. Free site visit.",
        "intro": "Whitefield has grown from an old settlement into one of Bangalore's biggest IT hubs around ITPL. Most families here live in large gated apartment communities, many on high floors, along with villa projects towards Varthur and Kadugodi.",
        "homes": "On a high floor, an open balcony is a real worry for parents and pet owners. Invisible grills close the gap with thin stainless steel cables, so the balcony stays safe without blocking the view or the breeze. Because they are hard to see from outside, many apartment associations prefer them to traditional box grills, which keeps the building's look uniform.",
        "tips": ["Check your association's rules first. We can share photos and specifications for their approval.", "For balconies above the 5th floor, a closer cable gap is a good choice for families with small children.", "Villas often need grills on windows, staircases and terraces too. We cover all of them in one visit."],
        "near": "ITPL, Hoodi, Brookefield, Kadugodi, Varthur, Mahadevapura",
        "links": ["Bellandur", "Sarjapur Road"],
        "faq": ("Will my apartment association in Whitefield allow invisible grills?", "Many associations allow them because they are almost invisible from outside and keep the building's look the same. Rules differ, so check with your association. We can give you photos and specifications to share with them."),
    },
    "RR Nagar": {
        "meta": "Invisible grills in RR Nagar (Rajarajeshwari Nagar) for independent houses and apartments. Balconies, windows, ducts. Free site visit.",
        "intro": "Rajarajeshwari Nagar is a well-planned residential area off Mysore Road, known for its wide roads and many independent and duplex houses, with newer apartment buildings coming up around it.",
        "homes": "Independent houses here usually have several openings to secure: front balconies, bedroom windows, staircase gaps and terraces. Invisible grills protect all of these while keeping the house open and airy, without the heavy look of iron grills.",
        "tips": ["In duplex homes, the inner staircase gap and first-floor balcony are the first places to secure for small children.", "Terrace edges with low parapet walls can be made safe with horizontal or vertical cables.", "Replacing old iron grills? We can suggest which openings suit invisible grills best."],
        "near": "Ideal Homes Township, BEML Layout, Nagarbhavi, Kenchenahalli, Mysore Road",
        "links": ["Kengeri", "Kanakapura Road"],
        "faq": ("Can you install invisible grills on a duplex staircase in RR Nagar?", "Yes. Staircase gaps and inner balconies in duplex homes are common places for invisible grills. We check the wall and railing during the free site visit and suggest the right cable gap."),
    },
    "Kanakapura Road": {
        "meta": "Invisible grills on Kanakapura Road for new high-rise apartments near Konanakunte and Thalaghattapura. Free site visit and quote.",
        "intro": "Kanakapura Road has become one of South Bangalore's busiest apartment corridors, with new high-rise projects from Konanakunte and Doddakallasandra out to Thalaghattapura and beyond.",
        "homes": "Many families here are moving into newly handed-over flats. The best time to fit invisible grills is before you move in, while the balconies are empty and the work is quick and clean. Your children and pets are safe from the first day.",
        "tips": ["Book the site visit soon after handover so grills are ready before you move in.", "Wide balconies in new towers often look best with a slim, powder-coated track that matches the railing.", "Ask your builder or association about fixing rules for the balcony ceiling and walls."],
        "near": "Konanakunte, Doddakallasandra, Thalaghattapura, Vajarahalli, Raghuvanahalli",
        "links": ["Bannerghatta Road", "RR Nagar"],
        "faq": ("Should I install invisible grills before moving into my new flat on Kanakapura Road?", "Yes, if you can. An empty balcony makes the work quicker and cleaner, and your family is safe from the first day you move in."),
    },
    "Kengeri": {
        "meta": "Invisible grills in Kengeri and Kengeri Satellite Town for houses and apartments. Windows, balconies, duct areas. Free site visit.",
        "intro": "Kengeri, on the western edge of Bangalore along Mysore Road, is a mix of established independent houses in Kengeri Satellite Town and newer apartment projects around it.",
        "homes": "Homes here often have open duct areas, utility balconies and windows that face open land. Invisible grills keep these openings safe for children and pets while letting in light and air, and they do not rust in the rain because the cables are stainless steel.",
        "tips": ["Utility and duct areas are often missed. They are just as risky for small children as the main balcony.", "For windows that open outward, we fix the grill so the window still opens fully.", "Corner flats with two open sides may need cables on both faces. We measure both during the visit."],
        "near": "Kengeri Satellite Town, Mysore Road, Ullal, Kommaghatta, Nagadevanahalli",
        "links": ["RR Nagar", "Kanakapura Road"],
        "faq": ("Can invisible grills be fixed on duct and utility areas in Kengeri?", "Yes. Duct and utility areas are some of the most common places we fix invisible grills, because they are open and often near where children play. We can also add a cloth-drying hanger in utility areas."),
    },
    "Electronic City": {
        "meta": "Invisible grills in Electronic City Phase 1 and 2 for apartment balconies and windows. Child and pet safe. Free site visit.",
        "intro": "Electronic City, home to some of India's best-known IT campuses, is surrounded by large apartment communities in Phase 1, Phase 2 and along Hosa Road, where many working families live.",
        "homes": "When both parents work, peace of mind about the balcony matters. Invisible grills make balconies and windows safe for children and pets while keeping the flat open and bright. The cables are strong 316 stainless steel, so they stay rust-free for years.",
        "tips": ["Tell us your preferred visit time and we will plan around your work schedule.", "Renting? Check with your owner first. Invisible grills are neat and usually welcome because they protect the property too.", "Balcony plus bedroom windows in one visit saves time and gives a single quote."],
        "near": "Electronic City Phase 1, Phase 2, Hosa Road, Neeladri Nagar, Bommasandra, Hebbagodi",
        "links": ["Bannerghatta Road", "Bellandur"],
        "faq": ("I live in a rented flat in Electronic City. Can I install invisible grills?", "Yes, with your owner's permission. Many owners are happy to allow them because they make the flat safer and look neat. We can share photos and details you can send to your owner."),
    },
    "Bellandur": {
        "meta": "Invisible grills in Bellandur for lake-view and high-rise apartments near ORR and Ecospace. Keep your view, keep kids safe.",
        "intro": "Bellandur sits along the Outer Ring Road near Ecospace and Bellandur Lake, with dense high-rise apartments housing many IT professionals and young families.",
        "homes": "If your flat looks out over the lake or the city, you do not want to block that view with a heavy grill. Invisible grills use thin cables that almost disappear from a few feet away, so you keep the view while the balcony stays safe.",
        "tips": ["For view-facing balconies, a slimmer cable gives the cleanest look.", "High-rise balconies get strong wind. We tension every cable properly so it stays tight over time.", "Pair the balcony with window grills in children's rooms for full peace of mind."],
        "near": "Ecospace, Kadubeesanahalli, Haralur, Kaikondrahalli, Green Glen Layout, Devarabisanahalli",
        "links": ["Sarjapur Road", "Whitefield"],
        "faq": ("Will invisible grills block the lake view from my Bellandur flat?", "No. The cables are thin stainless steel and are spaced apart, so from inside your home the view stays almost fully open. That is the main reason people choose them over regular grills."),
    },
    "Sarjapur Road": {
        "meta": "Invisible grills on Sarjapur Road for gated community apartments and villas near Kodathi, Dommasandra and Carmelaram.",
        "intro": "Sarjapur Road is one of Bangalore's largest residential belts, lined with big gated communities and villa projects from Kaikondrahalli and Carmelaram out to Dommasandra and Sarjapur town.",
        "homes": "Gated communities here have many young families with children and pets. Invisible grills let kids use the balcony safely while the community keeps a clean, uniform look from outside, which is why many associations prefer them.",
        "tips": ["Large balconies with wide spans need the right cable thickness. We check this during the free visit.", "Villas often need grills on balconies, windows and the staircase. One visit covers all of them.", "Share your association's guidelines with us, and we will follow them for the installation."],
        "near": "Kaikondrahalli, Carmelaram, Kodathi, Dommasandra, Chikkabellandur, Sarjapur",
        "links": ["Bellandur", "Whitefield"],
        "faq": ("Do you install invisible grills in villas on Sarjapur Road?", "Yes. In villas we usually fit balconies, large windows, staircase gaps and terraces. We measure everything in one free site visit and give a single clear quote."),
    },
    "Bannerghatta Road": {
        "meta": "Invisible grills on Bannerghatta Road for apartments and houses in Arekere, Hulimavu and Gottigere. Free site visit and quote.",
        "intro": "Bannerghatta Road runs from the city towards Bannerghatta National Park, with a mix of older apartment buildings, new high-rises and independent houses in Arekere, Hulimavu, Gottigere and around.",
        "homes": "Older buildings here often have bulky iron grills that rust and block light. Invisible grills are a lighter, modern option that keeps windows and balconies safe while making the room brighter. In newer high-rises, they protect children on upper floors without closing in the balcony.",
        "tips": ["Replacing old iron grills can make a room feel much bigger and brighter.", "Stainless steel cables do not rust, so there is no repainting every few years.", "For ground and first floors, ask us about combining invisible grills with your existing security."],
        "near": "Arekere, Hulimavu, Gottigere, Bilekahalli, JP Nagar, BTM Layout",
        "links": ["Kanakapura Road", "Electronic City"],
        "faq": ("Can invisible grills replace my old iron window grills on Bannerghatta Road?", "In many homes, yes. Invisible grills are mainly a child and pet safety product, not burglar protection, so for ground-floor windows we will tell you honestly what works best during the free site visit."),
    },
    "Hebbal": {
        "meta": "Invisible grills in Hebbal for high-rise apartments near Manyata Tech Park and the airport road. Child and pet safe. Free visit.",
        "intro": "Hebbal, at the start of the airport road and close to Manyata Tech Park and Hebbal Lake, has many premium high-rise apartments along with established homes in nearby Sahakar Nagar and RT Nagar.",
        "homes": "Premium high-rises here often have large balconies with open city and lake views. Invisible grills keep these balconies safe for children and pets with a slim, clean finish that suits modern homes and does not spoil the view.",
        "tips": ["Choose a track colour that matches your balcony railing for the neatest look.", "Large glass-railing balconies can also take invisible grills. We check the fixing points during the visit.", "Horizontal cables are an option if you want a different look."],
        "near": "Sahakar Nagar, RT Nagar, Kempapura, Nagawara, Thanisandra, Kodigehalli",
        "links": ["Yelahanka", "Mathikere"],
        "faq": ("Can invisible grills be fitted on a glass-railing balcony in Hebbal?", "Usually yes. The cables are fixed to the ceiling and floor or side walls, not the glass. We check the fixing points during the free site visit."),
    },
    "Yelahanka": {
        "meta": "Invisible grills in Yelahanka for independent houses, villas and apartments near Yelahanka New Town and Jakkur. Free site visit.",
        "intro": "Yelahanka, in North Bangalore near the Air Force Station and on the way to the airport, has a large share of independent houses and villas in Yelahanka New Town, along with new apartment projects around Jakkur and Kogilu.",
        "homes": "Independent houses and villas here have open terraces, balconies and big windows. Invisible grills secure them for children and pets while keeping the open, airy feel that North Bangalore homes are known for.",
        "tips": ["Terraces with low walls are a common risk for children. Horizontal or vertical cables make them safe.", "For villas, we can cover all balconies and windows in one visit and one quote.", "Stainless steel cables handle sun and rain without rusting."],
        "near": "Yelahanka New Town, Yelahanka Old Town, Jakkur, Kogilu, Attur, Puttenahalli",
        "links": ["Hebbal", "Mathikere"],
        "faq": ("Can you make the terrace of my Yelahanka house safe with invisible grills?", "Yes. Terraces with low parapet walls can be made safe with horizontal or vertical cables. We measure the terrace during the free site visit and suggest the best option."),
    },
    "Mathikere": {
        "meta": "Invisible grills in Mathikere for houses and apartments near IISc, Yeshwanthpur and BEL Road. Windows, balconies. Free site visit.",
        "intro": "Mathikere is an established residential area close to IISc, Yeshwanthpur and BEL Road, with many independent houses and small apartment buildings, and plenty of families and students.",
        "homes": "Older homes in Mathikere often have narrow balconies and windows with heavy grills. Invisible grills give the same child and pet safety with a lighter look, more light and more air, which makes smaller rooms feel bigger.",
        "tips": ["Narrow balconies benefit most from the open look of invisible grills.", "Upper-floor windows in children's rooms are a good place to start.", "Rental and PG owners can use invisible grills to make balconies safe for tenants."],
        "near": "Yeshwanthpur, Malleshwaram, BEL Road, Sanjay Nagar, Gokula, New BEL Road",
        "links": ["Hebbal", "Yelahanka"],
        "faq": ("Are invisible grills suitable for small balconies in Mathikere?", "Yes. Small and narrow balconies benefit the most, because invisible grills do not take up space or block light the way regular grills do."),
    },
}
