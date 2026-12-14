# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd142', 'birthday', 'A', 'houseboat', 'ബർത്ത്ഡേ ആഘോഷം ബോട്ടിൽ ചെയ്യാമോ?\nഅറിയേണ്ടത്', [('A', 'wide', 'ബൈജൂ, ബർത്ത്ഡേ ആഘോഷിക്കാൻ ബോട്ടുകൾ കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എല്ലാ ബോട്ടിലും അനുവദിക്കുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് മുൻകൂട്ടി ഉറപ്പാക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് രേഖയായി വാങ്ങുക.')],
 'ആഘോഷം സുരക്ഷിതമായി\nനടത്തുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കാൻ ആഗ്രഹിക്കുന്നുണ്ടോ? ബോട്ടിൽ ഡെക്കറേഷനും കേക്കും ചെയ്യാൻ പറ്റുമോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് ഉപകാരപ്പെടുമോ?',
 cap_en='Planning a birthday celebration on an Alleppey houseboat? Always check with the operator about arrangements and get details in writing. Will you share this with your friends?',
 cap_mg='Alappuzhe houseboat-il birthday celebrate cheyyunnundo? Operator-od chodhichu karyangal manassilakkuka. Ithu nalla oru tip aanu ketto.')

duo('ptd143', 'anniversary', 'B', 'sunset', 'ആനിവേഴ്സറി യാത്ര വിജയകരമാക്കാൻ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് എങ്ങോട്ട് പോകണം എന്ന് സംശയമുണ്ടോ?'), ('V', 'V', 'രശ്മീ, എല്ലാ ബോട്ടിലും ഒരേ സമയം ആണോ?'), ('A', 'A', 'ടൈമിംഗും റൂട്ടും ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'വ്യക്തത വരുത്താൻ വാട്സാപ്പ് ചാറ്റ് ഉപയോഗിക്കുക.')],
 'ചോദ്യങ്ങൾ ചോദിക്കുക\nഉറപ്പ് വരുത്തുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാന കാര്യങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിക്കണം. റൂട്ടും സമയവും എങ്ങനെയാണ് എന്ന് മുൻകൂട്ടി അറിയുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Planning an anniversary trip? Always ask the operator about timings and routes clearly on chat. Share this useful information with others.',
 cap_mg='Anniversary trip plan cheyhumbol karyangal operator-od chodhikkuka. Timings um route-um engane ennu manassilakkuka. Ithu share cheyyuka.')

duo('ptt144', 'proposal', 'A', 'canal', '3 കാര്യം: പ്രൊപ്പോസൽ പ്ലാൻ\nചെയ്യുമ്പോൾ', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ഉണ്ടോ?'), ('V', 'V', 'പ്രിയേ, ഏതൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'സർപ്രൈസ് ടൈമിംഗ് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി സംസാരിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായ ഡെക്ക് തിരഞ്ഞെടുക്കുക.')],
 'സൂക്ഷ്മതയോടെ\nതുടടങ്ങുക', topics.CTAS['party'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. സർപ്രൈസ് ടൈമിംഗ് വളരെ പ്രധാനമാണ്. ഈ അറിവ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a proposal on a houseboat? Keep these three things in mind and discuss the surprise timing with the operator. Send this to someone planning a trip.',
 cap_mg='Houseboat-il proposal plan cheyyunnavar ee moonu karyangal shradhikkuka. Surprise timing romba mukhyamanu. Ithu share cheyyuka.')

duo('ptd146', 'reunion', 'A', 'ferry', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര?\nശ്രദ്ധിക്കുക', [('A', 'wide', 'ടോണീ, സുഹൃത്തുക്കളുമൊത്ത് ഒരു യാത്ര പ്ലാൻ ചെയ്യുകയാണോ?'), ('V', 'V', 'മീരേ, റൂട്ടും ക്രൂസിംഗ് സമയവും എല്ലാവർക്കും അറിയാമോ?'), ('A', 'A', 'ഇവ ഓരോ ദിവസവും മാറിക്കൊണ്ടിരിക്കും.'), ('V', 'wide', 'എഴുതി വാങ്ങി കൺഫോം ചെയ്യുക.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nമനസ്സിലാക്കുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുമായി ഒരു ഒത്തുകൂടൽ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ടും സമയവും ചോദിച്ചറിയുക. വാട്സാപ്പിൽ ചാറ്റ് സേവ് ചെയ്തു വെക്കുക. ഈ വീഡിയോ കൂട്ടുകാർക്ക് അയക്കൂ.',
 cap_en='Planning a reunion trip with friends? Always confirm the route and cruising hours on chat before booking. Send this to your travel group.',
 cap_mg='Friends-nodumothu oru trip plan cheyhumbol route-um timings-um chodhichariyuka. Ithu group-il share cheyyuka.')
