"""Captions in three languages (Malayalam, English, Manglish), written for Instagram search.
Instagram reads caption words to decide what a post is about and when to show it in search, so each caption names the
topic people actually type ("company registration Kerala", "private limited company", "LLP", "OPC", "company name",
"annual filing", "documents") in all three ways Malayalis search. Hashtags: at most 5 (Instagram's limit since Dec 2025).
A script may carry its own cap_ml / cap_en / cap_mg (written by the refill task); otherwise the topic text below is used.
No prices anywhere; facts only from the checked list in bank/batch01.py."""
import zlib, re

TOPIC = {
    'BOAT': dict(ml='ഡേ ക്രൂയിസ് വേണോ ഓവർനൈറ്റ് വേണോ? സമയം, കൂടെയുള്ളവർ, എന്ത് കാണണം എന്നതനുസരിച്ച് തീരുമാനിക്കാം. ആലപ്പുഴ ഹൗസ്ബോട്ട് ട്രിപ്പിന് മുമ്പ് ഇതറിയണം.', en="Planning an Alappuzha houseboat trip? Day cruise, overnight stay or a short shikara ride: the right one depends on your time, who's coming and what you want to see. Alleppey houseboat tips before you book.", mg='Alappuzha houseboat trip plan undo? Day cruise aano overnight aano shikara aano ennu ningalude samayavum koode varunnavarum nokki theerumaanikkaam.'),
    'OVERNIGHT': dict(ml='ഓവർനൈറ്റ് ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യും മുമ്പ് ചെക്ക്-ഇൻ സമയം, AC സമയം, ബെഡ്റൂം, ഫുഡ് ഇതൊക്കെ ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.', en='Booking an overnight houseboat in Alleppey? Ask the check-in and check-out time, AC hours, bedrooms and meals, and get it in writing on WhatsApp.', mg='Overnight houseboat book cheyyum munpu check-in time, AC time, bedroom, food ellaam chodichu WhatsApp-il ezhuthi vaangu.'),
    'HONEYMOON': dict(ml='ഹണിമൂൺ ഹൗസ്ബോട്ട്: നിങ്ങൾ രണ്ടുപേർക്ക് മാത്രമുള്ള ബോട്ട് ആണോ എന്ന് ചോദിക്കൂ, ബെഡ്റൂമിന്റെ പുതിയ വീഡിയോ വാങ്ങൂ.', en="Honeymoon houseboat in Alappuzha? Ask for a boat just for the two of you, a recent video of the bedroom, and what time you'll be on the water at sunset.", mg='Honeymoon houseboat aano? Ningal randuperkku maathramulla boat aano ennu chodikku, bedroom-inte puthiya video vaangu.'),
    'FAMILY': dict(ml='കുട്ടികളും മുതിർന്നവരുമായി ഹൗസ്ബോട്ട് ട്രിപ്പ്: എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്, കുട്ടികളെ എപ്പോഴും ശ്രദ്ധിക്കുക, മുതിർന്നവർ കയറുന്ന വഴി ചോദിക്കുക.', en="Family houseboat trip with kids and elders? Life jackets for everyone including kids' sizes, kids supervised near the edges, and ask how elders will board.", mg='Kuttikalum mudhirnnavarumaayi houseboat trip aano? Ellaavarkkum life jacket, kuttikale eppozhum shradhikkuka, elders kayarunna vazhi chodikkuka.'),
    'GROUP': dict(ml='ഫ്രണ്ട്സ് ഗ്യാങ്ങുമായി ഹൗസ്ബോട്ട്: ഒരു ബോട്ടിൽ എത്ര പേർ ആകാം എന്ന് ചോദിക്കൂ, വലിയ ഗ്രൂപ്പിന് രണ്ട് ബോട്ട് നല്ലതാണോ എന്നും.', en='Houseboat trip with friends? Ask how many people one boat can take, whether two boats suit a bigger gang, and the music rules on board.', mg='Friends gang-umaayi houseboat aano? Oru boat-il ethra per aakaam ennu chodikku, valiya group-nu randu boat nallathaano ennum.'),
    'CORPORATE': dict(ml='ടീം ഔട്ടിംഗ് ഹൗസ്ബോട്ടിൽ: ഹെഡ്\u200cകൗണ്ട്, ഫുഡ്, ബോർഡിംഗ് പോയിന്റ്, എല്ലാവർക്കും ഒരേ റിപ്പോർട്ടിംഗ് സമയം ആദ്യമേ ഉറപ്പിക്കൂ.', en='Planning a corporate team outing on a houseboat in Alleppey? Fix the headcount, food needs, boarding point and one reporting time for everyone first.', mg='Team outing houseboat-il aano? Headcount, food, boarding point, ellaarkkum oru reporting time aadyame urappikku.'),
    'CELEBRATE': dict(ml='ബോട്ടിൽ ബർത്ത്ഡേയോ ആനിവേഴ്സറിയോ സർപ്രൈസോ? എന്തൊക്കെ ഒരുക്കാം, എന്ത് കൊണ്ടുവരണം എന്ന് ആദ്യം ചോദിക്കൂ.', en='Birthday, anniversary or a proposal on a houseboat? Ask what can be arranged and what you should bring, and plan the surprise for sunset.', mg='Boat-il birthday-o anniversary-o surprise-o? Enthokke orukkaam, enthu konduvaranam ennu aadyam chodikku.'),
    'SEASON': dict(ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ട്രിപ്പിന് ഏത് മാസം? മഴക്കാലം, വള്ളംകളി ദിവസങ്ങൾ, അവധി ദിവസങ്ങൾ: ഓരോന്നിനും ശ്രദ്ധിക്കേണ്ടത് വേറെ.', en='Best time for an Alappuzha houseboat trip? Monsoon, boat race days and holidays each need different planning. Check the forecast and the announced race date.', mg='Alappuzha houseboat trip-nu ethu maasam? Mazhakkaalam, vallamkali days, holidays: oronninum shradhikkendathu vere.'),
    'MONSOON': dict(ml='മഴക്കാലത്ത് ഹൗസ്ബോട്ട്? യാത്രയ്ക്ക് മുമ്പ് IMD ഫോർകാസ്റ്റ് നോക്കൂ, മഴ കാരണം ക്യാൻസൽ ആയാലുള്ള നിയമം എഴുതി വാങ്ങൂ.', en='Monsoon houseboat trip in Kerala? Check the IMD forecast before you go and get the weather cancellation rule in writing.', mg='Mazhakkaalathu houseboat aano? Yaathrakku munpu IMD forecast nokku, mazha kaaranam cancel aayaalulla rule ezhuthi vaangu.'),
    'FOOD': dict(ml='ഹൗസ്ബോട്ടിലെ ഫുഡ്: ഏതൊക്കെ ഭക്ഷണം ഉൾപ്പെടും, വെജ്-നോൺ വെജ്, കുട്ടികൾക്കുള്ളത് ഇതൊക്കെ ചോദിക്കൂ. മെനു ബോട്ട് അനുസരിച്ച് മാറും.', en="Food on an Alleppey houseboat: ask which meals are included, veg or non-veg, kids' food and diet needs. Menus differ by boat, so get it in writing.", mg='Houseboat-ile food: ethokke meals undu, veg-non veg, kuttikalkkullathu ithokke chodikku. Menu boat anusarichu maarum.'),
    'ROUTE': dict(ml='ഹൗസ്ബോട്ട് റൂട്ട് ഫിക്സഡ് അല്ല. ഏതൊക്കെ ഭാഗം കാണും, വലിയ കായലാണോ ചെറിയ കനാലുകളാണോ, രാത്രി എവിടെ നിർത്തും എന്ന് ചോദിക്കൂ.', en='Houseboat routes in Alappuzha are not fixed. Ask which areas the trip covers, the big lake or village canals, and where the boat stops for the night.', mg='Houseboat route fixed alla. Ethokke bhaagam kaanum, valiya kaayal aano cheriya canal aano, raathri evide nirthum ennu chodikku.'),
    'CHECKLIST': dict(ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്ത് പൈസ അടയ്ക്കും മുമ്പ്: ബോട്ടിന്റെ പുതിയ വീഡിയോ, എന്തൊക്കെ ഉൾപ്പെടും എന്ന് എഴുതി, അഡ്വാൻസ് റസീറ്റ്, ക്യാൻസലേഷൻ നിയമം.', en="Before you pay for a houseboat in Alleppey: a recent video of the actual boat, what's included in writing, a receipt for the advance and the cancellation rule.", mg='Houseboat book cheythu paisa adakkum munpu: boat-inte puthiya video, enthokke undu ennu ezhuthi, advance receipt, cancellation rule.'),
    'SHIKARA': dict(ml='സമയം കുറവാണോ? ഷിക്കാര റൈഡ്: എത്ര നേരം, ഏത് ഭാഗം, രാവിലെയോ സൂര്യാസ്തമയമോ എന്ന് ചോദിച്ച് തിരഞ്ഞെടുക്കൂ.', en='Short on time in Alappuzha? A shikara ride: ask the duration options, which canals, and pick a morning or sunset ride.', mg='Samayam kuravaano? Shikara ride: ethra neram, ethu bhaagam, raavile aano sunset aano ennu chodichu theranjedukku.'),
    'TRIP': dict(ml='സ്കൂൾ, കോളേജ് ബോട്ട് ട്രിപ്പ്: ഒരു കോൺടാക്ട് പേഴ്സൺ, ഓരോ കുട്ടിക്കും ലൈഫ് ജാക്കറ്റ്, ഡെക്കിൽ എപ്പോഴും ശ്രദ്ധ.', en='School or college trip on the Alappuzha backwaters? One contact person, a life jacket for every student and supervision on deck at all times.', mg='School, college boat trip aano? Oru contact person, oro kuttikkum life jacket, deck-il eppozhum shradha.'),
    'SHOOT': dict(ml='കായലിൽ പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ടോ റീൽ ഷൂട്ടോ? രാവിലെയോ സൂര്യാസ്തമയത്തിന് മുമ്പോ ആണ് നല്ല വെളിച്ചം. ഡ്രോൺ ആണെങ്കിൽ നിയമം ആദ്യം നോക്കൂ.', en="Pre-wedding or content shoot on the Alleppey backwaters? Best light is early morning or before sunset. Flying a drone? Check India's drone permission rules first.", mg='Kaayalil pre-wedding shoot-o reel shoot-o? Raavile aano sunset-nu munpu aano nalla light. Drone aanel rule aadyam nokku.'),
    'PLAN': dict(ml='ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ: എയർപോർട്ടോ ട്രെയിനോ, ബോർഡിംഗിന് മുമ്പ് എത്താനുള്ള സമയം, ബോട്ടിന് മുമ്പോ ശേഷമോ ഒരു സ്റ്റേ.', en='Planning your Alappuzha trip? Flight or train, arriving before boarding time, and a night in a stay before or after the houseboat.', mg='Alappuzha trip plan: airport aano train aano, boarding-nu munpu ethaanulla samayam, boat-nu munpo shesham oru stay.'),
}
SEGMENT = {
    'first_timer': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For first-time houseboat visitors.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'short_visit': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For visitors with just a day in Alappuzha.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'weekend_couple': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For couples on a weekend trip.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'family_first': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For families taking their first houseboat trip.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'nri_visit': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For NRIs visiting Kerala on holiday.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'newly_married': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For newly married couples.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'surprise_planner': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For partners planning a surprise.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'budget_couple': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For couples planning a simple trip.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'nri_couple': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For NRI couples home for a holiday.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'anniversary_couple': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For couples celebrating an anniversary.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'kids_small': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For families with small kids.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'elders_trip': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For trips with parents and grandparents.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'joint_family': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For joint families travelling together.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'first_family_trip': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For families on their first trip together.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'non_swimmers': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For families with non-swimmers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'college_friends': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For college friends.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'bachelor_trip': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For bachelor trips.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'office_friends': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For office friends.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'big_gang': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For big groups of friends.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'girls_trip': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en="For girls' trips.", mg='Ingane oru trip plan cheyyunnavarkku.'),
    'hr_planner': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For HR teams planning outings.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'startup_team': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For startup teams.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'client_hosting': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For companies hosting clients.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'offsite_day': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For team offsite days.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'award_trip': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For team award trips.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'birthday': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For birthday plans.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'anniversary': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For anniversary plans.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'proposal': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For proposal plans.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'baby_shower': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For baby shower plans.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'reunion': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For family and batch reunions.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'monsoon_lover': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For monsoon lovers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'winter_visitor': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For winter holiday visitors.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'festival_seeker': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people coming for boat races and festivals.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'summer_holiday': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For summer holiday families.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'long_weekend': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For long-weekend travellers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'veg_family': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For vegetarian families.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'seafood_lover': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For seafood lovers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'kids_food': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For parents of small kids.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'special_diet': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people with diet needs.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'first_kerala_meal': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For first-time visitors to Kerala food.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'first_timer_route': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For first-time visitors.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'lake_vs_canal': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people choosing lake or canals.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'village_life': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people who want village life.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'photo_route': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For photo lovers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'short_time': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people short on time.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'online_booker': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people booking online.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'first_booking': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For first-time bookers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'burned_before': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people who had a bad booking before.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'big_group_booking': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For organisers of big groups.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'avoid_surprises': dict(ml='ബുക്ക് ചെയ്യും മുൻപ് ഇത് അറിഞ്ഞിരിക്കൂ.', en='Know this before you book.', mg='Book cheyyum munpu ithu arinjirikkoo.'),
    'night_halt_first_timer': dict(ml='ആദ്യമായി ഹൗസ്ബോട്ടിൽ രാത്രി തങ്ങുന്നവർക്ക്.', en='For first-time overnight stays.', mg='Aadyamaayi houseboatil raathri thangunnavarkku.'),
    'far_away_booker': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people booking from far away.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'two_hours_only': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people with two hours.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'day_trip': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For day-trip visitors.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'budget_visitor': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For visitors keeping it simple.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'sunset_seeker': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For sunset lovers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'elders_short': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For elders who prefer a short ride.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'school_teacher': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For school teachers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'college_rep': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For college trip organisers.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'pta_planner': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For PTA trip planners.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'tuition_centre': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For tuition centres.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'ncc_nss': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For NCC and NSS units.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'prewedding': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For couples planning a pre-wedding shoot.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'content_creator': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For content creators.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'family_photos': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For families wanting photos.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'brand_shoot': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For brands planning a shoot.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'save_the_date': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For save-the-date shoots.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'airport_arrival': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people flying in.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'train_arrival': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For people coming by train.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'nri_family': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For NRI families.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'out_of_state': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For visitors from other states.', mg='Ingane oru trip plan cheyyunnavarkku.'),
    'multi_day_kerala': dict(ml='ഇങ്ങനെ ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക്.', en='For multi-day Kerala trips.', mg='Ingane oru trip plan cheyyunnavarkku.'),
}
# 26 Nov review (GROWTH_PLAN rule 3: 134k reach, ~6 keyword comments): ONE keyword per caption and the concrete thing
# they get. The post's own unique keyword still works in the worker (kwmap) but is no longer shown.
CTA = dict(ml="{base} എന്ന് കമന്റ് ചെയ്യൂ 👇 {promise_ml} DM-ൽ അയച്ചുതരാം",
           en="Comment {base} 👇 and we'll DM you {promise_en}",
           mg="{base} ennu comment cheyyu 👇 {promise_mg} DM-il ayachu tharaam")
EARLY = "💬 Comment {base} 👇"
SEND_ML = "ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ഒരു കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ 📤"
PROMISE_EN = {'BOAT': 'the guide to pick your trip type', 'OVERNIGHT': 'what to ask before an overnight stay', 'HONEYMOON': 'the honeymoon houseboat checklist', 'FAMILY': 'the family trip checklist', 'GROUP': 'the group trip planner', 'CORPORATE': 'the team outing planning list', 'CELEBRATE': 'ideas for celebrating on a boat', 'SEASON': 'the guide to choosing the month', 'MONSOON': 'monsoon trip tips', 'FOOD': 'the questions to ask about food', 'ROUTE': 'the questions to ask about the route', 'CHECKLIST': 'the before-you-pay checklist', 'SHIKARA': 'the shikara ride guide', 'TRIP': 'the school / college trip checklist', 'SHOOT': 'shoot planning tips', 'PLAN': 'the Alappuzha trip planner'}

def _promise_ml(s):
    sub = (s.get("cta") or ("", ""))[1] or ""
    sub = sub.replace("എന്ന് കമന്റ് ചെയ്യൂ", "").replace("\n", " ").strip()
    for tail in ("അയച്ചുതരാം", "ഞങ്ങൾ പറഞ്ഞുതരാം"): sub = sub.removesuffix(tail).strip()   # START promise ends "ഞങ്ങൾ പറഞ്ഞുതരാം": avoid "... പറഞ്ഞുതരാം DM-ൽ അയച്ചുതരാം"
    return sub or "ഗൈഡ്"
# hashtags: 1 core + 1 local + 1 topic + 1 segment + 1 rotating (5 total, Instagram's cap)
H_LOCAL = ["#alleppey", "#alappuzha", "#kerala", "#keralabackwaters", "#godsowncountry"]
H_TOPIC = {'BOAT': ['#houseboat', '#daycruise', '#alleppeyhouseboat'], 'OVERNIGHT': ['#houseboatstay', '#overnightstay', '#alleppeyhouseboat'], 'HONEYMOON': ['#honeymoon', '#keralahoneymoon', '#couplegoals'], 'FAMILY': ['#familytrip', '#familytime', '#travelwithkids'], 'GROUP': ['#friendstrip', '#gangtrip', '#travelgram'], 'CORPORATE': ['#teamouting', '#corporatetrip', '#offsite'], 'CELEBRATE': ['#birthdaysurprise', '#anniversary', '#proposal'], 'SEASON': ['#keralamonsoon', '#nehrutrophy', '#vallamkali'], 'MONSOON': ['#monsoon', '#keralamonsoon', '#rainyday'], 'FOOD': ['#keralafood', '#karimeen', '#keralameals'], 'ROUTE': ['#vembanadlake', '#kuttanad', '#backwaters'], 'CHECKLIST': ['#traveltips', '#bookingtips', '#travelsmart'], 'SHIKARA': ['#shikara', '#shikararide', '#backwaters'], 'TRIP': ['#schooltrip', '#collegetrip', '#studytour'], 'SHOOT': ['#prewedding', '#prewedshoot', '#keralawedding'], 'PLAN': ['#keralatrip', '#keralatourism', '#travelplanning']}
H_SEG = {}
CORE = {"co": "#alleppeyhouseboat"}
H_EXTRA_T = {}
H_EXTRA = ["#houseboat", "#keralatourism", "#backwaters", "#travelkerala", "#incredibleindia"]

def _pick(xs, key): return xs[zlib.crc32(key.encode()) % len(xs)]

def hashtags(item_id, base, segment, topic="co"):
    extra = H_EXTRA_T.get(topic, H_EXTRA)
    tags = [CORE.get(topic, CORE["co"]), _pick(H_LOCAL, item_id + "l"), _pick(H_TOPIC.get(base, extra), item_id + "t"), H_SEG.get(segment, "#keralabackwaters")]
    tags = list(dict.fromkeys(tags))
    for x in [_pick(extra, item_id + "x")] + extra + H_EXTRA:
        if len(tags) >= 5: break
        if x not in tags: tags.append(x)
    return " ".join(tags[:5])

# 10 Dec (owner): reels that state rules point people to the official source so they can check and learn more
OFFICIAL = {"season": "keralatourism.org", "plan": "keralatourism.org"}

def caption(s, head):
    """s: script (needs id, segment, base, kw; optional cap_ml/cap_en/cap_mg). head: the first line people see (hook)."""
    base, kw, seg = s["base"], s["kw"], s.get("segment", "")
    t, g = TOPIC.get(base, TOPIC["BOAT"]), SEGMENT.get(seg, {})
    tags = hashtags(s["id"], base, seg, s.get("topic") or "co")
    def build(with_seg):
        # 27 Nov weekly review: reels show only the first caption line or two, and viewers leave at ~6 s, before the end card.
        # So the one keyword sits right under the hook, and a send-to-a-friend ask (sends drive non-follower reach) follows the ml text.
        parts = [head.strip() + "\n" + EARLY.format(base=base)]
        for lang in ("ml", "en", "mg"):
            own = s.get("cap_" + lang)
            para = own or t[lang]
            if g and (with_seg or not own):   # topic text always had the segment; custom text gets it on its own line
                para += ("\n" if own else " ") + g[lang]
            if lang == "ml": para += "\n" + SEND_ML
            parts.append(para + "\n" + CTA[lang].format(base=base, promise_ml=_promise_ml(s), promise_en=PROMISE_EN.get(base, "our free guide"), promise_mg=PROMISE_EN.get(base, "free guide").removeprefix("the ")))
        return "\n\n".join(parts + [tags])
    out = build(True)
    if len(out) > 2200: out = build(False)   # too long: drop the segment line from custom captions, never the CTA / hashtags
    if len(out) > 2200:                       # still too long: shorten the opening line, keep the end intact
        cut = len(out) - 2200 + 1
        out = out[:max(0, len(head.strip()) - cut)] + "…" + out[len(head.strip()):]
    assert out.count("#") <= 5 and len(out) <= 2200, s["id"]
    return out
