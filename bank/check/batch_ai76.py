# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd345', 'night_halt_first_timer', 'A', 'balcony', 'രാത്രി ഹൗസ്ബോട്ട് യാത്ര സാധ്യമാണോ?', [('A', 'wide', 'വിവേക്, രാത്രി മുഴുവൻ കായലിലൂടെ ഹൗസ്ബോട്ട് ഓടിക്കാൻ കഴിയുമോ?'), ('V', 'V', 'അമ്മൂ, ഇല്ല, വൈകുന്നേരത്തോടെ ബോട്ട് കായൽക്കരയിൽ നിർത്തിയിടും.'), ('A', 'A', 'അതെന്താണ് രാത്രി യാത്ര ചെയ്യാത്തത്?'), ('V', 'wide', 'രാത്രി മത്സ്യത്തൊഴിലാളികൾ വലവീശുന്നതിനാൽ സർക്കാർ നിരോധനമുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് പകൽ സമയത്താണ് കൂടുതൽ യാത്രയും കാഴ്ചകളും കിട്ടുക.'), ('A', 'wide', 'എങ്കിൽ ബോട്ട് എവിടെയാണ് നിർത്തുക എന്ന് നേരത്തെ ചോദിക്കാം!')],
 'പകൽ യാത്ര ആസ്വദിക്കൂ\nരാത്രി വിശ്രമിക്കാം', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് രാത്രി മുഴുവൻ കായലിലൂടെ സഞ്ചരിക്കില്ല. വൈകുന്നേരം ബോട്ട് കരയിൽ നിർത്തിയിടുകയാണ് പതിവ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് നിർത്തിയിടുന്ന സ്ഥലം ചോദിച്ച് മനസ്സിലാക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കുറിക്കൂ?',
 cap_en='Overnight houseboats in Alleppey park by the evening and do not cruise late at night. The main cruising experience happens during the day. Ask your operator about the parking location in advance. Have questions about night halt?',
 cap_mg='Alappuzha houseboat raathri muzhuvan kaayaliloode sancharikilla. Vaikunnaeram boat karayil nirthiyidukayaanu pathivu. Booking-nu munpu nirthiyidunna sthalam chodichu manassilaakkoo. Ningalude samsayangal thazhe kurikkoo?')

duo('ckd347', 'burned_before', 'B', 'jetty', 'ഫോട്ടോ മാത്രം കണ്ട് ബോട്ട് എടുക്കല്ലേ!', [('A', 'wide', 'അജ്മലേ, ഫോട്ടോയിൽ കാണുന്ന അതേ ഭംഗി ബോട്ടിന് ഉണ്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, പഴയ ഫോട്ടോകൾ കണ്ട് ബുക്ക് ചെയ്താൽ ചിലപ്പോൾ മാറ്റം വരാം.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ബോട്ട് ഉറപ്പാക്കുക?'), ('V', 'wide', 'ബോട്ടിന്റെ പേരും ഇപ്പോഴത്തെ വ്യക്തമായ വീഡിയോയും ചോദിക്കണം.'), ('V', 'V', 'ബാത്ത്റൂമും മുറികളും വൃത്തിയുള്ളതാണെന്ന് അതിലൂടെ ഉറപ്പാക്കാം.'), ('A', 'wide', 'സമാധാനമായി, ഇനി വീഡിയോ കണ്ടിട്ട് ബുക്ക് ചെയ്യാം!')],
 'ഇപ്പോഴത്തെ വീഡിയോ\nകണ്ട ശേഷം ബുക്ക് ചെയ്യൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോകൾ മാത്രം കാണരുത്. ബോട്ടിന്റെ ഇപ്പോഴത്തെ വ്യക്തമായ വീഡിയോയും ബോട്ടിന്റെ പേരും ചോദിച്ചു വാങ്ങുക. ശുചിത്വവും സൗകര്യങ്ങളും ഉറപ്പാക്കിയ ശേഷമേ മുൻകൂറായി തുക നൽകാവൂ. ബോട്ട് വീഡിയോ ചോദിക്കാറുണ്ടോ?',
 cap_en="Don't rely only on old photos when booking an Alleppey houseboat. Ask for a recent video of the exact boat showing bedrooms and bathrooms. Verify cleanliness before paying any advance. Do you ask for recent boat videos?",
 cap_mg='Alappuzha houseboat book cheyyumpol photokal maathram kaanaruthu. Boat-inte ippozhathe vyakthamaya video-yum name-um chodichu vaanguka. Suchithvavum saukaryangalum urappaakkiya seshame advance nalkavoo. Boat video chodikkaarundo?')

duo('ckd350', 'far_away_booker', 'B', 'hotellobby', 'കാലാവസ്ഥ മാറിയാൽ റീഫണ്ട് കിട്ടുമോ?', [('A', 'wide', 'ജെയ്സൺ, മഴ കാരണം യാത്ര മുടങ്ങിയാൽ അഡ്വാൻസ് തിരികെ കിട്ടുമോ?'), ('V', 'V', 'നീതൂ, ഓരോ ബോട്ടുകാരുടെയും റദ്ദാക്കൽ നിയമങ്ങൾ വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എന്ത് ചെയ്യണം?'), ('V', 'wide', 'മോശം കാലാവസ്ഥ വന്നാൽ തുക തിരികെ തരുമോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'അഡ്വാൻസ് നൽകിയ ശേഷം രസീത് വാട്സാപ്പിൽ വാങ്ങാനും മറക്കരുത്.'), ('A', 'wide', 'ഇനി റീഫണ്ട് നിയമങ്ങൾ വ്യക്തമായി ചോദിക്കാം!')],
 'ക്യാൻസലേഷൻ നിയമം\nനേരത്തെ മനസ്സിലാക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗ് നടത്തുമ്പോൾ റദ്ദാക്കൽ നിയമങ്ങൾ വ്യക്തമായി ചോദിക്കുക. മോശം കാലാവസ്ഥ കാരണം യാത്ര മുടങ്ങിയാൽ അഡ്വാൻസ് തിരികെ ലഭിക്കുമോ എന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം. അഡ്വാൻസ് രസീത് സൂക്ഷിക്കാറുണ്ടോ?',
 cap_en='Always clarify cancellation and refund policies before transferring an advance for a houseboat. Ask what happens if severe weather disrupts the trip, and keep payment receipts on WhatsApp. Do you keep advance payment receipts?',
 cap_mg='Houseboat booking nadathumpol cancellation niyamangal vyakthamayi chodikkuka. Mosham kaalavastha kaaranam yaathra mudangiyaal advance thirike labhikkumo enn WhatsApp-il ezhuthi vaanganam. Advance receipt sookshikkaarundo?')
