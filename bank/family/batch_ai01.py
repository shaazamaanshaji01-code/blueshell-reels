# family: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd001', 'kids_small', 'A', 'houseboat', 'കുട്ടികളുമായി പോകുമ്പോൾ\nഇത് ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് പറ്റിയ ലൈഫ് ജാക്കറ്റ് ബോട്ടിൽ ഉണ്ടാകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ വലിപ്പത്തിലുമുള്ള ജാക്കറ്റുകൾ മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കണം.'), ('A', 'A', 'അപ്പർ ഡെക്കിലും വശങ്ങളിലും കുട്ടികളെ എപ്പോഴും ശ്രദ്ധിക്കുകയും വേണം.'), ('V', 'wide', 'സുരക്ഷിതമായ യാത്രയ്ക്ക് വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങുക.')],
 'കുട്ടികളുടെ സുരക്ഷ\nആദ്യം ഉറപ്പാക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ചെറിയ വലിപ്പത്തിലുള്ള ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. ഡെക്കിലും വശങ്ങളിലും കുട്ടികളെ എപ്പോഴും ശ്രദ്ധിക്കണം. യാത്രയ്ക്ക് മുൻപ് ഇവയെല്ലാം ബോട്ട് ഉടമയോട് വാട്സാപ്പിൽ ചോദിച്ച് മനസ്സിലാക്കുക. കുട്ടികളുമായി യാത്ര പോകുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning a houseboat trip with kids, make sure small-sized life jackets are available. Always supervise children near the edges and upper deck. Confirm all safety details on WhatsApp before booking. Send this to someone traveling with kids.',
 cap_mg='Kuttikalumayi houseboat trip plan cheyyumpol cheriya size life jackets undennu urappakkuka. Deckilum vasangalilum kuttikale eppozhum shraddhikkanam. Yaathraykku munpu ivayellam WhatsAppil chodichu manassilaakkuka. Kuttikalumayi yaathra pokunnavarkku ithu ayachu kodukkoo.')

duo('fmd003', 'non_swimmers', 'B', 'canal', 'ഈന്തൽ അറിയാത്തവർ\nഇത് നിർബന്ധമായും അറിയണം', [('A', 'wide', 'സുനിലേ, നീന്തൽ അറിയാത്തവർ ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ പേടിക്കണോ?'), ('V', 'V', 'പ്രിയേ, തുറസ്സായ ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് നിർബന്ധമായും ധരിക്കണം.'), ('A', 'A', 'എല്ലാവർക്കും അനുയോജ്യമായ ജാക്കറ്റുകൾ ബോട്ടിൽ ലഭ്യമാണെന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കാൻ ബോട്ട് ഉടമയോട് കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'ലൈഫ് ജാക്കറ്റ് ധരിക്കൂ\nസുരക്ഷിതമായി ആസ്വദിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='നീന്തൽ അറിയാത്തവർ തുറസ്സായ ഡെക്കിൽ ഇറങ്ങുമ്പോൾ എപ്പോഴും ലൈഫ് ജാക്കറ്റ് ധരിക്കാൻ ശ്രദ്ധിക്കുക. എല്ലാവർക്കും യോജിച്ച ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കണം. യാത്രയ്ക്ക് മുൻപ് വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിക്കുക. സുരക്ഷിത യാത്രയെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Non-swimmers should always wear a life jacket when on open decks. Ensure that suitable jackets are available for everyone on board. Always clarify these safety measures on WhatsApp before your trip. Want to know more about backwater safety?',
 cap_mg='Neenthal ariyaathavar thurassaya deckil irangumpol eppozhum life jacket dharikkaan shraddhikkuka. Ellavarkkum yojicha jackets boatil undennu urappakkanam. Yaathraykku munpu vivarangal WhatsAppil chodikkuka. Surakshitha yaathrayeki kurichu kooduthal ariyanamo?')

duo('fmd004', 'joint_family', 'B', 'veranda', 'വലിയ കുടുംബമാണോ?\nഇവ വ്യക്തമായി ചോദിക്കൂ', [('A', 'wide', 'ബാലാ, എല്ലാവർക്കും ഒന്നിച്ച് താമസിക്കാൻ മുറികളും സ്ഥലവും കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, മുറികളുടെ എണ്ണവും ആൾക്കാരുടെ പരിധിയും ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'എസി സമയം, ഭക്ഷണരീതി, സമയം എന്നിവ മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി യാത്ര പ്ലാൻ ചെയ്യൂ.')],
 'നിബന്ധനകൾ മുൻകൂട്ടി\nഎഴുതി വാങ്ങാം', topics.CTAS['family'][0], theme='faq',
 cap_ml='വലിയ കുടുംബത്തോടൊപ്പം പോകുമ്പോൾ ബോട്ടിലെ മുറികളുടെ എണ്ണവും ആളുകളുടെ പരിധിയും ചോദിക്കണം. റൂട്ട്, എസി സമയം, ഭക്ഷണ ക്രമം എന്നിവ ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങുക. കുടുംബവുമൊത്ത് ആലപ്പുഴയിലേക്ക് വരുന്നുണ്ടോ?',
 cap_en='When traveling with a large family, check the number of bedrooms and guest limits. Routes, AC timings, and menus vary by boat and day. Get all details confirmed on WhatsApp. Are you coming to Alleppey with family?',
 cap_mg='Valiya kudumbathodoppam pokumpol boatile murikalude ennavum aalkkalude paridhiyum chodikkanam. Route, AC samayam, bhakshana kramam enniva oro boatinum vyathyasappadam. Vivarangal WhatsAppil vaanguka. Kudumbavumotthu Alappuzhayilekku varunundho?')

duo('fmd005', 'first_family_trip', 'B', 'home', 'ആദ്യമായി ഹൗസ്ബോട്ടിൽ\nകയറും മുൻപ് ഇത് അറിയൂ', [('A', 'wide', 'അരുണേ, ആദ്യ യാത്രയിൽ എന്തൊക്കെ കാര്യങ്ങളാണ് ചോദിച്ചറിയേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, ചെക്ക് ഇൻ സമയം, ക്രൂയിസിംഗ് സമയം, റൂട്ട് എന്നിവ വ്യക്തമാക്കണം.'), ('A', 'A', 'ഓരോ ദിവസവും ബോട്ടിന്റെ സേവനങ്ങൾ വ്യത്യാസപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'എല്ലാ നിബന്ധനകളും വാട്സാപ്പിൽ മെസ്സേജായി വാങ്ങുന്നത് നന്നായിരിക്കും.')],
 'സംശയങ്ങൾ ചോദിക്കൂ\nവ്യക്തത വരുത്തൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുന്നവർ സമയം, റൂട്ട്, ഭക്ഷണക്രമം എന്നിവ മുൻകൂട്ടി ചോദിക്കണം. വാഗ്ദാനങ്ങൾ വാട്സാപ്പിൽ മെസ്സേജായി സൂക്ഷിക്കുന്നത് യാത്ര സുഗമമാക്കും. സംശയങ്ങൾ നേരത്തെ തീർക്കുക. നിങ്ങളുടെ ആദ്യത്തെ ഹൗസ്ബോട്ട് യാത്രയാണോ ഇത്?',
 cap_en='First-time houseboat travelers should clarify check-in times, routes, and menus in advance. Getting details in writing via WhatsApp helps avoid confusion. Clear your doubts early. Is this your first houseboat trip?',
 cap_mg='Aadhyamaayi houseboat yaathra cheyyunnavar samayam, route, bhakshanakramam enniva munkootti chodikkanam. Vaagthaanangal WhatsAppil messageayi sookshikkunnathu yaathra sugamamaakkum. Samsayangal neraththe theerkkuka. Ningalude aadhyathe houseboat yaathrayano ithu?')

duo('fmd006', 'elders_trip', 'B', 'balcony', 'കുടുംബ യാത്രയിലെ\nവലിയ അമളി ഒഴിവാക്കാം', [('A', 'wide', 'വിവേക്, നേരത്തെ ചോദിക്കാതെ ബോട്ട് ബുക്ക് ചെയ്താൽ എന്താണ് പ്രശ്നം?'), ('V', 'V', 'അമ്മൂ, സമയം, റൂട്ട്, എസി ലഭ്യത എന്നിവ ഓരോ ബോട്ടിനും വേറെയായിരിക്കും.'), ('A', 'A', 'മുതിർന്നവർക്കും കുട്ടികൾക്കും വേണ്ട സൗകര്യങ്ങൾ മുൻകൂട്ടി പറയാം.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വാട്സാപ്പിൽ ഉറപ്പാക്കിയാൽ യാത്ര സന്തോഷകരമാകും.')],
 'ചോദിച്ച് മനസ്സിലാക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ സമയവും റൂട്ടും മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കാൻ മറക്കരുത്. മുതിർന്നവരുടെ സൗകര്യങ്ങളും കുട്ടികളുടെ സുരക്ഷയും പ്രധാനം തന്നെ. വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങുക. ബാക്ക്\u200cവാട്ടർ യാത്രകൾക്കായി പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Never miss asking about cruising hours, routes, and facilities before booking a houseboat. Prioritize elder convenience and child safety. Confirm everything over WhatsApp. Planning a backwater trip soon?',
 cap_mg='Houseboat yaathrayil samayavum routum munkootti chodichu urappakkaan marakkaruthu. Muthirnavarude soukaryangalum kuttikalude surakshayum pradhanampolthanne. Vivarangal WhatsAppil vaanguka. Backwater yaathrakalkkaayi plan cheyyunundho?')

duo('fmt007', 'kids_small', 'B', 'homestay', '3 കാര്യം:\nകുടുംബ യാത്രയിൽ ശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'ജോമോനേ, കുടുംബവുമായി പോകുമ്പോൾ ഏറ്റവും പ്രധാനം എന്തൊക്കെയാണ്?'), ('V', 'V', 'ടീനേ, കുട്ടികളുടെ സുരക്ഷയ്ക്ക് അനുയോജ്യമായ ലൈഫ് ജാക്കറ്റ് ചോദിക്കുക.'), ('A', 'A', 'മുതിർന്നവർക്ക് കയറാനുള്ള എളുപ്പവും ടോയ്\u200cലറ്റ് സൗകര്യവും ഉറപ്പാക്കുക.'), ('V', 'wide', 'സമയം, റൂട്ട്, ഭക്ഷണം എന്നിവ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സുരക്ഷിത യാത്രയ്ക്ക്\nഇത് ഓർത്തുവെക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുടുംബവുമൊത്ത് ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ 3 കാര്യങ്ങൾ ഓർക്കുക: കുട്ടികളുടെ ലൈഫ് ജാക്കറ്റ്, മുതിർന്നവരുടെ കയറാനുള്ള സൗകര്യം, കൃത്യമായ സമയവും വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങൽ. മികച്ച ഓർമ്മകൾക്കായി വ്യക്തതയോടെ യാത്ര തിരിക്കുക. ബാക്ക്\u200cവാട്ടർ സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='3 key things for a family boat trip: small-sized life jackets for kids, convenient boarding for elders, and confirming timings/routes via WhatsApp. Travel with complete clarity. Got any backwater questions?',
 cap_mg='Kudumbavumotthu boat yaathra cheyyumpol 3 kaaryangal orkkuka: kuttikalude life jacket, muthirnavarude kayaraanulla soukaryam, krithyamaya samayavum vivarangalum WhatsAppil vaangal. Mikacha ormakalkkayi vyakthathayode yaathra thirikkuka. Backwater samsayangal undho?')

