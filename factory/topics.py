"""BlueShell Cruise topics (owner-approved 11 Dec 2026). Read BLUESHELL.md first.

Each topic runs as if it were its own account (own bank folder, stock, keywords, captions, DM flow).
"co" is kept as the id of the first topic (day cruise vs overnight, keyword BOAT) because the engine uses "co" as the default topic
and keeps its scripts in bank/ itself. Every other topic has bank/<id>/.
The worker (worker/src/index.js) must hold the same topics, keywords and REEL_SHARE (= SHARE here, sum 1.0).

Content is houseboat AWARENESS for people planning a trip to Alappuzha, not BlueShell-branded. Never prices, offers, "free",
promises, staff, or boat licence / registration checks. Things that vary (routes, AC hours, check-in / check-out, cruising hours,
menus) are never stated as fixed facts: teach what to ask.
"""

NEW7 = ["honey", "family", "group", "corp", "party", "season", "food", "route", "check", "shikara", "school", "shoot", "plan"]
DIRS = {"co": "bank", **{t: f"bank/{t}" for t in NEW7}}

# Daily share of reels per topic (= worker REEL_SHARE, sum 1.0). Biggest shares go to the most common booking questions.
SHARE = {"co": 0.10, "honey": 0.09, "family": 0.09, "group": 0.08, "corp": 0.06, "party": 0.07, "season": 0.08, "food": 0.08,
         "route": 0.06, "check": 0.09, "shikara": 0.05, "school": 0.04, "shoot": 0.04, "plan": 0.07}
assert abs(sum(SHARE.values()) - 1.0) < 1e-9

# Comment keywords per topic (first one is the topic keyword shown on end cards; each post also gets its own keyword).
BASES = {"co": ["BOAT", "OVERNIGHT"], "honey": ["HONEYMOON"], "family": ["FAMILY"], "group": ["GROUP"], "corp": ["CORPORATE"],
         "party": ["CELEBRATE"], "season": ["SEASON", "MONSOON"], "food": ["FOOD"], "route": ["ROUTE"], "check": ["CHECKLIST"],
         "shikara": ["SHIKARA"], "school": ["TRIP"], "shoot": ["SHOOT"], "plan": ["PLAN"]}
ALL_BASES = {k for v in BASES.values() for k in v}

# CTAs: (pill text, promise). The first word of the pill is the keyword. Promises are only checklists / guides, never offers.
def _cta(kw, promise): return (f"{kw} എന്ന് കമന്റ് ചെയ്യൂ", promise)
CTA_BOAT = _cta("BOAT", "ഏത് ട്രിപ്പ് വേണമെന്ന്\nതീരുമാനിക്കാനുള്ള ഗൈഡ് അയച്ചുതരാം")
CTA_OVERNIGHT = _cta("OVERNIGHT", "ഓവർനൈറ്റിന് മുമ്പ് ചോദിക്കേണ്ടവ\nഅയച്ചുതരാം")
CTA_HONEYMOON = _cta("HONEYMOON", "ഹണിമൂൺ ബോട്ട് ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം")
CTA_FAMILY = _cta("FAMILY", "കുട്ടികളും മുതിർന്നവരുമായുള്ള\nട്രിപ്പ് ചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_GROUP = _cta("GROUP", "ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാനർ\nഅയച്ചുതരാം")
CTA_CORPORATE = _cta("CORPORATE", "ടീം ഔട്ടിംഗ് പ്ലാനിംഗ് ലിസ്റ്റ്\nഅയച്ചുതരാം")
CTA_CELEBRATE = _cta("CELEBRATE", "ബോട്ടിലെ സെലിബ്രേഷൻ ഐഡിയകൾ\nഅയച്ചുതരാം")
CTA_SEASON = _cta("SEASON", "ഏത് മാസം പോകണമെന്ന\nഗൈഡ് അയച്ചുതരാം")
CTA_MONSOON = _cta("MONSOON", "മഴക്കാല ട്രിപ്പ് ടിപ്സ്\nഅയച്ചുതരാം")
CTA_FOOD = _cta("FOOD", "ഫുഡിനെ കുറിച്ച് ചോദിക്കേണ്ടവ\nഅയച്ചുതരാം")
CTA_ROUTE = _cta("ROUTE", "റൂട്ടിനെ കുറിച്ച് ചോദിക്കേണ്ടവ\nഅയച്ചുതരാം")
CTA_CHECKLIST = _cta("CHECKLIST", "ബുക്ക് ചെയ്യും മുമ്പുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_SHIKARA = _cta("SHIKARA", "ഷിക്കാര റൈഡ് ഗൈഡ്\nഅയച്ചുതരാം")
CTA_TRIP = _cta("TRIP", "സ്കൂൾ / കോളേജ് ട്രിപ്പ്\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_SHOOT = _cta("SHOOT", "ഷൂട്ട് പ്ലാനിംഗ് ടിപ്സ്\nഅയച്ചുതരാം")
CTA_PLAN = _cta("PLAN", "ആലപ്പുഴ ട്രിപ്പ് പ്ലാനർ\nഅയച്ചുതരാം")
CTAS = {"co": [CTA_BOAT, CTA_OVERNIGHT], "honey": [CTA_HONEYMOON], "family": [CTA_FAMILY], "group": [CTA_GROUP],
        "corp": [CTA_CORPORATE], "party": [CTA_CELEBRATE], "season": [CTA_SEASON, CTA_MONSOON], "food": [CTA_FOOD],
        "route": [CTA_ROUTE], "check": [CTA_CHECKLIST], "shikara": [CTA_SHIKARA], "school": [CTA_TRIP], "shoot": [CTA_SHOOT],
        "plan": [CTA_PLAN]}

# Audience segments per topic: every script names one.
SEGMENTS = {
    "co": ["first_timer", "short_visit", "weekend_couple", "family_first", "nri_visit"],
    "honey": ["newly_married", "surprise_planner", "budget_couple", "nri_couple", "anniversary_couple"],
    "family": ["kids_small", "elders_trip", "joint_family", "first_family_trip", "non_swimmers"],
    "group": ["college_friends", "bachelor_trip", "office_friends", "big_gang", "girls_trip"],
    "corp": ["hr_planner", "startup_team", "client_hosting", "offsite_day", "award_trip"],
    "party": ["birthday", "anniversary", "proposal", "baby_shower", "reunion"],
    "season": ["monsoon_lover", "winter_visitor", "festival_seeker", "summer_holiday", "long_weekend"],
    "food": ["veg_family", "seafood_lover", "kids_food", "special_diet", "first_kerala_meal"],
    "route": ["first_timer_route", "lake_vs_canal", "village_life", "photo_route", "short_time"],
    "check": ["online_booker", "first_booking", "burned_before", "big_group_booking", "far_away_booker", "avoid_surprises", "night_halt_first_timer"],
    "shikara": ["two_hours_only", "day_trip", "budget_visitor", "sunset_seeker", "elders_short"],
    "school": ["school_teacher", "college_rep", "pta_planner", "tuition_centre", "ncc_nss"],
    "shoot": ["prewedding", "content_creator", "family_photos", "brand_shoot", "save_the_date"],
    "plan": ["airport_arrival", "train_arrival", "nri_family", "out_of_state", "multi_day_kerala"],
}

# Facts the scripts may use. Nothing else. Each line names its official source and the date it was checked.
# Anything that varies by boat, operator or day is NOT a fact: scripts teach what to ask.
_VARIES = ("These vary by boat, operator, season and day, so never state them as fixed: route, cruising hours, AC hours, check-in "
           "and check-out times, menus, number of bedrooms, guest limits, extras. Teach people to ASK and get it in writing "
           "(WhatsApp is fine). Never a price, rate, package, discount, offer or 'free'.")
FACTS_CO = """Trip types people ask about: a day cruise (a few hours on the water, back the same day), an overnight stay (the boat
cruises in the day and then stops for the night; people sleep on board), and shorter shikara rides. Which one fits depends on time
available, who is travelling and what they want (views only, or staying on the boat). Alappuzha's houseboats usually board at
Finishing Point (owner's operating knowledge). """ + _VARIES
FACTS_HONEY = """Couples ask about privacy (a boat for just the two of them vs a shared boat), the bedroom, sunset time on the water,
special decoration or cake (only if the operator offers it: ask), and quiet stops. """ + _VARIES
FACTS_FAMILY = """Families should ask: life jackets for every person including children's sizes; children supervised near the edges
and on the upper deck at all times; how elders board (steps, the gap between jetty and boat, help on boarding); a non-swimmer
should always wear a life jacket on open decks; toilet and bedroom access for elders; mild food for kids. """ + _VARIES
FACTS_GROUP = """Groups should ask: how many people one boat can take (it differs by boat), whether two boats are needed, bedroom
count for overnight, music rules, what happens if the group size changes. """ + _VARIES
FACTS_CORP = """Team outings: decide day or overnight, headcount, food needs, any session or activity on board, who the single
contact is, invoice needs, the exact boarding point and a reporting time for everyone. """ + _VARIES
FACTS_PARTY = """Celebrations on a boat (birthday, anniversary, proposal): ask what the operator can arrange (decoration, cake, a
surprise timing) and what you must bring; keep it simple and safe on deck. """ + _VARIES
FACTS_SEASON = """Season (Kerala Tourism, checked 11 Dec 2026): the Nehru Trophy Boat Race is usually held on the second Saturday of
August on Punnamada Lake near Alappuzha (keralatourism.org); the date can change in some years (the 2025 race was held on 30 Aug),
so always check the announced date. Snake boats (chundan vallam) are over 100 feet long. Monsoon (southwest monsoon) months bring
rain; never promise weather or say any month will be dry: tell people to check the IMD forecast (mausam.imd.gov.in) before the trip.
Festival days (boat races, Onam, holidays, long weekends) are busy: book early and ask whether routes or timings change that day. """ + _VARIES
FACTS_FOOD = """Food: Kerala meals are commonly served on houseboats (for example rice, fish curry, vegetable dishes; karimeen,
pearl spot fish, is a local favourite), but menus vary by boat: ask which meals are included, veg / non-veg, kids' food, any
allergy or diet need, and whether you can request a dish. Never promise a dish. """ + _VARIES
FACTS_ROUTE = """Routes are NOT fixed: they depend on the boat, the trip length, water levels, the season and government rules on
the day. Ask: which areas will this trip cover, main lake (Vembanad) or narrow canals, where it stops for the night, and whether
the route changes in monsoon or on boat race days. Vembanad is the large lake at Alappuzha (Kerala Tourism). Never say "the boat
goes to X". """ + _VARIES
FACTS_CHECK = """Avoid-surprises series (owner request 14 Dec; from common visitor complaints in public reviews): many visitors are upset only because
nobody told them in advance. Explain what is commonly true and tell people to ASK their operator before booking:
- Overnight boats usually stop cruising in the late afternoon/evening and stay parked (anchored) till the next morning, because local
  fishermen cast nets on the water at night (government rule; reported in travel guides). So the "cruise" part is mostly the daytime hours.
  Ask: what time does cruising start and stop, and where will the boat park for the night?
- On many boats the bedroom AC runs only at night (for example from late evening to early morning) because it runs on a generator; the
  living area is open and can feel hot in the afternoon in summer. Ask the exact AC hours and get it in writing.
- After the boat parks there is usually little to do on board; plan the evening: ask what can be arranged (village walk, small-boat ride,
  music, games) and bring your own entertainment.
- Extras: ask in writing what is included and what costs extra (activities, extra items), so nothing comes as a surprise on board. Never
  mention any amount.
- Shared vs private boat: confirm in writing whether the whole boat is only for your group.
- Ask for a recent video of the exact boat, its cleanliness, and the bathroom.
Tone: helpful, never blame operators, never mention staff/crew behaviour, never name any company.
Before you pay, ask (owner-approved list, 11 Dec): 1) a recent video of the actual boat and its name, not just
photos; 2) what's included in writing on WhatsApp (meals, AC hours, cruising hours, check-in and check-out); 3) bedrooms, maximum
guests and the extra-person rule; 4) the advance amount, how and to whom to pay, and a receipt; 5) the cancellation and refund rule,
including weather; 6) the exact boarding point and a contact person on the day; 7) life jackets for everyone including kids' sizes.
NEVER tell people to check licences, registration, surveys, insurance or classifications. Never name, blame or warn about any
operator. """ + _VARIES
FACTS_SHIKARA = """Shikara rides are short rides on smaller boats, good when time is short or for canals. NEVER mention food or meals
in shikara content. Ask: ride duration options, which areas, best time of day (morning or sunset), life jackets, boarding point.
""" + _VARIES
FACTS_SCHOOL = """School and college trips: one teacher or organiser as the single contact, a head count with ages, life jackets for
every student, students supervised on deck at all times, the boarding point and timing, food needs, and permission letters as the
institution requires. """ + _VARIES
FACTS_SHOOT = """Shoots (pre-wedding, creators, family photos): golden hour light is early morning and before sunset; ask the operator
about shooting on board, drone rules (drones need permissions under India's drone rules: tell people to check before flying, never
say it is allowed), outfit changes on board, and keeping the deck safe. """ + _VARIES
FACTS_PLAN = """Getting to Alappuzha: Alappuzha has a railway station; the nearest international airport is Cochin International
Airport (about 85 km from the Nehru Trophy venue per Kerala Tourism's festival sheet). Plan arrival time before boarding, luggage,
and whether to add a night in a stay before or after the boat. Never state travel times as fixed; traffic varies. """ + _VARIES
FACTS_HACKS = ""   # not used on this account

# 12 Dec (owner): build every reel around ONE real question people search or worry about (from the Dec 2026 research:
# Google searches say "boat house" + rate/package/type; reviews fear AC hours, hidden extras, boat not like photos, short cruise;
# first-timers are confused about night, private vs sharing, day vs overnight, Alleppey vs Kumarakom, kids' safety).
# Rules still apply: no prices/offers/free (answer WHAT DECIDES the cost and what's included), no licence talk, no staff,
# nothing stated as fixed for every boat (say "usually" / "ask").
QUESTIONS = {
    "co": ["Day cruise aano overnight aano better?", "Raathri houseboat odumo? (no: boats stop cruising in the evening and stay still for the night)",
           "Houseboat-il 12 mani muthal pittennu raavile vare engane pokum? (timeline)", "Boat house rate enthokke anusarichaanu maarunnathu? (rooms, AC type, day/overnight, season: no numbers)",
           "Private boat aano sharing boat aano?", "Alleppey aano Kumarakom aano?", "First time houseboat edukkunnavar cheyyunna 3 thettukal", "Houseboat myths: ellaa boatum onnu thanne aano?"],
    "honey": ["Honeymoon-nu sharing boat venda: enthukondu?", "Kumarakom vs Alleppey: honeymoon-nu eathu?", "Sunset samayathu boat evide aayirikkum?",
              "Honeymoon boat-il decoration/cake kittumo? (ask what they arrange)", "Bedroom photo pole thanne aano? (ask a recent video)"],
    "family": ["Kuttikalumayi houseboat safe aano?", "Ammachi/appachan-u boarding easy aano?", "Kuttikalkku spicy food aano? (ask mild food)",
               "Gulf-il ninnu leave-nu varumbol family-ye kondupokaan best day", "Family-ku day cruise aano overnight aano?"],
    "group": ["Friends gang-inu (bachelor group) houseboat kittumo? (ask the boat's rules first)", "Group-il ethra per oru boat-il?", "Music vekkaamo? Raathri rules undo?",
              "Group size maariyaal enthu cheyyum?"],
    "corp": ["Team outing-nu day cruise aano better?", "Office trip-nu invoice venam: munpe parayanam"],
    "party": ["Birthday/anniversary boat-il celebrate cheyyaamo?", "Surprise sunset-il plan cheyyunnathu engane?"],
    "season": ["Mazhakkalathu houseboat venda ennu aaru paranju? (monsoon reality)", "Christmas-New Year-nu ippozhe plan cheythillenkil Alleppey full aakum",
               "Onam samayathu houseboat: ariyendathu", "Nehru Trophy kaanaan pokumbol (usually 2nd Saturday of August; check the date)",
               "Gulf school holidays-il naattil varumbol", "October-March vs April-May vs June-September: eathu samayam?"],
    "food": ["Houseboat-il enthokke food kittum? (ask which meals are included)", "Karimeen kittumo? (ask)", "Veg maathram ulla family-ku?", "Kuttikalkkum ammachikkum mild food"],
    "route": ["5 manikkoor-il sherikkum enthokke kaanum?", "Vembanad lake vs village canals", "Kuttanad: kadalinekkaal thaazhe ulla paadangal", "Raathri boat evide nirthum? (ask)"],
    "check": ["AC raathri maathram aano? Booking-nu munpu chodikkuka", "Boat photo pole thanne aano? Recent video chodikkuka", "What's included: meals, AC hours, cruise hours, check-in/out (ask in writing)",
              "Cruise samayam kuranjaal? Munpe timings WhatsApp-il vaangi vekkuka", "Advance koduthaal receipt venam", "Mazha vannaal cancellation rule enthaanu?"],
    "shikara": ["Shikara enthinu? Valiya boat-inu pokaan pattaatha cheriya canals", "Raavile shikara + overnight boat combo"],
    "school": ["School trip-nu life jacket ellaarkkum venam", "Students-ne deck-il engane nokkanam?"],
    "shoot": ["Pre-wedding shoot-nu best light eppol?", "Drone parattaamo? (check India's drone rules first)"],
    "plan": ["Kochi airport-il ninnu Alleppey engane pokaam?", "Oru divasam maathram undenkil Alleppey plan", "Boat-inu munpe enthokke pack cheyyanam? (ID, repellent, sunscreen)",
             "Tamil Nadu / Karnataka-il ninnu varunnavar ariyendathu"],
}
HOOK_RULES = ("HOOK (most important, decides reach): the reel opens with ONE real question from REAL QUESTIONS, said as the very first line "
              "(no greeting, no 'hi', no name first) and the same words are the on-screen title. 6-9 words, names a specific person, fear or decision, "
              "and has a number or a contrast where natural (e.g. 'Booking-nu munpu ee 3 karyam chodikkanam', 'Raathri houseboat odumo? Illa: ithaanu sathyam', "
              "'Day cruise aano overnight aano? 15 second-il theerumanikkaam'). Then 2-3 fast, useful answers, then a punchline worth sending to a travel partner. "
              "Use the words people search: 'boat house' / 'houseboat', 'Alleppey', 'day cruise', 'package' in the caption's first line (never a price).")

# 15 Dec (owner): every BlueShell reel must say it is about a houseboat / Alleppey backwaters, so a new viewer gets the context.
CONTEXT_RE = r"ഹൗസ്ബോട്ട്|ഹൗസ്‌ബോട്ട്|ബോട്ട്|ഷിക്കാര|ആലപ്പുഴ|കായൽ|ക്രൂയിസ്"
CONTEXT_TAG = "ആലപ്പുഴ ഹൗസ്ബോട്ട്"

