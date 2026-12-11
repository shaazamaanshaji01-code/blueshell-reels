# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd066', 'big_gang', 'B', 'houseboat', 'വലിയ സംഘം വരുമ്പോൾ\nബോട്ട് മാറിപ്പോകാമോ?\nആദ്യം ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, വലിയ സംഘങ്ങൾ വരുമ്പോൾ സംശയങ്ങൾ ഏറെയാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ആളുകൾ കൂടിയാൽ എന്ത് ചെയ്യണം?'), ('A', 'A', 'ബോട്ടുകളുടെ ശേഷി ഓരോന്നിലും വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആളെണ്ണം കൃത്യമായി ചോദിച്ചുറപ്പിക്കുക.')],
 'സംശയങ്ങൾ തീർക്കുക\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ സംഘമായി യാത്ര പോകുമ്പോൾ ആളുകളുടെ എണ്ണം ബോട്ടിന്റെ ശേഷിയുമായി ഒത്തുപോകുന്നുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക. ഇത് സംബന്ധിച്ച് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങളുടെ കൂട്ടത്തിൽ ഇതുപോലെ യാത്ര ചെയ്യുന്നവർക്ക് ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='When planning a trip for a large group, check passenger capacity limits in advance. Always confirm details directly with operators before finalizing. Share this useful information with your travel group.',
 cap_mg='Valiya sangamayi yathra pokumbol aalukalude ennam boatinte seshiyumayi othupokunundo ennu urappu varuthuka. Ithu sambandhichu munkooti chodichu manassilakkuka. Ningalude koottathil ithupole yathra cheyyunnavarkku ee vivaram പങ്കുവെക്കൂ.')

duo('grd067', 'college_friends', 'B', 'houseboat', 'കോളജ് കൂട്ടുകാർ ഒന്നിക്കുമ്പോൾ\nറൂം തികയാതെ വരുമോ?\nഅറിയാൻ നോക്കൂ', [('A', 'wide', 'ബൈജൂ, പഴയ കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ ആവേശം കൂടും.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ റൂമുകളുടെ എണ്ണം തികയുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും ബെഡ്\u200cറൂം പരിധി വ്യത്യാസപ്പെടും.'), ('V', 'wide', 'ആവശ്യമായ വിവരങ്ങൾ എഴുതി വാങ്ങുക.')],
 'കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ\nഎല്ലാം മുൻകൂട്ടി അറിയുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='കോളജ് കൂട്ടുകാർ ഒന്നിച്ചു യാത്ര പോകുമ്പോൾ ബെഡ്\u200cറൂമുകളുടെ എണ്ണം വളരെ പ്രധാനപ്പെട്ട കാര്യമാണ്. ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യാസങ്ങൾ ഉണ്ടാകാം. ഇത് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.',
 cap_en='When college friends travel together, the number of bedrooms is an important factor to check. Room counts vary by boat. Always get the confirmation in writing.',
 cap_mg='College koottukar onnichu yathra pokumbol bedroomukalude ennam valiya pradhana petta karyamanu. Oru boatilum ithil vyathyasangal undakam. Ithu WhatsAppil chodichu urappikkuka.')

duo('grd068', 'office_friends', 'A', 'houseboat', 'ഓഫീസ് കൂട്ടായ്മയിൽ\nപാട്ട് വെക്കാൻ പറ്റുമോ?\nനിയമങ്ങൾ അറിയൂ', [('A', 'wide', 'ബൈജൂ, സഹപ്രവർത്തകർ ഒത്തുകൂടുമ്പോൾ സംഗീതം ഉണ്ടാകും.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ ഇതിന് അനുവാദമുണ്ടോ?'), ('A', 'A', 'പാട്ട് വെക്കുന്നതിൽ ഓരോ ബോട്ടിലും നിയമങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'ഇക്കാര്യം യാത്രയ്ക്ക് മുൻപ് ചോദിക്കുക.')],
 'സംഗീത നിയമങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് കൂട്ടായ്മകളിൽ സംഗീതം ആസ്വദിക്കാൻ ആഗ്രഹിക്കുന്നവർ ഇക്കാര്യം മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമായിരിക്കും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Office groups wanting to play music should check rules beforehand. Guidelines differ across boats. Send this information to your colleagues.',
 cap_mg='Office koottaymakalil sangeetham asvadikkan agrahikkunn avar ikkaryam munkooti chodikkanam. Oru boatinteyum niyamangal vyathyasamayirikkum. Ee vivaram koottukarkku ayachukodukku.')

duo('grt069', 'girls_trip', 'B', 'houseboat', '3 കാര്യം:\nപെൺകുട്ടികളുടെ യാത്രയിൽ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ബൈജൂ, സുഹൃത്തുക്കൾ ഒന്നിച്ച് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'ലക്ഷ്മീ, ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെ?'), ('A', 'A', 'ആളുകളുടെ എണ്ണവും റൂം സൗകര്യങ്ങളും ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'സുരക്ഷിത യാത്രയ്ക്കായി\nവിവരങ്ങൾ ചോദിച്ചറിയുക', topics.CTAS['group'][0], theme='tip',
 cap_ml='പെൺകുട്ടികളുടെ യാത്രകളിൽ സുരക്ഷയും സൗകര്യങ്ങളും മുൻകൂട്ടി ഉറപ്പാക്കുന്നത് നല്ലതാണ്. ആളെണ്ണവും മറ്റ് ആവശ്യങ്ങളും കൃത്യമായി ചോദിക്കുക. ഈ ടിപ്പുകൾ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="For girls' trips, confirming safety and facilities in advance is always helpful. Ask clearly about guest limits and room counts. Share these tips with your friends.",
 cap_mg='Penkuttikalude yathrakalil surakshayum soukaryangalum munkooti urappakkunnathu nallathanu. Aalennavum matte avasyangalum krithyamayi chodikkuka. Ee tipukal suhruthukarkku ayachu kodukku.')

duo('grd070', 'bachelor_trip', 'B', 'houseboat', 'യാത്രയ്ക്കിടയിൽ ആളുകൾ\nകൂടിയാൽ എന്ത് ചെയ്യും?\nതീരുമാനമറിയൂ', [('A', 'wide', 'ബൈജൂ, യാത്രയുടെ അവസാന നിമിഷം ആരെങ്കിലും കൂടിയാലോ?'), ('V', 'V', 'ലക്ഷ്മീ, ബെഡ്\u200cറൂം ക്രമീകരണം മാറേണ്ടി വരുമോ?'), ('A', 'A', 'ആളുകളുടെ എണ്ണം മാറുമ്പോൾ ബോട്ടുകൾ മാറേണ്ടി വരാം.'), ('V', 'wide', 'ഈ വ്യവസ്ഥകൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ആളെണ്ണം മാറുമ്പോൾ\nവ്യവസ്ഥകൾ അറിയുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='യാത്രയ്ക്കിടയിൽ ആളുകളുടെ എണ്ണത്തിൽ മാറ്റം വന്നാൽ എന്താണ് സംഭവിക്കുക എന്ന് ചോദിച്ചറിയുക. ഓരോ ബോട്ടിനും അതിന്റേതായ നിയമങ്ങൾ ഉണ്ടായിരിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Find out what happens if the group size changes during the trip. Policies vary depending on the boat. Share this important detail with others.',
 cap_mg='Yathraykkiidayil aalukalude ennathil mattam vannal enthanu sambhavikkuka ennu chodichariyuka. Oru boatinteyum athinteyaya niyamangal undayirikkum. Ee vivaram mattullavarilekkum ettikku.')

duo('grd071', 'big_gang', 'A', 'houseboat', 'വലിയ സംഘത്തിന്\nരണ്ട് ബോട്ട് വേണോ?\nഅറിയേണ്ടത്', [('A', 'wide', 'ബൈജൂ, വലിയ ഗ്രൂപ്പുകൾ ഒരുമിച്ച് യാത്ര പോകുമ്പോൾ.'), ('V', 'V', 'ലക്ഷ്മീ, ഒരു ബോട്ട് മാത്രം ധാരാളമാകുമോ?'), ('A', 'A', 'ആളുകളുടെ എണ്ണം കൂടുമ്പോൾ രണ്ട് ബോട്ടുകൾ വേണ്ടി വരാം.'), ('V', 'wide', 'ഇക്കാര്യം ഓപ്പറേറ്ററോട് ചോദിച്ചു ഉറപ്പിക്കുക.')],
 'വലിയ സംഘങ്ങൾക്ക്\nചോദ്യം ചെയ്യാം', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ സംഘമായി യാത്ര പോകുമ്പോൾ എത്ര ബോട്ടുകൾ ആവശ്യമാണെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഇത് ഓരോ ദിവസത്തെയും സാഹചര്യത്തിന് അനുസരിച്ച് മാറും. ഈ വിവരം ഗ്രൂപ്പിൽ ഷെയർ ചെയ്യൂ.',
 cap_en='When traveling with a large group, check how many boats are needed. This varies based on daily availability and group size. Share this with your group.',
 cap_mg='Valiya sangamayi yathra pokumbol ethra boatukal avasyamanennu munkooti chodichariyuka. Ithu oru divasathenteyum സാഹചര്യത്തിന് അനുസരിച്ച് maarum. Ee vivaram grouppil share cheyoo.')

