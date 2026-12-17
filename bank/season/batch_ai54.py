# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd262', 'monsoon_lover', 'A', 'veranda', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ\nചെയ്യുന്നവർ അറിയാൻ', [('A', 'wide', 'ബാലാ, മഴ സമയത്ത് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് കിട്ടുമോ അതോ സർവീസ് കാണില്ലേ?'), ('V', 'V', 'ശാന്തേ, മഴയാണെങ്കിലും ഹൗസ്ബോട്ട് സർവീസ് ഉണ്ടാകാറുണ്ട് പക്ഷെ കാലാവസ്ഥ നോക്കണം.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് മഴ പെയ്യുമോ എന്ന് എങ്ങനെ ഉറപ്പിക്കാൻ പറ്റും?'), ('V', 'wide', 'ഐഎംഡി വെബ്സൈറ്റിൽ നോക്കിയാൽ മഴയുടെ കൃത്യമായ വിവരം അറിയാൻ പറ്റും.'), ('V', 'V', 'മഴ കൂടുമ്പോൾ റൂട്ടിലോ സമയത്തിലോ മാറ്റം വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ശരിയാണ് എന്നാ ഐഎംഡി സൈറ്റ് നോക്കിയിട്ട് പ്ലാൻ ചെയ്യാം.')],
 'കാലാവസ്ഥ നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ഐഎംഡി വെബ്സൈറ്റ് നോക്കി കാലാവസ്ഥ ഉറപ്പാക്കിയ ശേഷം മാത്രം യാത്ര പ്ലാൻ ചെയ്യൂ. റൂട്ടിലും സമയത്തിലും മാറ്റം വരാൻ സാധ്യതയുണ്ട്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a houseboat trip during monsoon? Check the IMD website for weather updates before you start. Be aware that routes and timings might change. Want to know more?',
 cap_mg='Mazhakkalathu houseboat yathra plan cheyyunundo? IMD website nokki weather urappakkiya shesham mathram yathra plan cheyyu. Route-ilum timing-ilum mattam varan sadhyathayundu. Kooduthal ariyan comment cheyyu.')

duo('snd264', 'festival_seeker', 'A', 'jetty', 'ഓണം സീസണിൽ ഹൗസ്ബോട്ട് യാത്ര\nപോകുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അജ്മലേ, ഓണത്തിന് ആലപ്പുഴയിൽ ബോട്ട് യാത്രയ്ക്ക് പോകുമ്പോൾ എന്തെങ്കിലും മാറ്റമുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓണം വള്ളംകളി സമയങ്ങളിൽ ബോട്ട് റൂട്ടുകളിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അതെന്താ എല്ലാ ബോട്ടുകൾക്കും ഒരേ റൂട്ട് അല്ലെ?'), ('V', 'wide', 'വള്ളംകളി ഉള്ളപ്പോൾ ചില കായൽ ഭാഗങ്ങളിൽ ബോട്ട് പ്രവേശനം നിയന്ത്രിക്കാറുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് ആ ദിവസത്തെ കൃത്യമായ റൂട്ടും സമയവും ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('A', 'wide', 'റൂട്ട് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിക്കുന്നത് നന്നായിരിക്കും അല്ലെ.')],
 'ഓണം യാത്രകൾക്ക്\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ടിലെ മാറ്റങ്ങൾ ശ്രദ്ധിക്കുക. വള്ളംകളി ദിവസങ്ങളിൽ ചില നിയന്ത്രണങ്ങൾ ഉണ്ടാകാം. വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Be aware of route changes during Onam season in Alleppey. Boat races might lead to restrictions in certain areas. Get your route details in writing. Comment to know more.',
 cap_mg='Onam season-il Alleppey houseboat yathra plan cheyyumpol route-ile mattangal shraddhikkuka. Vallamkali divasangalil chila niyanthranangal undakam. Vivarangal WhatsApp-il chodichu vanguka. Kooduthal ariyan comment cheyyu.')

duo('snd265', 'festival_seeker', 'B', 'canal', 'നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ\nപോകുന്നവർക്ക് ഒരു ടിപ്പ്', [('A', 'wide', 'സുനിലേ, ഓഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ച നെഹ്റു ട്രോഫി കാണാൻ പോയാൽ മതിയോ?'), ('V', 'V', 'പ്രിയേ, സാധാരണ ഓഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് വള്ളംകളി പക്ഷെ തീയതി മാറാറുണ്ട്.'), ('A', 'A', 'അപ്പൊ തീയതി മാറിയാൽ നമ്മുടെ പ്ലാൻ മൊത്തം പാളില്ലേ?'), ('V', 'wide', 'അതുകൊണ്ട് ഔദ്യോഗിക വെബ്സൈറ്റ് നോക്കി തീയതി ഉറപ്പാക്കിയിട്ട് മാത്രം ബുക്ക് ചെയ്യുക.'), ('V', 'V', 'നൂറ് അടിയിൽ കൂടുതൽ നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ കാണാൻ നല്ല തിരക്കായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ് തീയതി ഒന്നുകൂടെ ചെക്ക് ചെയ്തിട്ട് പ്ലാൻ ചെയ്യാം.')],
 'വള്ളംകളി തീയതി\nഉറപ്പാക്കി പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പ്ലാൻ ചെയ്യുന്നവർ തീയതി കൃത്യമായി ചെക്ക് ചെയ്യുക. ഔദ്യോഗിക അറിയിപ്പുകൾ ശ്രദ്ധിച്ചു മാത്രം യാത്ര പ്ലാൻ ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning to watch the Nehru Trophy Boat Race? Always double-check the official dates as they can change. Plan your trip only after confirmation. Comment for details.',
 cap_mg='Nehru Trophy vallamkali kanan plan cheyyunnavar thiyathi krithyamayi check cheyyuka. Official ariyippukal shraddhichu mathram yathra plan cheyyu. Kooduthal vivarangalkku comment cheyyu.')

duo('snd266', 'summer_holiday', 'A', 'office', 'ഗൾഫ് അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ\nആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യാം', [('A', 'wide', 'രാഹുലേ, ഏപ്രിൽ മെയ് മാസങ്ങളിൽ ആലപ്പുഴയിൽ നല്ല ചൂടായിരിക്കുമോ?'), ('V', 'V', 'നേഹേ, വേനൽക്കാലത്ത് ചൂട് കൂടും അതുകൊണ്ട് എസി ടൈമിംഗ് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും എസി സമയം ഒരേപോലെ ആയിരിക്കില്ലേ?'), ('V', 'wide', 'ഇല്ല ഓരോ ബോട്ടിലും എസി പ്രവർത്തിക്കുന്ന സമയം വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('V', 'V', 'രാത്രി മാത്രമാണോ അതോ പകലും എസി കിട്ടുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'കുട്ടികളുള്ളതുകൊണ്ട് അത് ചോദിക്കുന്നത് തന്നെയാ നല്ലത്.')],
 'എസി സമയം\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഏപ്രിൽ മെയ് മാസങ്ങളിൽ യാത്ര ചെയ്യുന്നവർ എസി ലഭിക്കുന്ന സമയം പ്രത്യേകം ചോദിക്കണം. ഓരോ ബോട്ടിലും ഇത് വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Traveling in April or May? Make sure to ask about the specific AC timings as they vary by boat. Send this video to your friend planning a summer trip.',
 cap_mg='April May masangalil yathra cheyyunnavar AC labhikkunna samayam prathyekam chodikkanam. Oro boat-ilum ithu vyathyasappadam. Ningalude suhruthinu ee video ayachu kodukkoo.')

duo('snd267', 'long_weekend', 'A', 'railway', 'സീസൺ സമയത്ത് ഏത് മാസമാണ്\nയാത്രയ്ക്ക് നല്ലത്?', [('A', 'wide', 'ദിനേശേ, ഒക്ടോബർ മുതൽ മാർച്ച് വരെയാണോ ആലപ്പുഴ പോകാൻ നല്ല സമയം?'), ('V', 'V', 'ഷീബേ, പൊതുവെ ആ സമയത്താണ് തിരക്ക് കൂടുതൽ പക്ഷെ ഏപ്രിൽ മാസവും ആളുകൾ വരാറുണ്ട്.'), ('A', 'A', 'തിരക്കുള്ള മാസങ്ങളിൽ നേരത്തെ ബുക്ക് ചെയ്യണോ?'), ('V', 'wide', 'അതെ തിരക്കുള്ള സീസണിൽ ബോട്ടുകൾ പെട്ടെന്ന് ഫുൾ ആകാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'നിങ്ങൾ പോകുന്ന ദിവസത്തെ ഗസ്റ്റ് ലിമിറ്റും ബെഡ്റൂം സൗകര്യവും ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ് നേരത്തെ നോക്കിയാൽ ഇഷ്ടപ്പെട്ട ബോട്ട് കിട്ടുമല്ലോ.')],
 'നല്ല സമയം നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ആലപ്പുഴ യാത്രയ്ക്ക് ഏറ്റവും അനുയോജ്യമായ സമയം ഏതാണെന്ന് അറിയാമോ? സീസൺ സമയത്തെ തിരക്ക് ഒഴിവാക്കാൻ മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക. ഈ വീഡിയോ പ്രവാസിയായ സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Wondering when is the best time to visit Alleppey? Plan ahead to avoid the peak season rush. Send this video to your brother in the Gulf planning a visit.',
 cap_mg='Alleppey yathraykku ettavum anuyojyamaya samayam ethanu ennariyamo? Season samayathe thirakku ozhivakkan munkootti plan cheyyuka. Ee video pravasiyaya sahodharanu ayachu kodukkoo.')

duo('snt268', 'long_weekend', 'A', 'balcony', '3 കാര്യം: സീസൺ സമയത്ത് ബോട്ട്\nബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'വിവേക്, തിരക്കുള്ള സീസണിൽ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അമ്മൂ, ആദ്യമായി ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഭക്ഷണ മെനുവും ബെഡ്റൂമുകളുടെ എണ്ണവും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'മൂന്നാമതായി കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർക്കുള്ള ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ എഴുതി വാങ്ങുന്നത് എന്തുകൊണ്ടും നല്ലതാണ്.')],
 'വിവരങ്ങൾ വാട്സാപ്പിൽ\nചോദിച്ചു വാങ്ങൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ മറക്കരുത്. സമയം, മെനു, സുരക്ഷ എന്നിവ കൃത്യമായി ചോദിക്കുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en="Don't forget these 3 things when booking a houseboat in Alleppey during peak season. Confirm timings, menu, and safety gear beforehand. Comment for more info.",
 cap_mg='Season samayathu Alleppey-il houseboat book cheyyumpol ee 3 karyangal marakkaruthu. Samayam, menu, suraksha enniva krithyamayi chodikku. Kooduthal ariyan comment cheyyu.')

