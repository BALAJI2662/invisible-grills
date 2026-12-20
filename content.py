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
}
