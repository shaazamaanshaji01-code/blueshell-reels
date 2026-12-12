# honey: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd088', 'newly_married', 'B', 'houseboat', 'ഹണിമൂൺ യാത്രയിലെ\nവലിയ അമളി?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ നമ്മൾ രണ്ടുപേർ മാത്രം ആയിരിക്കും എന്നല്ലേ വിചാരിച്ചത്?'), ('V', 'V', 'ലക്ഷ്മീ, അയ്യോ, മറ്റ് ആളുകളും ഒപ്പമുണ്ടോ?'), ('A', 'A', 'ഷെയറിംഗ് ബോട്ട് ആണോ സ്വകാര്യ ബോട്ട് ആണോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ സന്ദേശമായി ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'പ്രൈവസി വേണമെങ്കിൽ\nചോദിച്ചു അറിയുക.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രകളിൽ പ്രൈവസി വളരെ പ്രധാനമാണ്. ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ സ്വകാര്യ ബോട്ട് ആണോ എന്ന് ചോദിക്കുക. യാത്രയെക്കുറിച്ചുള്ള സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='Privacy is important for honeymoon trips. Always ask if the boat is private before booking. Have questions about your trip?',
 cap_mg='Honeymoon yathrakalil privacy valare pradhanamanu. Boat book cheyyumbol swakarya boat aano enn chodikkuka. Yathrayekkurchulla samsayangal comment cheyyoo?')

duo('hnd089', 'surprise_planner', 'A', 'homestay', 'പങ്കാളിക്ക് സർപ്രൈസ്\nനൽകാൻ ആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'ജോമോനേ, ഹണിമൂൺ യാത്രയിൽ ഒരു സർപ്രൈസ് കേക്ക് വേണം.'), ('V', 'V', 'ടീനേ, അത് ബോട്ട് ഉടമകൾ ഒരുക്കി തരുമോ?'), ('A', 'A', 'ചിലർ നൽകും, അത് മുൻകൂട്ടി വാട്സാപ്പിൽ എഴുതി ചോദിക്കണം.'), ('V', 'wide', 'സംശയങ്ങൾ നേരത്തെ എഴുതി ചോദിക്കുന്നത് നല്ലതാണ്.')],
 'സർപ്രൈസ് കാര്യം\nവാട്സാപ്പിൽ ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ സർപ്രൈസ് ഒരുക്കാൻ ആഗ്രഹമുണ്ടോ. ബോട്ടിൽ ഇത് ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക. നിങ്ങളുടെ ഹണിമൂൺ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Planning a surprise on your honeymoon trip. Ask the operator in advance via WhatsApp. What are your honeymoon doubts?',
 cap_mg='Honeymoon yathrayil surprise orukkan aagrahamundo. Boatil ithu labhikkumo enn munkrootti chodikkuka. Ningalude honeymoon samsayangal enthokkeyanu?')

duo('hnt090', 'budget_couple', 'A', 'jetty', '3 കാര്യം:\nഹണിമൂൺ ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, റൂം എസി എപ്പോഴൊക്കെ പ്രവർത്തിക്കും എന്ന് ചോദിച്ചോ?'), ('V', 'V', 'ഫാത്തിമാ, രാത്രി മാത്രം ആണോ ദിവസം മുഴുവൻ ഉണ്ടോ?'), ('A', 'A', 'എസി സമയം, സമയം എന്നിവ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങുന്നത് സുരക്ഷിതമാണ്.')],
 'വ്യക്തമായ വിവരങ്ങൾ\nഎഴുതി ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ഹണിമൂൺ ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ?',
 cap_en='Things to keep in mind while choosing a honeymoon boat. Get all details written on WhatsApp. Comment to know more?',
 cap_mg='Honeymoon boat thiranjeduakumbol sraddhikkenda karyangal. Ella vivarangalum WhatsAppil ezhuthi vanguka. Kooduthal ariyan comment cheyyoo?')

duo('hnd091', 'anniversary_couple', 'A', 'sunset', 'ബോട്ടിലെ സൂര്യാസ്തമയ\nകാഴ്ച നഷ്ടപ്പെടാതിരിക്കാൻ?', [('A', 'wide', 'ലിജോ, ശാന്തമായ സ്ഥലത്ത് വച്ച് സൂര്യൻ മറയുന്നത് കാണാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, ബോട്ട് പോകുന്ന വഴിയിൽ അത് കാണാൻ സാധിക്കുമോ?'), ('A', 'A', 'പോകുന്ന വഴിയും നിർത്തുന്ന സ്ഥലവും മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'നല്ല കാഴ്ചകൾക്കായി\nനേരത്തെ ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിലെ സൂര്യാസ്തമയ കാഴ്ചകൾ മനോഹരമാണ്. യാത്ര ചെയ്യുന്ന റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിക്കുക. നിങ്ങളുടെ യാത്ര സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Sunset views from the boat are beautiful. Ask about the route and timings in advance. What are your travel questions?',
 cap_mg='Boatile sooryasthamaya kazhchakal manoharamanu. Yathra cheyyunna routum samayavum munkootti chodikkuka. Ningalude yathra samsayangal enthokkeyanu?')

duo('hnd092', 'newly_married', 'A', 'veranda', 'ഹണിമൂൺ മുറിയുടെ\nരീതികൾ അറിയാമോ?', [('A', 'wide', 'ബാലാ, എല്ലാ ബോട്ടുകളിലെയും മുറികൾ ഒരേപോലെ ആയിരിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, ചിത്രങ്ങളിൽ കാണുന്നതുപോലെ തന്നെ ആയിരിക്കുമോ?'), ('A', 'A', 'മുറിയുടെ ചിത്രങ്ങളും വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങി വ്യക്തമാക്കണം.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കിയാൽ അബദ്ധങ്ങൾ ഒഴിവാക്കാം.')],
 'റൂം വിവരങ്ങൾ\nവാട്സാപ്പിൽ വാങ്ങി കരുതൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ ബോട്ടിലെ മുറികളുടെ വിവരങ്ങൾ മുൻകൂട്ടി അറിയുക. റൂം ചിത്രങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. യാത്രയെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Know the room details of the honeymoon boat in advance. Ask for room pictures on WhatsApp. Want to know more about the trip?',
 cap_mg='Honeymoon boatile murikalude vivarangal munkootti ariyeeka. Room chithrangal WhatsAppil chodichu vanguka. Yathrayekkurch kooduthal ariyano?')

duo('hnd093', 'surprise_planner', 'A', 'hotellobby', 'ഹണിമൂൺ ബോട്ട് നിർത്തുന്ന\nസ്ഥലം അറിയാമോ?', [('A', 'wide', 'ജെയ്സൺ, രാത്രി ബോട്ട് നിർത്തുന്നത് തിരക്കില്ലാത്ത സ്ഥലത്താണോ?'), ('V', 'V', 'നീതൂ, നിശ്ശബ്ദമായ അന്തരീക്ഷം ലഭിക്കുമോ?'), ('A', 'A', 'ബോട്ട് നിർത്തുന്ന സ്ഥലവും വഴിയും ഉടമയോട് ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ സന്ദേശമായി ചോദിക്കുന്നത് സഹായിക്കും.')],
 'ബോട്ട് നിർത്തുന്ന സ്ഥലം\nചോദിച്ചു അറിയൂ.', topics.CTAS['honey'][0], theme='new',
 cap_ml='രാത്രിയിൽ ബോട്ട് നിർത്തിയിടുന്ന സ്ഥലം പ്രധാനമാണ്. തിരക്കില്ലാത്ത ശാന്തമായ സ്ഥലമാണോ എന്ന് ചോദിക്കുക. ഹണിമൂൺ യാത്ര സംശയങ്ങൾ ചോദിക്കൂ?',
 cap_en='The night halting location of the boat is important. Ask if it is a quiet spot. Ask your honeymoon trip questions?',
 cap_mg='Rathriyil boat nirthiyidoonna sthalam pradhanamanu. Thirakkillatha santhamaya sthalamano enn chodikkuka. Honeymoon yathra samsayangal chodikkoo?')

