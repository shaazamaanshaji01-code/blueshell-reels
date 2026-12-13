# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld113', 'airport_arrival', 'A', 'hotellobby', 'കൊച്ചി എയർപോർട്ടിൽ നിന്നും\nആലപ്പുഴ എങ്ങനെ പോകാം?', [('A', 'wide', 'ജെയ്സൺ, എയർപോർട്ടിൽ ഇറങ്ങി നേരെ ബോട്ടിലേക്ക് പോകാൻ പറ്റുമോ?'), ('V', 'V', 'നീതൂ, എൺപത്തിയഞ്ച് കിലോമീറ്റർ ദൂരമുണ്ട്. റോഡ് യാത്രയ്ക്ക് സമയം എടുക്കും.'), ('A', 'A', 'അതുകൊണ്ട് ബോട്ട് ചെക്ക് ഇൻ സമയം വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കണം.'), ('V', 'wide', 'യാത്ര തുടങ്ങുന്ന സമയം അറിഞ്ഞാൽ മാത്രമേ പ്ലാനിംഗ് കറക്റ്റ് ആകൂ.')],
 'ചെക്ക് ഇൻ സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='കൊച്ചി എയർപോർട്ട് വഴി ആലപ്പുഴ ഹൗസ് ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ദൂരവും സമയവും മുൻകൂട്ടി അറിഞ്ഞില്ലെങ്കിൽ യാത്ര ബുദ്ധിമുട്ടിലാകും. പ്ലാൻ ചെയ്യുന്നതിന് മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. നിങ്ങൾ ആലപ്പുഴയിൽ എത്തുന്ന സമയം എങ്ങനെ ക്രമീകരിക്കണം?',
 cap_en='Planning an Alleppey houseboat trip from Kochi airport? Distance and travel time matter for your check-in. Have you checked the boarding time with your boat operator?',
 cap_mg='Kochi airport vazhi Alleppey houseboat yathra plan cheyyunnundo? Check-in samayam munnkootti chodichu ariyu. Ningal eppozhanu Alleppey ethuka?')

duo('pld114', 'train_arrival', 'A', 'railway', 'ഒരു ദിവസം മാത്രമുണ്ടെങ്കിൽ\nആലപ്പുഴ പ്ലാൻ എങ്ങനെ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ ഇറങ്ങി നേരെ ഹൗസ് ബോട്ടിലേക്ക് പോകാൻ സാധിക്കുമോ?'), ('V', 'V', 'ഷീബേ, പറ്റും, പക്ഷേ ലഗ്ഗേജ് വെക്കാനും മറ്റും സമയം വേണം.'), ('A', 'A', 'ചെക്ക് ഔട്ട് സമയവും റൂട്ടും ബോട്ട് ഉടമയോട് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'സമയം കുറവാണെങ്കിൽ പ്ലാൻ നേരത്തെ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.')],
 'സമയം ചോദിക്കൂ\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിൽ ഒരു ദിവസം മാത്രമാണോ ഉള്ളത്? ഹൗസ് ബോട്ട് സമയം കൃത്യമായി അറിഞ്ഞാൽ യാത്ര ലാഭിക്കാം. പ്ലാനിംഗിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഇവയാണ്. നിങ്ങളുടെ യാത്ര എത്ര ദിവസത്തേക്കാണ്?',
 cap_en='Only one day in Alleppey? Plan your houseboat hours carefully to make the most of it. Always get the schedule in writing. How many days is your trip?',
 cap_mg='Alleppey-il oru divasam mathrame ullu enkil houseboat samayam munnkootti ariyanam. Schedule chodichu manassilaakkoo. Ningalude yathra ethra divasathekkannu?')

duo('plt115', 'nri_family', 'B', 'veranda', '3 കാര്യം:\nബോട്ടിന് മുൻപേ പാക്ക് ചെയ്യാൻ', [('A', 'wide', 'ബാലാ, ഹൗസ് ബോട്ട് യാത്രയ്ക്ക് വരുമ്പോൾ എന്തൊക്കെ കൂടെ കരുതണം?'), ('V', 'V', 'ശാന്തേ, ഐഡി കാർഡ്, കൊതുക് നിരോധന ലേപനം, സൺസ്ക്രീൻ എന്നിവ മറക്കരുത്.'), ('A', 'A', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർക്കുള്ള ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'wide', 'ഈ ചെറിയ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര കൂടുതൽ സുഖകരമാകും.')],
 'പാക്കിംഗ് ലിസ്റ്റ്\nമറക്കാതെ കരുതൂ', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ് ബോട്ട് യാത്രയ്ക്ക് മുൻപ് പാക്ക് ചെയ്യേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. ഐഡി കാർഡും മറ്റും കയ്യിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. നിങ്ങളുടെ ബാഗിൽ ഇവയെല്ലാം ഉണ്ടോ?',
 cap_en="3 essential things to pack for your Alleppey boat house trip. Don't forget your ID and essentials for a smooth experience. Did you pack these?",
 cap_mg='Alleppey boat house yathraykku munpu pack cheyyenda 3 karyangal. ID card-um mattum marakkallu. Ningalude bag-il ithellam undo?')

duo('pld116', 'out_of_state', 'B', 'jetty', 'തമിഴ്നാട് കർണാടക യാത്രക്കാർ\nഇതറിയാതെ വരരുത്', [('A', 'wide', 'അജ്മലേ, മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് വരുമ്പോൾ ബോട്ട് സമയം എങ്ങനെ അറിയും?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിനും ഓരോ സമയമാണ്, അത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'ഭക്ഷണ മെനുവും ബെഡ്റൂം എണ്ണവും നേരത്തെ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'സ്ഥിരമായ ഒരു പ്ലാൻ എല്ലാ ബോട്ടിലും ഉണ്ടാകില്ലെന്ന് ഓർക്കുക.')],
 'പ്ലാൻ ചോദിക്കൂ\nയാത്ര തുടങ്ങൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='തമിഴ്നാട് അല്ലെങ്കിൽ കർണാടകയിൽ നിന്ന് ആലപ്പുഴയിലേക്ക് വരുന്നവരാണോ? ഹൗസ് ബോട്ട് സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കാറുണ്ടോ? നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Coming from Tamil Nadu or Karnataka? Houseboat timings and menus vary for each boat. Do you ask for the details in writing? Share this with your friends.',
 cap_mg='Tamil Nadu athavallu Karnataka-il ninnu Alleppey varunnavar ithu ariyanam. Houseboat details munnkootti chodichu ariyu. Ithu ningalude friends-inu ayachu kodukkoo.')

duo('pld118', 'nri_family', 'A', 'home', 'നാട്ടിൽ വരുമ്പോൾ\nആലപ്പുഴ പ്ലാൻ ചെയ്യണോ?', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ കുടുംബവുമായി ആലപ്പുഴ പോകാൻ എളുപ്പമാണോ?'), ('V', 'V', 'സ്നേഹേ, എയർപോർട്ടിൽ നിന്നും ആലപ്പുഴയിലേക്കുള്ള ദൂരം പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'ബോട്ടിലെ സൗകര്യങ്ങളെക്കുറിച്ച് വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'നേരത്തെ പ്ലാൻ ചെയ്താൽ അവസാന നിമിഷത്തെ ബുദ്ധിമുട്ട് ഒഴിവാക്കാം.')],
 'ഗൾഫിലുള്ള സഹോദരന്\nഇത് അയയ്ക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്നും നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴ ഹൗസ് ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യാറുണ്ടോ? കുടുംബത്തോടൊപ്പം വരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഇവയാണ്. പ്രവാസികളായ നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an Alleppey trip during your vacation from the Gulf? Here are some tips for a smooth family trip. Send this to your brother in the Gulf.',
 cap_mg='Gulf-il ninnu nattil varumbol Alleppey yathra plan cheyyunnundo? Family trip-inu munnkootti plan cheyyunathaanu nallathu. Ithu Gulf-il ulla suhruthinu ayachu kodukkoo.')
