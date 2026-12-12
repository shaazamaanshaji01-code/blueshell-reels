# season: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd085', 'monsoon_lover', 'A', 'veranda', 'മഴ അറിയാൻ എവിടെ നോക്കണം?', [('A', 'wide', 'ബാലാ, മഴക്കാല യാത്രയ്ക്ക് പോകുമ്പോൾ മഴ പെയ്യുമോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'ശാന്തേ, മുൻകൂട്ടി അറിയാൻ എന്തെങ്കിലും വഴി ഉണ്ടോ?'), ('A', 'A', 'ഐഎംഡി വെബ്സൈറ്റ് നോക്കിയാൽ കൃത്യമായ കാലാവസ്ഥ വിവരം കിട്ടും.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് എപ്പോഴും ഔദ്യോഗിക വിവരങ്ങൾ പരിശോധിക്കുക.')],
 'ഐഎംഡി വെബ്സൈറ്റ്\nനോക്കി യാത്ര ഉറപ്പാക്കൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് ആലപ്പുഴയിലേക്ക് യാത്ര തിരിക്കും മുൻപ് കാലാവസ്ഥ വിവരങ്ങൾ അറിയുന്നത് നന്നായിരിക്കും. ഐഎംഡി വെബ്സൈറ്റ് വഴി കൃത്യമായ മുന്നറിയിപ്പുകൾ പരിശോധിക്കാം. മഴക്കാല യാത്രയ്ക്ക് നിങ്ങൾ തയ്യാറാണോ?',
 cap_en='Check the official IMD website for weather updates before planning your Alappuzha trip. Stay prepared for monsoon rains. Are you ready for a rain trip?',
 cap_mg='Mazhakkalath Alappuzhayilekk yathra thirikkum munp kalavastha vivarangal ariyunnath nannayirikkum. IMD website vazhi krithyamaya munnariyippukal parisodikkam. Mazhakkala yathraykk ningal thakaraano?')

duo('snd086', 'festival_seeker', 'A', 'jetty', 'ചുണ്ടൻ വള്ളത്തിന് എത്ര നീളമുണ്ട്?', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി മത്സരത്തിന് ഇറങ്ങുന്ന ചുണ്ടൻ വള്ളങ്ങൾ കണ്ടിട്ടുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, ഇവയ്ക്ക് ഇത്രയും വലിപ്പം ഉണ്ടാകുമോ?'), ('A', 'A', 'നൂറ് അടിക്കും മുകളിലാണ് ചുണ്ടൻ വള്ളങ്ങളുടെ നീളം വരുന്നത്.'), ('V', 'wide', 'കായൽ കാഴ്ചകൾ നേരിട്ട് കണ്ട് അനുഭവിച്ചറിയൂ.')],
 'വള്ളംകളി കാഴ്ചകൾ\nനേരിട്ട് കണ്ടറിയൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='പുന്നമടക്കായലിലെ വള്ളംകളി മത്സരങ്ങൾ നേരിട്ട് കാണുന്നത് പ്രത്യേക അനുഭൂതിയാണ്. നൂറടിയിൽ കൂടുതൽ നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ കായലിനെ ആവേശത്തിലാക്കുന്നു. നിങ്ങൾ വള്ളംകളി കണ്ടിട്ടുണ്ടോ?',
 cap_en='Witnessing snake boat races on Punnamada Lake is a thrilling experience. These boats measure over 100 feet in length. Have you ever watched a boat race live?',
 cap_mg='Punnamadakkayalile vallamkali malsarangal nerittu kaanunnath prathyeka anubhoothiyaan. Nooradiyil kooduthal neelamulla chundan vallangal kayaline aavesathilaakkunnu. Ningal vallamkali kandittundo?')

duo('snd087', 'festival_seeker', 'A', 'canal', 'വള്ളംകളി തീയതി എപ്പോഴും മാറാറുണ്ടോ?', [('A', 'wide', 'സുനിലേ, നെഹ്റു ട്രോഫി തീയതി സാധാരണ എപ്പോഴാണ് വരാറുള്ളത്?'), ('V', 'V', 'പ്രിയേ, ആഗസ്റ്റ് മാസത്തെ രണ്ടാമത്തെ ശനിയാഴ്ചയല്ലേ നടക്കാറുള്ളത്?'), ('A', 'A', 'ചില വർഷങ്ങളിൽ തീയതികൾ മാറാറുണ്ട്, അതിനാൽ ഔദ്യോഗികമായി ഉറപ്പാക്കണം.'), ('V', 'wide', 'യാത്ര പ്ലാൻ ചെയ്യും മുൻപ് തീയതി കൃത്യമായി ചോദിച്ചറിയുക.')],
 'വള്ളംകളി തീയതി\nഔദ്യോഗികമായി അറിയൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി സാധാരണയായി ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് നടക്കാറുള്ളതെങ്കിലും തീയതികളിൽ മാറ്റം വരാറുണ്ട്. ഔദ്യോഗിക അറിയിപ്പുകൾ പരിശോധിച്ച് ടിക്കറ്റും യാത്രയും പ്ലാൻ ചെയ്യുക. വള്ളംകളി കാണാൻ പോകാൻ പ്ലാനുണ്ടോ?',
 cap_en='Nehru Trophy Boat Race date usually falls on the second Saturday of August but can change in some years. Always confirm the official date before planning. Planning to watch the race this year?',
 cap_mg='Nehru Trophy vallamkali sadharanayayi August randam saniyakzhayaan nadakkaarullegilum theeyathikalil maattam varaarund. Official ariyippukal parisodhich yathra plan cheyyuka. Vallamkali kaanaan pogaan plan undo?')

duo('snd089', 'winter_visitor', 'B', 'balcony', 'എസി സമയം എങ്ങനെ അറിയാം?', [('A', 'wide', 'വിവേക്, സീസൺ സമയത്ത് പോകുമ്പോൾ എസി പ്രവർത്തിക്കുന്ന സമയം തുല്യമാണോ?'), ('V', 'V', 'അമ്മൂ, എല്ലാ ബോട്ടിലും ഒരേ എസി സമയമാണോ ഉള്ളത്?'), ('A', 'A', 'ഓരോ ബോട്ടിലും റൂട്ടും എസി സമയവും അതിഥികളുടെ എണ്ണവും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ കൃത്യമായ സമയം ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'എസി സമയം\nചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകളിൽ എസി പ്രവർത്തിക്കുന്ന സമയവും അതിഥികളുടെ പരിധിയും ഓരോ ബോട്ടനുസരിച്ച് വ്യത്യാസപ്പെടും. ബുക്കിംഗിന് മുൻപ് ഇതെല്ലാം വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. ഹൗസ്ബോട്ട് യാത്ര ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='AC operating hours and guest limits vary by boat and season. Always ask and get clarity on WhatsApp before finalizing your booking. Thinking of a houseboat trip?',
 cap_mg='Houseboatukalil AC pravarthikkunna samayam moolam maattam varaam. Booking munp ithellam WhatsAppil chodich urappakkuka. Houseboat yathra aagrahikkunnundo?')

duo('snd090', 'summer_holiday', 'A', 'houseboat', 'ഓണം സീസണിൽ റൂട്ട് മാറുമോ?', [('A', 'wide', 'ബൈജൂ, ഉത്സവ സീസണിൽ യാത്ര ചെയ്യുമ്പോൾ റൂട്ട് മാറാറുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, കായലിലെ തിരക്ക് കാരണം വഴി തിരിച്ചു വിടുമോ?'), ('A', 'A', 'തിരക്കുള്ള ദിവസങ്ങളിൽ റൂട്ടുകളും ഭക്ഷണ ക്രമങ്ങളും മാറ്റത്തിന് വിധേയമാണ്.'), ('V', 'wide', 'വിവരങ്ങൾ മുൻകൂട്ടി ബോട്ട് ഉടമയോട് ചോദിക്കുക.')],
 'സീസൺ യാത്രയ്ക്ക്\nറൂട്ട് ചോദിച്ചറിയൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം, വള്ളംകളി തുടങ്ങിയ ഉത്സവ സീസണുകളിൽ കായലിൽ നല്ല തിര അനുഭവപ്പെടാറുണ്ട്. അതിനാൽ സമയത്തിലും റൂട്ടിലും വരുന്ന മാറ്റങ്ങൾ മുൻകൂട്ടി മനസ്സിലാക്കുക. ഓണത്തിന് കായൽ യാത്ര പദ്ധതിയിടുന്നുണ്ടോ?',
 cap_en='Routes and schedules may shift during peak festival seasons like Onam. Get written updates on all details beforehand. Are you planning an Onam backwater trip?',
 cap_mg='Onam vallamkali thudangiya visesha divasangalil kayalil nalla thirakku anubhavappadaarund. Samayathilum routilum varunna maattangal munkootti ariyeendathund. Onathinu kayal yathra plan cheyyunnundo?')

