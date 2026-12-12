# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd106', 'big_gang', 'A', 'houseboat', 'വലിയ സംഘം പോകുമ്പോൾ\nഅറിയേണ്ട ഒന്നാം കാര്യം', [('A', 'wide', 'ബൈജൂ, എല്ലാവരും ഒന്നിച്ച് ഒരൊറ്റ ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ആളുകളുടെ എണ്ണം അനുസരിച്ച് ബോട്ടിന്റെ ശേഷി മാറില്ലേ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും ആളുകളുടെ പരിധി വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങണം.')],
 'വലിയ സംഘമാണോ\nവിവരങ്ങൾ എഴുതി വാങ്ങൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പുമായി യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ടിന്റെ ശേഷി മുൻകൂട്ടി ചോദിച്ചറിയണം. ഓരോ ബോട്ടിനും അനുവദനീയമായ ആളുകളുടെ എണ്ണം വ്യത്യസ്തമായിരിക്കും. എല്ലാ കാര്യങ്ങളും വാട്സ്ആപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='When planning a trip with a large group, always clarify the capacity of the boat in advance. Guest limits vary from boat to boat. Get all details confirmed in writing on WhatsApp. What are your group travel doubts?',
 cap_mg='Valiya groupumaayi yaathra plan cheyyumbol boatinte capacity munkootti chodichariyanam. Oro boatinum aalukalude paridhi vyakthyasthamayirikkum. Ellam WhatsAppil message aayi vaangi mekkuka. Ningalude samsayangal comment cheyyu?')

duo('grd107', 'bachelor_trip', 'B', 'balcony', 'ബാച്ചിലർ ട്രിപ്പിൽ\nപാട്ട് വെക്കാൻ പറ്റുമോ?', [('A', 'wide', 'വിവേക്, യാത്രയ്ക്കിടയിൽ ബോട്ടിൽ പാട്ട് വെക്കാൻ അനുവാദമുണ്ടോ?'), ('V', 'V', 'അമ്മൂ, മ്യൂസിക് റൂളുകൾ ഓരോ ബോട്ടിനും വ്യത്യസ്തമല്ലേ?'), ('A', 'A', 'അതേ, ശബ്ദ പരിധിയും സമയവും മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ നിബന്ധനകളും വാട്സ്ആപ്പിൽ മെസ്സേജ് വാങ്ങി വെക്കൂ.')],
 'പാട്ട് വെക്കും മുൻപ്\nനിയമങ്ങൾ ചോദിച്ചറിയൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ബാച്ചിലർ ട്രിപ്പുകളിൽ പാട്ട് വെക്കുന്ന കാര്യത്തിൽ ഓരോ ബോട്ടിനും വ്യവസ്ഥകൾ ഉണ്ട്. സമയവും ശബ്ദ പരിധിയും മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം. വാട്സ്ആപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങാൻ ഓർക്കുക. ഇത്തരം അനുഭവങ്ങൾ ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='Music rules and timing vary between boats for group trips. Always ask about music guidelines in advance and confirm via WhatsApp text. Have you faced music restriction issues before?',
 cap_mg='Bachelor trippukalil paattu vekkunna kaaryathil oro boatinum vyavasthakal undu. Samayavum sabda paridhiyuvum munkootti chodichu manassilaakkanam. WhatsAppil vivarangal ezhuthi vaangaan orkkuka. Itharam anubhavangal undayittundo?')

duo('grd108', 'office_friends', 'A', 'office', 'യാത്രയ്ക്ക് തൊട്ടുമുമ്പ്\nആളെണ്ണം കൂടിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ട്രിപ്പിന് അവസാന നിമിഷം കൂടുതൽ ആളുകൾ വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ബോട്ടിലെ ശേഷിയും ബെഡ്റൂം എണ്ണവും മാറില്ലേ?'), ('A', 'A', 'ആളെണ്ണം മാറിയാൽ ഉള്ള വ്യവസ്ഥകൾ നേരത്തെ ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സ്ആപ്പിൽ സ്ഥിരീകരിച്ച് വാങ്ങുക.')],
 'ആളെണ്ണം മാറിയാൽ\nമുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് ആളെണ്ണം മാറിയാൽ ബോട്ടിന്റെ സൗകര്യങ്ങളിൽ വ്യത്യാസം വരാം. അധിക ആളുകൾ വന്നാൽ എന്ത് ചെയ്യണം എന്ന് മുൻകൂട്ടി ചോദിക്കുക. കാര്യങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങി വെക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ?',
 cap_en='If your group size changes last minute, boat accommodations may need adjustments. Always clarify policies regarding group size changes beforehand on WhatsApp. Got questions about group trips?',
 cap_mg='Yaathraykku munpu aalennam maariyaal boatinte saukaryangalil vyathyaasam varaam. Adhika aalukal vannaal endhu cheyyanam enn munkootti chodikkuka. Kaaryangal WhatsAppil ezhuthi vaangi vekkoo. Samsayangal chodikkoo?')

duo('grd109', 'college_friends', 'A', 'veranda', 'രാത്രി കിടക്കാൻ\nബെഡ്റൂം തികയുമോ?', [('A', 'wide', 'ബാലാ, രാത്രി തങ്ങുമ്പോൾ എത്ര ബെഡ്റൂം വേണമെന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിന്റെയും ബെഡ്റൂം എണ്ണം വ്യത്യസ്തമല്ലേ?'), ('A', 'A', 'അതേ, ഗ്രൂപ്പിന് അനുയോജ്യമായ മുറികൾ ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'wide', 'കാര്യങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങി വെയ്ക്കുക.')],
 'രാത്രി യാത്രയിൽ\nമുറികളുടെ എണ്ണം ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='രാത്രി തങ്ങുന്ന ഗ്രൂപ്പ് യാത്രകളിൽ ആവശ്യത്തിന് ബെഡ്റൂമുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കണം. ബോട്ട് അനുസരിച്ച് മുറികളുടെ എണ്ണം വ്യത്യാസപ്പെടും. വിവരങ്ങൾ വാട്സ്ആപ്പിൽ സ്ഥിരീകരിച്ച് വാങ്ങുക. നിങ്ങളുടെ ഗ്രൂപ്പ് യാത്രകൾ എങ്ങനെയായിരുന്നു?',
 cap_en='For overnight group trips, make sure the bedroom count fits your group. Bedroom availability differs across boats, so confirm details over WhatsApp. How do you usually plan overnight trips?',
 cap_mg='Raathri thangunna group yaathrakalil aavasyathinnu bedroomukal undenn urappaakkanam. Boat anusarichu murikalude ennam vyathyaasappadum. Vivarangal WhatsAppil sthireecharichu vaanguka. Ningalude group yaathrakal enganeyayirunnu?')

duo('grd110', 'girls_trip', 'B', 'canal', 'രണ്ട് ബോട്ട് വേണമെങ്കിൽ\nഇത് ശ്രദ്ധിക്കണം', [('A', 'wide', 'സുനിലേ, ആളെണ്ണം കൂടുതലാണെങ്കിൽ രണ്ട് ബോട്ട് എടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിന്റെയും സമയവും റൂട്ടും ഒരുപോലെ ആയിരിക്കുമോ?'), ('A', 'A', 'ബോട്ടിന്റെ സമയവും റൂട്ടും വ്യത്യാസപ്പെടാം, മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'രണ്ടു ബോട്ടിന്റെയും വിവരങ്ങൾ വാട്സ്ആപ്പിൽ വാങ്ങി വെക്കൂ.')],
 'രണ്ട് ബോട്ടാണോ\nവിവരങ്ങൾ എഴുതി വാങ്ങൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് രണ്ട് ബോട്ട് വേണമെങ്കിൽ സമയവും റൂട്ടും മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിന്റെയും രീതികൾ വ്യത്യാസപ്പെടാം. എല്ലാം വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങി വെക്കുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ?',
 cap_en='If your group needs two boats, check timings and routes in advance for both boats. Operations can differ per boat, so get details written on WhatsApp. What are your travel concerns?',
 cap_mg='Valiya groupukalkk rendu boat venamengil samayavum routum munkootti chodikkanam. Oro boatinteyum reethikal vyathyaasappadaam. Ellam WhatsAppil ezhuthi vaangi vekkuka. Kooduthal ariyan comment cheyyu?')

duo('grd111', 'office_friends', 'B', 'home', 'ഓഫീസ് യാത്രയിൽ\nഎസി സമയം എപ്പോഴാണ്?', [('A', 'wide', 'അരുണേ, ബോട്ടിലെ എസി പ്രവർത്തിക്കുന്ന സമയം എത്ര മണിക്കൂറാണ്?'), ('V', 'V', 'സ്നേഹേ, എസി സമയം ബോട്ട് അനുസരിച്ച് വ്യത്യാസപ്പെടില്ലേ?'), ('A', 'A', 'അതേ, എസി ലഭിക്കുന്ന സമയം ചോദിച്ച് അറിയണം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സ്ആപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങി വെക്കൂ.')],
 'ഓഫീസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഓഫീസ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ എസി പ്രവർത്തിക്കുന്ന സമയം മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിന്റെയും എസി സമയം വ്യത്യാസപ്പെടാം. ഈ വിവരം ഓഫീസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning an office trip, clarify the AC hours in advance as they vary per boat. Get it confirmed on WhatsApp text. Send this to a colleague planning your next trip.',
 cap_mg='Office trippukal plan cheyyumbol AC pravarthikkunna samayam munkootti chodikkanam. Oro boatinteyum AC samayam vyathyaasappadaam. Ee vivaram office trip plan cheyyunna koottukaaranu ayachu kodukkoo.')
