# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd342', 'winter_visitor', 'A', 'home', 'ഡിസംബർ യാത്ര പ്ലാൻ ഉണ്ടോ? \nഇപ്പോഴേ ബുക്ക് ചെയ്തില്ലെങ്കിൽ പെടും!', [('A', 'wide', 'അരുണേ, ക്രിസ്മസ് സമയത്ത് ആലപ്പുഴയിൽ ഒരു ഹൗസ്ബോട്ട് കിട്ടാൻ പാടാണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ആ സമയത്ത് തിരക്ക് കൂടുതലായതുകൊണ്ട് ബോട്ട് നേരത്തെ ബുക്ക് ചെയ്യണം.'), ('A', 'A', 'ഇപ്പോഴേ ബുക്ക് ചെയ്യണോ? അന്ന് നോക്കിയാൽ പോരേ?'), ('V', 'wide', 'അന്നേരം നോക്കിയാൽ ഇഷ്ടപ്പെട്ട ബോട്ട് കിട്ടില്ല, ഉള്ളതിന് ഡിമാൻഡും കൂടും.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയവും റൂട്ടും ബോട്ട് അനുസരിച്ച് മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'എങ്കിൽ എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചിട്ട് ഉറപ്പിക്കാം.')],
 'നേരത്തെ പ്ലാൻ ചെയ്യൂ \nയാത്ര ഉഷാറാക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഡിസംബർ മാസത്തിൽ ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? തിരക്കുള്ള സമയമായതുകൊണ്ട് നേരത്തെ ബുക്ക് ചെയ്യുന്നതാണ് നല്ലത്. റൂട്ടും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning a houseboat trip in Alleppey this December? It is the peak season, so booking early is essential. Make sure to confirm the route and timings in writing. Comment below for more info.',
 cap_mg='December-il Alleppey houseboat trip plan undo? Peak season aaya karendu munkootti book cheyyunnathaanu nallathu. Route-um timing-um vaakkil othungathe ezhuthi vaangu. Kooduthal ariyan comment cheyyu.')

duo('snd343', 'monsoon_lover', 'A', 'veranda', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് പോകാൻ \nപേടിയാണോ? ഇത് കേൾക്കൂ', [('A', 'wide', 'ബാലാ, മഴ പെയ്യുമ്പോൾ ഹൗസ്ബോട്ട് യാത്ര സുരക്ഷിതമാണോ എന്ന് ഒരു പേടി.'), ('V', 'V', 'ശാന്തേ, പേടിക്കേണ്ട, മഴ ആസ്വദിക്കാൻ പറ്റിയ സമയമാണ് ഇത്.'), ('A', 'A', 'പക്ഷേ കാറ്റും മഴയും വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഐ എം ഡി വെബ്സൈറ്റിലെ കാലാവസ്ഥാ മുന്നറിയിപ്പ് നോക്കണം.'), ('V', 'V', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ ബോട്ടിന്റെ വശങ്ങളിൽ പോകാതെ ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് കൂടി ചോദിക്കാം.')],
 'കാലാവസ്ഥ നോക്കി \nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='new',
 cap_ml='മഴക്കാലത്തെ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. യാത്രയ്ക്ക് മുൻപ് കാലാവസ്ഥാ റിപ്പോർട്ട് പരിശോധിക്കുന്നത് നന്നായിരിക്കും. സുരക്ഷാ കാര്യങ്ങളിൽ വിട്ടുവീഴ്ച വേണ്ട. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Confused about houseboat trips during the monsoon? Check the IMD weather forecast before you head out. Safety is priority, so always check for life jackets. Share your monsoon travel experience.',
 cap_mg='Mazhakkalathu houseboat yathra pokaamo? Yathra thudangum munpu weather report check cheyyunnathu nallathaanu. Safety karyangalil shradha venam. Ningalkku enthanu thonunnathu?')

duo('snd344', 'festival_seeker', 'A', 'jetty', 'വള്ളംകളി കാണാൻ പോകുന്നുണ്ടോ? \nഈ തീയതി മറക്കരുത്', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ എപ്പോഴാണ് പോകേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ ആഗസ്റ്റ് മാസത്തിലെ രണ്ടാം ശനിയാഴ്ചയാണ് വള്ളംകളി നടക്കുന്നത്.'), ('A', 'A', 'എല്ലാ വർഷവും ആ ദിവസം തന്നെയാണോ?'), ('V', 'wide', 'അല്ല, തീയതി മാറാൻ സാധ്യതയുണ്ട്. അതുകൊണ്ട് ഔദ്യോഗിക അറിയിപ്പ് നോക്കണം.'), ('V', 'V', 'ആ ദിവസം ചില ബോട്ടുകളുടെ റൂട്ടിലും സമയത്തിലും മാറ്റം വരാം.'), ('A', 'wide', 'അതുകൊണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ റൂട്ട് ചോദിച്ചു ഉറപ്പിക്കണം അല്ലേ?')],
 'തീയതി ഉറപ്പാക്കി \nയാത്ര തുടങ്ങൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നവർ ശ്രദ്ധിക്കുക. തീയതിയിൽ മാറ്റം വരാൻ സാധ്യതയുള്ളതിനാൽ കൃത്യമായി അറിഞ്ഞ ശേഷം മാത്രം യാത്ര പ്ലാൻ ചെയ്യുക. ഹൗസ്ബോട്ട് റൂട്ടുകൾ അന്നേ ദിവസം മാറിയേക്കാം. സംശയമുണ്ടോ?',
 cap_en='Going for the Nehru Trophy boat race? The date can change, so always check the official announcement before booking. Boat routes might be different on race day. Have questions?',
 cap_mg='Nehru Trophy vallamkali kaanan pokunnundo? Date maaran saadhyatha ullathukondu urappu varuthi mathram plan cheyyuka. Boat route-um aa divasam maariyaekkaam. Ariyenda karyangal comment cheyyu.')

duo('snd345', 'summer_holiday', 'B', 'balcony', 'ഏപ്രിൽ-മെയ് മാസമാണോ നല്ലത്? \nഇതറിഞ്ഞിട്ട് തീരുമാനിക്കൂ', [('A', 'wide', 'വിവേക്, കുട്ടികളുടെ അവധിക്ക് ആലപ്പുഴയിൽ പോകാൻ ഏത് മാസമാണ് നല്ലത്?'), ('V', 'V', 'അമ്മൂ, ഏപ്രിൽ, മെയ് മാസങ്ങളിൽ ചൂട് കൂടുതലായിരിക്കും, അതാണ് ശ്രദ്ധിക്കേണ്ടത്.'), ('A', 'A', 'അപ്പോൾ ഹൗസ്ബോട്ടിൽ എസി കിട്ടുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും എസി പ്രവർത്തിക്കുന്ന സമയം വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('V', 'V', 'എത്ര മണിക്കൂർ എസി കിട്ടുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അത് ശരിയാണ്, കുട്ടികൾ ഉള്ളതുകൊണ്ട് അത് പ്രധാനമാണ്.')],
 'എസി സമയം \nനേരത്തെ ചോദിക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='വേനൽക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ചൂട് ഒരു പ്രശ്നമായേക്കാം. എസി എത്ര സമയം ലഭ്യമാകുമെന്ന് ബുക്കിംഗിന് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങാൻ ശ്രദ്ധിക്കുമല്ലോ. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning a summer trip to Alleppey? Since it’s hot, confirm the AC timings with the boat operator before booking. Get these details in writing over WhatsApp. Ask your doubts in comments.',
 cap_mg='Summer season-il Alleppey houseboat trip pokunnundo? Choodu kooduthal aaya karendu AC timing-ne kurichu vyakthamayi chodichu manassilaakkuka. WhatsApp-il message aayi ezhuthi vaangu. Kooduthal ariyan comment cheyyu.')

duo('snd346', 'long_weekend', 'B', 'office', 'ലോങ് വീക്കെൻഡ് യാത്രയാണോ? \nഈ അബദ്ധം കാട്ടല്ലേ!', [('A', 'wide', 'രാഹുലേ, അടുത്ത ആഴ്ച ലോങ് വീക്കെൻഡ് ആണ്, അന്ന് ആലപ്പുഴ പോയാലോ?'), ('V', 'V', 'നേഹേ, നല്ലതാണ്, പക്ഷേ തിരക്ക് കാരണം റൂട്ട് മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'തിരക്ക് വന്നാൽ റൂട്ട് മാറുമോ?'), ('V', 'wide', 'അതെ, കനാൽ വഴിയുള്ള യാത്രയ്ക്ക് പകരം വലിയ കായലിലേക്ക് മാറ്റിയേക്കാം.'), ('V', 'V', 'അതുകൊണ്ട് ഏത് റൂട്ടിലൂടെയാണ് കൊണ്ടുപോകുന്നത് എന്ന് ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ഇപ്പോഴേ വിളിച്ച് റൂട്ട് ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'യാത്രയ്ക്ക് മുൻപ് \nറൂട്ട് ഉറപ്പിക്കൂ', topics.CTAS['season'][1], theme='crm',
 cap_ml='അവധി ദിവസങ്ങളിൽ ആലപ്പുഴയിൽ വലിയ തിരക്കായിരിക്കും. ഇത് ഹൗസ്ബോട്ട് റൂട്ടുകളെ ബാധിച്ചേക്കാം. യാത്രയ്ക്ക് മുൻപ് ഏത് വഴിയിലൂടെയാണ് ബോട്ട് പോകുന്നതെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='Long weekends mean heavy crowds in Alleppey. This might lead to changes in the planned houseboat routes. Always confirm the route with the operator beforehand. Share this with your travel buddies.',
 cap_mg='Long weekend Alleppey trip pokunnundo? Thiraaku kaaranam houseboat route-il maatam vannaeakkam. Munkootti chodichu manassilaakkunnathaanu nallathu. Ningalude abhiprayam parayu.')

duo('snd347', 'summer_holiday', 'A', 'railway', 'ഗൾഫ് അവധിക്ക് വരുമ്പോൾ \nആലപ്പുഴ പോകാൻ ഏത് മാസം?', [('A', 'wide', 'ദിനേശേ, ഗൾഫിൽ അവധി കിട്ടുമ്പോൾ നാട്ടിൽ വന്ന് ആലപ്പുഴ പോകാൻ ഏത് മാസമാണ് നല്ലത്?'), ('V', 'V', 'ഷീബേ, ഓരോ മാസത്തിനും ഓരോ പ്രത്യേകതയുണ്ട്, നിങ്ങളുടെ താല്പര്യം നോക്കണം.'), ('A', 'A', 'പച്ചപ്പും മഴയും കാണാനാണെങ്കിൽ ഏതാണ് നല്ലത്?'), ('V', 'wide', 'ജൂൺ മുതൽ സെപ്റ്റംബർ വരെയാണ് മഴക്കാലം, പച്ചപ്പ് കാണാൻ നല്ല സമയമാണ്.'), ('V', 'V', 'തിരക്ക് കുറഞ്ഞ സമയം വേണമെങ്കിൽ ഏപ്രിൽ, മെയ് മാസങ്ങൾ നോക്കാം.'), ('A', 'wide', 'ഇത് കേൾക്കാൻ കാത്തിരുന്ന ഗൾഫിലുള്ള എന്റെ സുഹൃത്തിന് ഇതയച്ചു കൊടുക്കാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന് \nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്നും അവധിക്ക് വരുന്നവർക്ക് ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യാൻ ഈ വിവരങ്ങൾ സഹായിക്കും. ഓരോ സീസണിലെയും മാറ്റങ്ങൾ അറിഞ്ഞു വേണം യാത്ര തീരുമാനിക്കാൻ. ഗൾഫിലുള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Coming home on vacation from the Gulf? Here is a guide to choosing the best time for your Alleppey houseboat trip. Send this to a friend in the Gulf planning a visit.',
 cap_mg='Gulf-il ninnu vacation-nu varunnavar Alleppey trip engane plan cheyyanam? Oro season-um oro reethiyilaanu. Gulf-il ulla ninnude friend-inu ithu ayachu kodukku.')

duo('snt348', 'festival_seeker', 'B', 'canal', '3 കാര്യം: ഓണം സീസണിൽ \nഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ', [('A', 'wide', 'സുനിലേ, ഓണം അവധിക്ക് ഹൗസ്ബോട്ട് എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'പ്രിയേ, ആദ്യമായി, ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയം നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'സമയത്തിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'തിരക്ക് കാരണം ചിലപ്പോൾ മാറ്റം വരാം, അത് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക.'), ('V', 'V', 'രണ്ടാമതായി, എത്ര പേർക്ക് കയറാം എന്ന ലിമിറ്റ് കൃത്യമായി അറിയണം.'), ('A', 'wide', 'ശരിയാണ്, മൂന്നാമതായി സുരക്ഷയും ലൈഫ് ജാക്കറ്റും ശ്രദ്ധിക്കാം.')],
 'തിരക്കുള്ളപ്പോൾ \nശ്രദ്ധയോടെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴയിൽ നല്ല തിരക്കായിരിക്കും. ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ സമയം, അതിഥികളുടെ എണ്ണം, സുരക്ഷാ ക്രമീകരണങ്ങൾ എന്നിവ പ്രത്യേകം ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Onam season is busy in Alleppey. When booking a houseboat, pay attention to timings, guest limits, and safety measures. Get all details confirmed on WhatsApp. Comment for more tips.',
 cap_mg='Onam season-il houseboat book cheyyumpol ee 3 karyangal shradhikku. Timing, guest limits, safety enniva urappu varuthuka. Kooduthal ariyan comment cheyyu.')

