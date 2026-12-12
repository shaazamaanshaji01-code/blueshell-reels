# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd081', 'big_gang', 'A', 'houseboat', 'വലിയ സംഘം വരുമ്പോൾ ബോട്ട് എത്ര?\nആളുകൾ കൂടിയാൽ ചോദിക്കണം.', [('A', 'wide', 'ബൈജൂ, വലിയ സംഘങ്ങൾ യാത്ര പോകുമ്പോൾ.'), ('V', 'V', 'ലക്ഷ്മീ, ഒരു ബോട്ട് മതിയോ എന്ന് നോക്കണം.'), ('A', 'A', 'ആളുകളുടെ എണ്ണം ഓരോ ബോട്ടിനും വ്യത്യാസമാണ്.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്തുക.')],
 'വലിയ സംഘത്തിന്\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘങ്ങൾ യാത്ര പോകുമ്പോൾ ആളെണ്ണം ഒരു പ്രധാന കാര്യമാണ്. ഓരോ ബോട്ടിനും കയറാവുന്ന ആളുകളുടെ എണ്ണം വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Group size limits vary by boat when traveling in large numbers. Always check capacity details. Send this information to your friends.',
 cap_mg='Valiya sanghangal yatra pokumbol aalennam oru pradhana karyamanu. Oru bottinum kayravunna aaludey ennam vyathyasappedaam. Ningalude suhruthukkalukku ee vivaram ayachu kodukku.')

duo('grd082', 'college_friends', 'A', 'classroom', 'കോളജ് കൂട്ടുകാർ ഒന്നിക്കുമ്പോൾ സംഗീതം?\nനിയമങ്ങൾ അറിഞ്ഞിരിക്കണം.', [('A', 'wide', 'ആദർശേ, സൂര്യൻ അസ്തമിച്ചാൽ പിന്നെ.'), ('V', 'V', 'നിമ്മീ, പാട്ട് വെക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമം മാറ്റമുണ്ട്.'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് ചോദിക്കുക.')],
 'പാട്ട് നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='കോളജ് കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ സംഗീതം വലിയ ചർച്ചയാകാറുണ്ട്. ബോട്ടിലെ പാട്ട് വെക്കുന്ന നിയമങ്ങൾ ഓരോ സ്ഥലത്തും വ്യത്യാസപ്പെടാം. ഇത്തരം കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Music rules on boats can vary by operator and time. Always clarify these details before confirming. Send this reel to someone planning a trip.',
 cap_mg='College koottukar othukoodumbol sangeetham valiya charchayakaruṇḍu. Bottile paattu vekkunna niyamangal oru sthalathum vyathyasappedaam. Ithu pole ulla karyangal watsappil chodichu manassilakkuka.')

duo('grd083', 'bachelor_trip', 'B', 'jetty', 'യാത്രയ്ക്കിടയിൽ ആളെണ്ണം കൂടിയാലോ?\nമാറ്റങ്ങൾ അറിയേണ്ടേ?', [('A', 'wide', 'അജ്മലേ, യാത്ര പ്ലാൻ ചെയ്ത ശേഷം.'), ('V', 'V', 'ഫാത്തിമാ, കൂടുതൽ ആളുകൾ ഒപ്പം കൂടിയാൽ.'), ('A', 'A', 'ബോട്ടിലെ സൗകര്യങ്ങൾ മാറാം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങുക.')],
 'ആളെണ്ണം മാറിയാൽ\nഉടൻ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='യാത്ര പ്ലാൻ ചെയ്ത ശേഷം ആളുകളുടെ എണ്ണം കൂടിയാൽ എന്ത് ചെയ്യും? പലർക്കും ഈ സംശയമുണ്ട്. ഇത്തരം മാറ്റങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='What happens if group size changes after planning? Clarifying these changes in advance helps avoid confusion. Send this to your travel partner.',
 cap_mg='Yatra plan cheytha shesham aaludey ennam koodiyal enthu cheyyum? Palarkkum ee samshayamuṇḍu. Ithu pole mattangaleക്കുറിച്ച് munkooti chodichu manassilakkuka.')

duo('grd084', 'office_friends', 'B', 'office', 'ഓഫീസ് കൂട്ടായ്മയ്ക്ക് എസി സമയം?\nവ്യത്യാസങ്ങൾ അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് യാത്രകളിൽ പലപ്പോഴും.'), ('V', 'V', 'നേഹേ, എസി സമയം പ്രധാനമാണ്.'), ('A', 'A', 'ബോട്ട് അനുസരിച്ച് സമയം മാറാം.'), ('V', 'wide', 'കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'എസി സമയം\nഎഴുതി വാങ്ങൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഓഫീസ് കൂട്ടായ്മകൾ യാത്ര പോകുമ്പോൾ എസി പ്രവർത്തിക്കുന്ന സമയം വളരെ പ്രധാനമാണ്. ഇത് ഓരോ ബോട്ട് അനുസരിച്ച് മാറും. നിങ്ങളുടെ സഹപ്രവർത്തകർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC operating hours vary by boat and season during office trips. Always get these details in writing. Send this to your colleague.',
 cap_mg='Office koottaymakal yatra pokumbol AC pravarthikkunna samayam valiya pradhanamanu. Ithu oru bottu അനുസരിച്ച് maarum. Ningalude sahapravarthakarkku ithu ayachu kodukku.')

duo('grd086', 'big_gang', 'A', 'canal', 'രണ്ട് ബോട്ട് വേണ്ടിയാൽ എങ്ങനെ?\nകോർഡിനേഷൻ അറിയാമോ?', [('A', 'wide', 'സുനിലേ, വലിയ സംഘങ്ങൾ പോകുമ്പോൾ.'), ('V', 'V', 'പ്രിയേ, ഒരു ബോട്ട് തികയാതെ വന്നാൽ.'), ('A', 'A', 'രണ്ട് ബോട്ട് എടുക്കേണ്ടി വരാം.'), ('V', 'wide', 'എല്ലാം മുൻകൂട്ടി ചോദിക്കുക.')],
 'രണ്ട് ബോട്ട്\nവിവരങ്ങൾ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ സംഘങ്ങൾ യാത്ര പോകുമ്പോൾ രണ്ട് ബോട്ട് ആവശ്യമായി വന്നേക്കാം. ഇത് എങ്ങനെ കോർഡിനേറ്റ് ചെയ്യണം എന്ന് മുൻകൂട്ടി ചോദിക്കുക. സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Large groups sometimes need two boats. Coordinating this properly requires checking details in advance. Send this to your group.',
 cap_mg='Valiya sanghangal yatra pokumbol randu bottu avasyamayi vandeakkam. Ithu engane coordinate cheyyanam ennu munkooti chodikkuka. Suhruthukkalukku ee reel ayachu kodukku.')

duo('grt087', 'college_friends', 'A', 'park', '3 കാര്യം: ഗ്രൂപ്പ് യാത്ര പ്ലാൻ\nശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.', [('A', 'wide', 'അനന്തു, ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'ഗായത്രീ, ആദ്യം ശ്രദ്ധിക്കേണ്ടത് ആളെണ്ണമാണ്.'), ('A', 'A', 'രണ്ടാമത് റൂമുകളുടെ എണ്ണവും.'), ('V', 'wide', 'മൂന്നാമത് സമയവും ചോദിക്കുക.')],
 'മൂന്ന് കാര്യങ്ങൾ\nപൂർണ്ണമായി അറിയൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പ് യാത്രകൾ പ്ലാൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ആളെണ്ണം, റൂമുകൾ, സമയം എന്നിവയെക്കുറിച്ച് കൃത്യമായി ചോദിക്കുക. നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to check when planning a group trip include guest limits, room counts, and timing details. Send this to your group.',
 cap_mg='Group yatrakal plan cheyyanambol arinjirikkeynda 3 pradhana karyangal. Aalennam, roomukal, samayam ennivayeക്കുറിച്ച് krithyamayi chodikkuka. Ningalude koottukarkku ithu ayachu kodukku.')

