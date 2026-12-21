# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd391', 'long_weekend', 'B', 'home', 'ക്രിസ്മസ് ന്യൂ ഇയർ പ്ലാൻ ഉണ്ടെങ്കിൽ \nഇതൊന്ന് കണ്ടു നോക്കൂ', [('A', 'wide', 'അരുണേ, ക്രിസ്മസ് സമയത്ത് ആലപ്പുഴയിൽ ഒരു ഹൗസ്ബോട്ട് കിട്ടാൻ പാടാണോ?'), ('V', 'V', 'സ്നേഹേ, ഡിസംബർ പകുതി കഴിഞ്ഞാൽ നല്ല തിരക്കായിരിക്കും, ഇപ്പോഴേ പ്ലാൻ ചെയ്യുന്നതാണ് നല്ലത്.'), ('A', 'A', 'അന്ന് എല്ലാ ബോട്ടും ഫുൾ ആകുമോ?'), ('V', 'wide', 'അതെ, മിക്കവാറും ബോട്ടുകൾ മാസങ്ങൾക്ക് മുൻപേ ആളുകൾ ബുക്ക് ചെയ്ത് തീർക്കാറുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് പോകുന്നതിന് മുൻപ് റൂട്ട്, സമയം എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, തിരക്ക് പേടിച്ച് നേരത്തെ തന്നെ ചോദിച്ചു നോക്കാം.')],
 'തിരക്ക് ഒഴിവാക്കാൻ \nനേരത്തെ ചോദിക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ക്രിസ്മസ് ന്യൂ ഇയർ സമയത്താണോ പ്ലാൻ ചെയ്യുന്നത്? തിരക്ക് കൂടാൻ സാധ്യതയുള്ളതിനാൽ നേരത്തെ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Planning an Alleppey houseboat trip for Christmas or New Year? It gets busy, so ask for details early. What are your travel dates?',
 cap_mg='Alleppey houseboat trip Christmas New Year samayathano plan cheyyunnath? Thirakku koodan sadhyathayullathinal nerathe karyangal chodichu manassilakkoo. Ningalude doubts enthokkeyannu?')

duo('snd392', 'festival_seeker', 'A', 'jetty', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട് യാത്രയിൽ \nറൂട്ട് മാറാൻ സാധ്യതയുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ഓണം സമയത്ത് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് എന്തെങ്കിലും മാറ്റം വരുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ചില ദിവസങ്ങളിൽ വള്ളംകളി ഉള്ളതിനാൽ സാധാരണ പോകുന്ന റൂട്ടുകളിൽ മാറ്റം വന്നേക്കാം.'), ('A', 'A', 'അത് മുൻകൂട്ടി അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് തന്നെ അന്നത്തെ റൂട്ട് എങ്ങനെയുണ്ടാകുമെന്ന് ചോദിക്കണം.'), ('V', 'V', 'ഓരോ ബോട്ടിനും ഓരോ രീതി ആയതുകൊണ്ട് അത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'എന്നാൽ പിന്നെ ആ കാര്യങ്ങൾ കൂടി ചോദിച്ചിട്ട് ബുക്ക് ചെയ്യാം.')],
 'യാത്രയ്ക്ക് മുൻപ് \nറൂട്ട് ചോദിക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ട്. ഓരോ ബോട്ടിന്റെയും സമയം ചോദിച്ചു ഉറപ്പാക്കുക. നിങ്ങൾ എപ്പോഴാണ് വരുന്നത്?',
 cap_en='Routes might change during the Onam season in Alleppey. Always ask about the specific route and timing before booking. When is your trip?',
 cap_mg='Onam seasonil Alleppey houseboat yathra pokumbol routes maran sadhyathayundu. Oro boatintteyum samayam chodichu urappakkuka. Ningal eppozhannu varunnath?')

duo('snd393', 'monsoon_lover', 'B', 'canal', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര \nപറ്റില്ലെന്ന് ആര് പറഞ്ഞു?', [('A', 'wide', 'സുനിലേ, മഴയുള്ളപ്പോൾ ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പോകാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും പോകാം, മഴ നനയാതെ കായൽ ഭംഗി കാണാൻ പ്രത്യേക രസമാണ്.'), ('A', 'A', 'പക്ഷേ കനത്ത മഴ പെയ്താൽ യാത്ര തടസ്സപ്പെടില്ലേ?'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഐഎംഡി വെബ്സൈറ്റിലെ കാലാവസ്ഥാ മുന്നറിയിപ്പ് നോക്കുന്നത് നന്നായിരിക്കും.'), ('V', 'V', 'ശക്തമായ കാറ്റോ മഴയോ ഉണ്ടെങ്കിൽ സുരക്ഷ കണക്കിലെടുത്ത് മാറ്റങ്ങൾ വന്നേക്കാം.'), ('A', 'wide', 'മഴ ആസ്വദിക്കാൻ പറ്റിയ സമയം ഏതാണെന്ന് നോക്കി വരാം.')],
 'മഴക്കാലം ആസ്വദിക്കാൻ \nകാലാവസ്ഥ നോക്കൂ', topics.CTAS['season'][1], theme='new',
 cap_ml='മഴക്കാലത്തെ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ഒരു പ്രത്യേക അനുഭവം തന്നെയാണ്. പോകുന്നതിന് മുൻപ് കാലാവസ്ഥാ റിപ്പോർട്ട് പരിശോധിക്കാൻ മറക്കരുത്. മഴ ഇഷ്ടമാണോ?',
 cap_en='Alleppey houseboats in the monsoon are beautiful. Check the IMD weather forecast before you head out. Do you love the rain?',
 cap_mg='Mazhakkalathe Alleppey houseboat yathra oru prathyeka anubhavam thanneyannu. Pokunnathinu munpu weather report parishodhikan marakkathirikkuka. Mazha ishtamano?')

duo('snd394', 'summer_holiday', 'A', 'office', 'ഗൾഫ് സ്കൂൾ അവധിക്ക് വരുമ്പോൾ \nആലപ്പുഴയിൽ വരുന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഗൾഫിലെ അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴയിൽ ഒരു ട്രിപ്പ് പോയാലോ?'), ('V', 'V', 'നേഹേ, നല്ല കാര്യമാണ്, പക്ഷേ ആ സമയത്ത് നല്ല ചൂടായിരിക്കാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അപ്പോൾ ബോട്ടിനുള്ളിൽ ഇരിക്കാൻ ബുദ്ധിമുട്ടാകില്ലേ?'), ('V', 'wide', 'അതുകൊണ്ട് എസി പ്രവർത്തിക്കുന്ന സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'പകൽ സമയത്ത് എസി വേണമെങ്കിൽ അത് നേരത്തെ തന്നെ പറയേണ്ടി വരും.'), ('A', 'wide', 'ശരിയാണ്, കുട്ടികൾ ഉള്ളതുകൊണ്ട് എസി സമയം ചോദിച്ചിട്ട് പ്ലാൻ ചെയ്യാം.')],
 'വേനൽക്കാലത്ത് എസി \nസമയം ചോദിക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഗൾഫ് സ്കൂൾ അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴ ഹൗസ്ബോട്ട് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ചൂട് കൂടുതലായതിനാൽ എസി സമയത്തെക്കുറിച്ച് ചോദിച്ചു മനസ്സിലാക്കുക. എപ്പോഴാണ് വരുന്നത്?',
 cap_en='Planning an Alleppey trip during Gulf school holidays? Make sure to ask about the AC timings due to the summer heat. When are you visiting?',
 cap_mg='Gulf school holidaykku nattil varumbol Alleppey houseboat plan cheyyunnundo? Choodu kooduthalayathinal AC samayathekkurichu chodichu manassilakkuka. Eppozhannu varunnath?')

duo('snt397', 'long_weekend', 'A', 'veranda', '3 കാര്യം: സീസണിൽ ആലപ്പുഴ \nയാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ബാലാ, അവധി ദിവസങ്ങളിൽ ആലപ്പുഴയിൽ വരുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, ആദ്യമായി, ബോട്ട് ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'അത് എല്ലാ ബോട്ടിലും ഒരേപോലെ ആയിരിക്കില്ലേ?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിനും അത് മാറും, അതുകൊണ്ട് വാട്സാപ്പിൽ മെസ്സേജ് വാങ്ങി വെക്കുക.'), ('V', 'V', 'രണ്ടാമത്, കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർക്കുള്ള ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'പിന്നെ മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഭക്ഷണത്തിന്റെ മെനു നേരത്തെ ചോദിക്കുക, തിരക്കുള്ളപ്പോൾ മാറ്റങ്ങൾ വന്നേക്കാം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര ഉഷാറാക്കാം.')],
 'വിവരങ്ങൾ ചോദിച്ചു \nഉറപ്പുവരുത്തൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ മറക്കരുത്. സമയം, സുരക്ഷ, ഭക്ഷണം എന്നിവ ചോദിച്ചു മനസ്സിലാക്കുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en="Don't forget these 3 things when planning an Alleppey houseboat trip during the peak season. Ask about timing, safety, and food. Comment for more info.",
 cap_mg='Season samayath Alleppey houseboat yathra plan cheyyumbol ee 3 karyangal marakkathirikkuka. Samayam, suraksha, bhakshanam enniva chodichu manassilakkuka. Kooduthal ariyan comment cheyyu.')

