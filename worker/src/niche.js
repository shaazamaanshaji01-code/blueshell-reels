// BlueShell Cruise niche data (owner-approved 11 Dec 2026). Everything account-specific lives here; index.js is the engine.
// Rules (BLUESHELL.md): houseboat awareness for people planning an Alappuzha trip. Never prices, rates, packages, offers,
// discounts or "free" anything (the guides are free information, never a free trip); never promises; never staff; never ask
// people to check a boat's licence, registration, survey, insurance or classification; routes, AC hours, check-in / check-out,
// cruising hours and menus vary, so we teach what to ask.

export const BRAND = "blueshell_cruise";
export const BRAND_NAME = "BlueShell Cruise";
export const OWN_USERNAME = "blueshell_cruise";
export const SHORT_ABOUT = "a houseboat team in Alappuzha (Alleppey), Kerala that helps people plan houseboat and shikara trips on the backwaters";

const ASK_END = ["Could you share a phone number so we can call you and suggest the right boat for your dates?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 We'll call you shortly."];
export const Q_END = ASK_END;
const Q_TRIP = ["Which dates are you planning, and how flexible are they?", "How many people: adults, kids and elders?",
  "Day cruise or overnight stay (or not sure yet)?", "Any occasion, or anything special you want on the trip?"];
const VARIES = "Routes, cruising hours, AC hours, check-in and check-out times, menus, bedrooms and guest limits vary by boat, operator, season and day: never state them as fixed, tell people to ask and get it in writing on WhatsApp. Never a price, rate, package, discount, offer or 'free'. Never tell people to check licences, registration, surveys, insurance or classifications, and never name, blame or warn about any boat or operator.";
const g = (opener, guide) => [opener, guide];

// "co" is the first topic (day cruise vs overnight). The engine uses "co" as its default topic.
export const CO = { label: "DAY OR OVERNIGHT", noun: "your houseboat trip", shift: 0,
  about: "helps people choose between a day cruise, an overnight stay and a short shikara ride on the Alappuzha backwaters",
  facts: "A day cruise is a few hours on the water and back the same day; an overnight stay cruises in the day and then stops for the night, with people sleeping on board; a shikara is a short ride on a smaller boat. Alappuzha houseboats usually board at Finishing Point. " + VARIES,
  qs: Q_TRIP, next: ["Help me plan", "Day or overnight?", "What to ask?"],
  kws: { BOAT: g("Want our quick guide to pick between a day cruise, an overnight stay and a shikara ride?", "Here you go! Which trip suits you:\n\n🌤 Day cruise: a few hours on the water, back the same day. Good when time is short.\n🌙 Overnight: cruise in the day, the boat stops for the night and you sleep on board. Good for a calm stay and the morning backwaters.\n🛶 Shikara: a short ride on a smaller boat, good for canals or a quick visit.\n\nTimings and routes differ by boat, so ask before you book. When are you planning to come, and how many of you?"),
    OVERNIGHT: g("Want the list of things to ask before you book an overnight houseboat?", "Here you go! Before you book an overnight stay, ask:\n\n🕑 Check-in and check-out times\n❄️ AC hours (often not all day: ask)\n🛏 Number of bedrooms and the guest limit\n🍽 Which meals are included\n🗺 Which areas the trip covers and where the boat stops for the night\n📲 Get it all in writing on WhatsApp\n\nWhen are you planning, and how many of you?") } };

export const NEWT = {
  honey: { label: "HONEYMOON", noun: "your honeymoon houseboat", shift: 6,
    about: "helps couples plan a honeymoon or couple trip on a houseboat in Alappuzha",
    facts: "Couples usually ask about a private boat for just the two of them, the bedroom, quiet stops and sunset on the water; decoration or a cake only if the operator offers it, so ask. " + VARIES,
    qs: ["Which dates are you planning?", "Is it just the two of you, and day or overnight?", "Anything special you want: a surprise, decoration, a cake, quiet time?", "Is this a honeymoon or an anniversary?"],
    next: ["Help me plan", "Private boat?", "Surprise ideas"],
    kws: { HONEYMOON: g("Want our honeymoon houseboat checklist?", "Here you go! Honeymoon houseboat checklist:\n\n💑 Ask for a boat just for the two of you (not shared)\n🛏 Ask to see a recent video of the bedroom\n🌅 Ask what time you'll be on the water at sunset\n🎂 Want decoration or a cake? Ask what they can arrange and what you should bring\n❄️ Ask the AC hours\n📲 Get it all in writing on WhatsApp\n\nWhich dates are you planning?") } },
  family: { label: "FAMILY TRIP", noun: "your family houseboat trip", shift: 12,
    about: "helps families with kids and elders plan a safe, comfortable houseboat trip in Alappuzha",
    facts: "Families should ask for life jackets for every person including children's sizes, keep children supervised near the edges and on the upper deck at all times, ask how elders board (steps, the gap between jetty and boat, help on boarding), have non-swimmers wear a life jacket on open decks, check toilet and bedroom access for elders, and ask for mild food for kids. " + VARIES,
    qs: ["Which dates are you planning?", "How many adults, kids (with ages) and elders?", "Day cruise or overnight?", "Anyone who needs extra help boarding or a special diet?"],
    next: ["Help me plan", "Safe with kids?", "Elders boarding?"],
    kws: { FAMILY: g("Want our checklist for a houseboat trip with kids and elders?", "Here you go! Family houseboat checklist:\n\n🦺 Life jackets for everyone, including kids' sizes\n👀 Kids supervised near the edges and on the upper deck at all times\n👵 Ask how elders board: steps, gap from the jetty, someone to help\n🚻 Toilet and bedroom easy to reach for elders\n🍚 Ask for mild food for kids\n📲 Get the details in writing on WhatsApp\n\nHow many adults, kids and elders are coming?") } },
  group: { label: "GROUP TRIP", noun: "your group trip", shift: 18,
    about: "helps groups of friends plan a houseboat trip in Alappuzha",
    facts: "Groups should ask how many people one boat can take (it differs by boat), whether two boats are needed, the bedroom count for overnight, music rules, and what happens if the group size changes. " + VARIES,
    qs: ["Which dates are you planning?", "How many people in the group?", "Day cruise or overnight?", "Any plans on board: music, games, a celebration?"],
    next: ["Help me plan", "One boat or two?", "Group checklist"],
    kws: { GROUP: g("Want our group trip planner for a houseboat?", "Here you go! Group trip planner:\n\n👥 Ask how many people one boat takes (it differs by boat)\n🛥 Bigger gang? Ask if two boats are better\n🛏 Overnight: bedrooms and who sleeps where\n🎶 Ask the music rules on board\n🔁 Ask what happens if the group size changes\n📲 Get it in writing on WhatsApp\n\nHow many of you, and which dates?") } },
  corp: { label: "TEAM OUTING", noun: "your team outing", shift: 24,
    about: "helps companies plan team outings and offsites on houseboats in Alappuzha",
    facts: "For a team outing decide day or overnight, headcount, food needs, any session or activity on board, one single contact person, invoice needs, the exact boarding point and a reporting time for everyone. " + VARIES,
    qs: ["Which dates are you planning?", "How many people from the team?", "Day outing or overnight?", "Anything you need on board: a session, activities, an invoice for the company?"],
    next: ["Help me plan", "Day or overnight?", "Team checklist"],
    kws: { CORPORATE: g("Want our team outing planning list for a houseboat day?", "Here you go! Team outing planning list:\n\n📅 Day outing or overnight\n👥 Final headcount and food needs (veg / non-veg / special)\n🎤 Any session, games or activity on board\n🧾 Invoice details needed by the company\n📍 Exact boarding point and one reporting time for everyone\n☎️ One contact person on each side\n\nHow many people, and which dates?") } },
  party: { label: "CELEBRATION", noun: "your celebration on a boat", shift: 30,
    about: "helps people plan a birthday, anniversary, proposal or other celebration on a houseboat in Alappuzha",
    facts: "For a celebration on a boat ask what the operator can arrange (decoration, cake, a surprise timing) and what you must bring yourself; keep it simple and safe on deck. " + VARIES,
    qs: ["What's the occasion?", "Which date, and how many people?", "Day cruise or overnight?", "Is it a surprise for someone?"],
    next: ["Help me plan", "Surprise ideas", "What to bring?"],
    kws: { CELEBRATE: g("Want our ideas for celebrating on a houseboat?", "Here you go! Celebrating on a boat:\n\n🎂 Ask what they can arrange (decoration, cake) and what you should bring\n🌅 Time the surprise for sunset on the water\n📸 Plan who takes the photos\n🕯 Keep it safe on deck: no open flames near fabric, kids watched\n📲 Get the plan in writing on WhatsApp\n\nWhat's the occasion, and which date?") } },
  season: { label: "WHEN TO GO", noun: "the best time for your trip", shift: 36,
    about: "helps people pick the right month and day for a houseboat trip in Alappuzha, including monsoon and boat race days",
    facts: "The Nehru Trophy Boat Race is usually held on the second Saturday of August on Punnamada Lake near Alappuzha (Kerala Tourism); the date can change in some years (2025: 30 August), so check the announced date. Monsoon months bring rain: never promise weather; tell people to check the IMD forecast (mausam.imd.gov.in) before the trip. Festival days, holidays and long weekends are busy: book early and ask whether timings or routes change that day. " + VARIES,
    qs: ["Which month or dates are you thinking of?", "How many people?", "Day cruise or overnight?", "Do you want to see a boat race or festival, or a quiet trip?"],
    next: ["Help me plan", "Monsoon trip?", "Boat race days"],
    kws: { SEASON: g("Want our guide to choosing the month for your houseboat trip?", "Here you go! Choosing when to go:\n\n🌧 Monsoon: green and dramatic, with rain. Check the IMD forecast (mausam.imd.gov.in) before you travel\n🚣 Boat race: the Nehru Trophy is usually the second Saturday of August (check the announced date each year)\n📅 Holidays and long weekends are busy: book early\n🗺 Ask if timings or routes change on festival days\n\nWhich month are you thinking of?"),
      MONSOON: g("Want our tips for a houseboat trip in the monsoon?", "Here you go! Monsoon trip tips:\n\n🌧 Check the IMD forecast (mausam.imd.gov.in) a day or two before\n☂️ Carry light rain gear and dry bags for phones\n🦺 Life jackets for everyone; extra care on wet decks\n🗺 Ask if the route or timing changes in heavy rain\n📲 Ask the cancellation rule for weather, in writing\n\nWhich dates are you planning?") } },
  food: { label: "FOOD ON BOARD", noun: "food on your houseboat", shift: 42,
    about: "helps people understand and ask about food on Alappuzha houseboats",
    facts: "Kerala meals are commonly served on houseboats (rice, fish curry, vegetable dishes; karimeen, pearl spot fish, is a local favourite), but menus vary by boat: ask which meals are included, veg or non-veg, kids' food, any allergy or diet need, and whether a dish can be requested. Never promise a dish. " + VARIES,
    qs: ["Which dates are you planning?", "How many people, and veg or non-veg?", "Day cruise or overnight?", "Any allergy, diet need or dish you'd love to try?"],
    next: ["Help me plan", "Veg options?", "Kids' food"],
    kws: { FOOD: g("Want the list of questions to ask about food on a houseboat?", "Here you go! Ask about food before you book:\n\n🍽 Which meals are included (breakfast, lunch, snacks, dinner)\n🥗 Veg, non-veg or both\n🐟 Can you request a local dish like karimeen (pearl spot)?\n👶 Mild food for kids\n⚠️ Any allergy or special diet\n📲 Get the menu in writing on WhatsApp (menus differ by boat)\n\nVeg or non-veg, and how many of you?") } },
  route: { label: "ROUTES", noun: "your route", shift: 48,
    about: "helps people know what to ask about the route before booking a houseboat in Alappuzha (routes are not fixed)",
    facts: "Routes are not fixed: they depend on the boat, the trip length, water levels, the season and government rules on the day. Ask which areas the trip covers, the main lake (Vembanad) or narrow canals, where it stops for the night, and whether the route changes in monsoon or on boat race days. Never say the boat goes to a particular place. " + VARIES,
    qs: ["Which dates are you planning?", "How many people?", "Day cruise or overnight?", "What do you want to see most: the big lake, village canals, sunset?"],
    next: ["Help me plan", "Lake or canals?", "What to ask?"],
    kws: { ROUTE: g("Want the questions to ask about the route before you book?", "Here you go! Ask about the route:\n\n🗺 Which areas will this trip cover?\n🌊 Main lake (Vembanad) or narrow village canals, or both?\n🌙 Overnight: where does the boat stop for the night?\n🌧 Does the route change in monsoon or on boat race days?\n📲 Get it in writing on WhatsApp\n\nRoutes differ by boat and day. What would you love to see most?") } },
  check: { label: "BOOKING CHECKLIST", noun: "your booking", shift: 54,
    about: "helps people book a houseboat with confidence by knowing what to ask before paying",
    facts: "Before paying, ask: a recent video of the actual boat and its name (not just photos); what's included in writing on WhatsApp (meals, AC hours, cruising hours, check-in and check-out); bedrooms, maximum guests and the extra-person rule; the advance amount, how and to whom to pay, and a receipt; the cancellation and refund rule including weather; the exact boarding point and a contact person on the day; life jackets for everyone including kids' sizes. " + VARIES,
    qs: ["Which dates are you planning?", "How many people?", "Day cruise or overnight?", "Have you booked a houseboat before?"],
    next: ["Help me plan", "Full checklist", "Day or overnight?"],
    kws: { CHECKLIST: g("Want our checklist of what to ask before you pay for a houseboat?", "Here you go! Before you pay, ask:\n\n🎥 A recent video of the actual boat and its name (not just photos)\n📝 What's included, in writing on WhatsApp: meals, AC hours, cruising hours, check-in and check-out\n🛏 Bedrooms, maximum guests, the extra-person rule\n💳 Advance amount, how and to whom you pay, and a receipt\n↩️ Cancellation and refund rule, including weather\n📍 Exact boarding point and a contact person on the day\n🦺 Life jackets for everyone, including kids' sizes\n\nWhen are you planning to come?") } },
  shikara: { label: "SHIKARA RIDE", noun: "your shikara ride", shift: 60,
    about: "helps people plan a short shikara ride on the Alappuzha backwaters",
    facts: "Shikara rides are short rides on smaller boats, good when time is short or for canals. NEVER mention food or meals for shikara rides. Ask the ride duration options, which areas, the best time of day (morning or sunset), life jackets, and the boarding point. " + VARIES,
    qs: ["Which date are you planning?", "How many people?", "How much time do you have for the ride?", "Morning or sunset?"],
    next: ["Help me plan", "How long?", "Best time?"],
    kws: { SHIKARA: g("Want our quick guide to a shikara ride?", "Here you go! Shikara ride guide:\n\n⏱ Ask the duration options and pick what fits your day\n🌅 Morning or sunset rides are the most popular\n🌿 Ask which canals or areas the ride covers\n🦺 Life jackets for everyone\n📍 Ask the exact boarding point\n\nHow much time do you have, and how many of you?") } },
  school: { label: "SCHOOL / COLLEGE TRIP", noun: "your school or college trip", shift: 66,
    about: "helps teachers and organisers plan safe school and college trips on the Alappuzha backwaters",
    facts: "For a school or college trip: one teacher or organiser as the single contact, a headcount with ages, life jackets for every student, students supervised on deck at all times, the boarding point and timing, food needs, and permission letters as the institution requires. " + VARIES,
    qs: ["Which date are you planning?", "How many students and staff, and what ages?", "Day trip, or a short ride?", "Any food needs or timings you must keep?"],
    next: ["Help me plan", "Safety checklist", "Big groups?"],
    kws: { TRIP: g("Want our checklist for a school or college boat trip?", "Here you go! School / college trip checklist:\n\n☎️ One organiser as the single contact\n🧾 Headcount with ages\n🦺 Life jackets for every student\n👀 Students supervised on deck at all times\n📍 Boarding point and a fixed reporting time\n🍱 Food needs\n📄 Permission letters as your institution requires\n\nHow many students, and which date?") } },
  shoot: { label: "PHOTO / VIDEO SHOOT", noun: "your shoot", shift: 72,
    about: "helps couples, creators and families plan photo and video shoots on the Alappuzha backwaters",
    facts: "Golden hour light is early morning and before sunset. Ask the operator about shooting on board, outfit changes, and keeping the deck safe. Drones need permissions under India's drone rules: tell people to check before flying, never say it is allowed. " + VARIES,
    qs: ["What kind of shoot: pre-wedding, content, family photos, brand?", "Which date, and how many people including the crew?", "Morning or sunset light?", "Do you plan to use a drone?"],
    next: ["Help me plan", "Best light?", "Drone rules?"],
    kws: { SHOOT: g("Want our planning tips for a shoot on the backwaters?", "Here you go! Shoot planning tips:\n\n🌅 Best light: early morning or before sunset\n👗 Ask where you can change outfits on board\n📸 Ask what's allowed for shooting on the boat\n🚁 Drone? Check India's drone permission rules before you fly\n🦺 Keep the deck safe: watch your step with gear\n📲 Get the plan in writing on WhatsApp\n\nWhat kind of shoot, and which date?") } },
  plan: { label: "TRIP PLANNING", noun: "your Alappuzha trip", shift: 78,
    about: "helps people plan their whole Alappuzha trip around a houseboat: getting there, timing and stays",
    facts: "Alappuzha has a railway station; the nearest international airport is Cochin International Airport. Plan the arrival time before boarding, luggage, and whether to add a night in a stay before or after the boat. Never state travel times as fixed; traffic varies. " + VARIES,
    qs: ["Which dates are you planning?", "Where are you coming from: airport, train, or driving?", "How many people?", "Day cruise or overnight, and any other places on your trip?"],
    next: ["Help me plan", "Getting there", "Day or overnight?"],
    kws: { PLAN: g("Want our trip planner for an Alappuzha houseboat trip?", "Here you go! Alappuzha trip planner:\n\n✈️ Flying in? Cochin International Airport is the nearest international airport\n🚆 By train: Alappuzha has a railway station\n🕑 Plan to arrive well before boarding time (ask the operator)\n🧳 Pack light: rooms on boats are compact\n🏨 Long trip? Think about a night in a stay before or after the boat\n\nWhere are you coming from, and which dates?") } },
};

export const REEL_SHARE = { co: 0.10, honey: 0.09, family: 0.09, group: 0.08, corp: 0.06, party: 0.07, season: 0.08, food: 0.08,
  route: 0.06, check: 0.09, shikara: 0.05, school: 0.04, shoot: 0.04, plan: 0.07 };   // = factory/topics.py SHARE, sum 1.0

export const SOURCES = { season: "https://www.keralatourism.org", plan: "https://www.keralatourism.org" };

export const TOPIC_WORDS = [
  ["shikara", /shikk?ara|ഷിക്കാര|small\s*boat|canoe/i],
  ["honey", /honey\s*moon|newly\s*married|couple|ഹണിമൂൺ/i],
  ["party", /birthday|anniversary|propos|surprise|celebrat|baby\s*shower|reunion|ബർത്ത്ഡേ/i],
  ["corp", /corporate|company\s*(trip|outing)|team\s*(outing|trip)|offsite|office\s*(trip|outing|staff)|employees/i],
  ["school", /school|college|students?|teachers?|excursion|tour\s*group|സ്കൂൾ|കോളേജ്/i],
  ["shoot", /shoot|photo\s*graph|pre-?\s*wedding|save\s*the\s*date|drone|reel\s*shoot|videograph/i],
  ["season", /when\s*to\s*go|monsoon|rain|season|which\s*month|boat\s*race|nehru\s*trophy|onam|december|christmas|new\s*year|മഴ|വള്ളംകളി/i],
  ["food", /food|meal|lunch|dinner|breakfast|karimeen|fish|veg|non-?\s*veg|menu|ഫുഡ്|ഭക്ഷണം/i],
  ["route", /route|where\s*does\s*(it|the\s*boat)\s*go|vembanad|kuttanad|canal|lake|റൂട്ട്/i],
  ["check", /checklist|cheat|scam|fake|booking\s*(tips|safe)|advance|refund|cancel/i],
  ["plan", /trip\s*planning|airport|railway|train|station|how\s*to\s*reach|stay|hotel|resort|itinerary|kochi|cochin/i],
  ["family", /family|kids|children|child|elders?|parents|grand\s*(ma|pa|mother|father)|ammoom|അമ്മൂമ്മ|കുട്ടി/i],
  ["group", /friends|group|gang|bachelor|batch/i],
  ["co", /house\s*boat|overnight|day\s*cruise|night\s*stay|cruise|boat|ഹൗസ്\s*ബോട്ട്|ബോട്ട്/i],
];
export const TOPIC_MENU = ["Day or overnight", "Honeymoon", "Family trip", "Friends / group", "Team outing", "Celebration", "When to go", "Food on board", "Routes", "Booking checklist", "Shikara ride", "School / college", "Photo shoot"];   // Instagram allows max 13 quick replies; "plan" still reached by typing
export const TOPIC_MENU_MAP = { "day or overnight": "co", honeymoon: "honey", "family trip": "family", "friends / group": "group", "team outing": "corp", celebration: "party", "when to go": "season", "food on board": "food", routes: "route", "booking checklist": "check", "shikara ride": "shikara", "school / college": "school", "photo shoot": "shoot", "trip planning": "plan" };
export const TOPIC_LIST = "choosing a day cruise or overnight stay, honeymoon trips, family trips with kids and elders, friends and group trips, team outings, celebrations on a boat, when to go (monsoon, boat races, holidays), food on board, routes, what to ask before booking, shikara rides, school and college trips, photo and video shoots, and planning the whole Alappuzha trip";

export const KW_ML = [[/ഹൗസ്\s*ബോട്ട്|ബോട്ട്/, "BOAT"], [/ഹണി\s*മൂൺ/, "HONEYMOON"], [/ഫാമിലി/, "FAMILY"], [/ഗ്രൂപ്പ്/, "GROUP"],
  [/കോർപ്പറേറ്റ്/, "CORPORATE"], [/സീസൺ/, "SEASON"], [/മൺസൂൺ|മഴക്കാല/, "MONSOON"], [/ഫുഡ്/, "FOOD"], [/റൂട്ട്/, "ROUTE"],
  [/ചെക്ക്\s*ലിസ്റ്റ്/, "CHECKLIST"], [/ഷിക്കാര/, "SHIKARA"], [/ട്രിപ്പ്/, "TRIP"], [/ഷൂട്ട്/, "SHOOT"], [/പ്ലാൻ/, "PLAN"],
  [/over\s*-?\s*night/i, "OVERNIGHT"], [/check\s*-?\s*list/i, "CHECKLIST"], [/honey\s*-?\s*moon/i, "HONEYMOON"]];
export const KW_NOFUZZ = new Set(["BOAT", "FOOD", "TRIP", "PLAN", "ROUTE", "GROUP", "SHOOT"]);
export const KW_UPPER_IN_LONG = new Set(["BOAT", "OVERNIGHT", "HONEYMOON", "FAMILY", "GROUP", "CORPORATE", "CELEBRATE", "SEASON", "MONSOON", "FOOD", "ROUTE", "CHECKLIST", "SHIKARA", "TRIP", "SHOOT", "PLAN"]);

// 11 Dec (owner): every guide must be genuinely valuable — richer, practical versions (rules kept: no prices/offers/free,
// nothing stated as fixed for every boat, no licence talk, no staff). Each stays under ~950 characters for one DM.
export const GUIDE_OVERRIDE = {
BOAT: `Here you go! Day cruise, overnight or shikara?

🌤 Day cruise: a few hours on the water, back the same day. Best when you have one day.
🌙 Overnight: you cruise in the day, the boat stops for the night by the water, you sleep on board and wake up to the backwaters. The calmest way to see it.
🛶 Shikara: a short ride on a small boat. It can enter narrow village canals where big boats can't go.

💡 Simple rule: half a day free → day cruise or shikara. A full day + night → overnight. Many people do an overnight + a morning shikara.
📲 Timings and routes differ by boat, so ask and get it on WhatsApp before you pay.

When are you planning to come, and how many of you?`,
OVERNIGHT: `Here you go! Overnight stay: what to know and ask

⏰ Check-in and check-out times (ask; they differ)
🌇 Boats usually stop cruising in the evening and stay still for the night, so the best views are in the daytime: board on time
❄️ AC hours: often only at night, not all day. Ask
🛏 Bedrooms, the guest limit and the extra-person rule
🍽 Which meals are included
🗺 Which areas you will see and where the boat stops for the night

🎒 Pack: ID proof for every adult, mosquito repellent, sunscreen, a light jacket for the AC, phone charger
📲 Get it all in writing on WhatsApp

When are you planning, and how many of you?`,
HONEYMOON: `Here you go! Honeymoon houseboat guide

💑 Ask for a private boat just for you two (not shared with others)
🛏 Ask for a recent video of the bedroom and bathroom
🌅 Sunset on the water is the best moment: ask when you will be cruising at sunset
🌙 Overnight gives you the quiet evening and the misty morning; a day cruise misses both
🎂 Want decoration, a cake or flowers? Ask what they can arrange and what you should bring
❄️ Ask the AC hours
📸 Bring a small tripod for couple photos on the deck

📲 Get everything in writing on WhatsApp

Which dates are you planning?`,
FAMILY: `Here you go! Family houseboat guide

🦺 Life jackets for everyone, including kids' sizes. Ask before you book
👀 Kids always with an adult near the edges and on the upper deck
👵 Elders: ask how boarding works (steps, the gap from the jetty) and ask for help
🚻 A bedroom with an attached toilet is easier for elders at night
🍚 Ask for mild, less spicy food for kids
💊 Carry regular medicines, mosquito repellent and snacks for kids
🌙 Overnight is restful for families: no driving, everyone together

📲 Get the details in writing on WhatsApp

How many adults, kids and elders are coming?`,
GROUP: `Here you go! Friends / group trip guide

👥 Ask how many people one boat takes. It differs by boat
🛥 Big group? Ask if one big boat or two boats side by side is better
🛏 Overnight: count bedrooms and decide who sleeps where before you go
🎶 Ask the rules for music and noise on board (night rules exist near villages)
🍗 Agree the food: veg / non-veg count
🔁 Ask what happens if the group size changes after booking
👤 Choose one person to deal with the boat team

📲 Get it in writing on WhatsApp

How many of you, and which dates?`,
CORPORATE: `Here you go! Team outing guide

📅 Day outing (easier) or overnight (for bonding)
👥 Final headcount + food needs: veg, non-veg, allergies
🎤 Any talk, games or activity on board? Ask about space and a sound setup
🧾 Tell them the invoice details your company needs, early
📍 One boarding point and one reporting time for everyone
🚌 Plan transport so everyone reaches together; boats can't wait long
☎️ One contact person on each side
🦺 Life jackets for all

📲 Get the plan in writing on WhatsApp

How many people, and which dates?`,
CELEBRATE: `Here you go! Celebrating on a boat

🎂 Ask what they can arrange (decoration, cake, flowers) and what you should bring
🌅 Plan the surprise for sunset on the water: the best light for photos
📸 Decide who takes the photos and videos
🎈 Bring small decorations that won't fly away in the wind
🕯 Safety: no open flames near cloth or the roof; kids watched on deck
🍰 Keep the cake cool: ask if there is a fridge on board

📲 Get the plan in writing on WhatsApp

What's the occasion, and which date?`,
SEASON: `Here you go! Best time to go

❄️ October to March: pleasant weather, the most popular time. Book early, especially for Christmas, New Year and long weekends
☀️ April and May: hot in the afternoon, mornings and evenings are nicer
🌧 June to September (monsoon): very green, fewer crowds, rain on and off. Check the IMD forecast (mausam.imd.gov.in)
🚣 Nehru Trophy boat race: usually the second Saturday of August. Check the announced date; routes and timings can change that day

💡 Any season: early morning and sunset are the best hours on the water

Which month are you thinking of?`,
MONSOON: `Here you go! Monsoon trip guide

🌿 Why go: fields and coconut palms are at their greenest, fewer crowds, rain on the lake is beautiful
🌧 Check the IMD forecast (mausam.imd.gov.in) a day or two before
☂️ Carry an umbrella, light quick-dry clothes, slippers and dry bags for phones
🦺 Life jackets for everyone; decks get wet, walk slowly
🗺 Ask if the route or timing changes in heavy rain
↩️ Ask the cancellation rule for bad weather, in writing
🦟 Carry mosquito repellent

When are you planning to come?`,
FOOD: `Here you go! Food on a houseboat

🍽 Ask which meals are included: breakfast, lunch, snacks, dinner
🥗 Veg, non-veg or both: tell them the count
🐟 Try the local favourites: karimeen (pearl spot fish), Kerala fish curry, appam with stew, kappa (tapioca)
🦐 Prawns or crab? Ask if they can arrange it
👶 Ask for mild food for kids and elders
⚠️ Tell them any allergy or special diet early
💧 Ask about drinking water on board

📲 Get the menu in writing on WhatsApp (menus differ by boat)

Veg or non-veg, and how many of you?`,
ROUTE: `Here you go! What you can see on the backwaters

🌊 Vembanad lake: wide open water, big sky, great sunsets
🌾 Kuttanad: paddy fields that lie below sea level, farmed behind mud walls. Unique to Kerala
🏡 Village canals: houses, temples, churches and daily life right by the water
🐦 Birds: kingfishers, herons and egrets, best in the early morning

🗺 Ask which of these your trip covers and where an overnight boat stops for the night
🌧 Ask if the route changes in monsoon or on boat race days

Routes differ by boat and day. What would you love to see most?`,
CHECKLIST: `Here you go! Before you pay, ask:

🎥 A recent video of the actual boat and its name (not only photos)
📝 What's included, in writing on WhatsApp: meals, AC hours, cruising hours, check-in and check-out
🛏 Bedrooms, the guest limit and the extra-person rule
💳 Advance amount, how and to whom you pay, and a receipt
↩️ Cancellation and refund rule, including weather
📍 The exact boarding point (Google Maps pin) and a contact number for the day
🦺 Life jackets for everyone, including kids' sizes
🪪 Which ID proof to carry for check-in

When are you planning to come?`,
SHIKARA: `Here you go! Shikara ride guide

🛶 A shikara is a small, low boat: it goes into narrow canals that big houseboats can't enter
⏱ Ask the duration options and pick what fits your day
🌅 Early morning (birds, mist, calm water) or before sunset (golden light) are the best times
🌿 Ask which canals or areas the ride covers
📸 You sit close to the water: great for photos and videos
🦺 Life jackets for everyone; keep phones in a pouch
📍 Ask the exact boarding point

How much time do you have, and how many of you?`,
TRIP: `Here you go! School / college trip guide

☎️ One organiser as the single contact with the boat team
🧾 Headcount with ages, and the number of teachers
🦺 Life jackets for every student, worn on deck
👀 Students supervised on deck at all times; no one sits on the edge
📍 One boarding point and a fixed reporting time
🍱 Food: veg / non-veg count, allergies, drinking water
🚻 Plan toilet breaks for big groups
📄 Permission letters and ID as your institution requires
📚 Learning idea: Kuttanad's below-sea-level farming is a great topic

How many students, and which date?`,
SHOOT: `Here you go! Shoot planning guide

🌅 Best light: just after sunrise and the hour before sunset; midday light is harsh
🌫 Misty mornings look magical in winter months
👗 Ask where you can change outfits on board
📸 Ask what's allowed for shooting on the boat and on the deck
🚁 Drone? Check India's drone permission rules (Digital Sky) before you fly
🔋 Carry spare batteries and power banks
🦺 Watch your step with gear; keep cameras strapped
📲 Get the plan in writing on WhatsApp

What kind of shoot, and which date?`,
PLAN: `Here you go! Alappuzha trip planner

✈️ Flying in: Cochin International Airport is the nearest, about 2 hours by road
🚆 By train: Alappuzha has its own railway station, close to the boat area
📍 Most houseboats board around Finishing Point; ask for the exact Google Maps pin
🕑 Reach well before boarding time
🎒 Pack: ID for every adult, light cotton clothes, sunscreen, mosquito repellent, a cap
🏖 Extra day? Alappuzha beach and a morning shikara go well with a boat trip
🏨 Long trip? Book a stay for the night before or after the boat

Where are you coming from, and which dates?`,
};
