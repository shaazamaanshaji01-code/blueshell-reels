# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd100', 'birthday', 'A', 'houseboat', 'ബർത്ത്ഡേ ആഘോഷം ബോട്ടിൽ ചെയ്യാമോ?\nശ്രദ്ധിക്കൂ ഈ 3 കാര്യം\nഅറിയാൻ വാട്സാപ്പിൽ ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, ബർത്ത്ഡേ ആഘോഷം ബോട്ടിൽ ചെയ്യാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും, അത് എങ്ങനെയാണ് ചെയ്യുന്നത്?'), ('A', 'A', 'ആദ്യം ഡെക്കറേഷനും കേക്കും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കൂ.')],
 'ആഘോഷം സുരക്ഷിതമായി\nനടത്തുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കാൻ ആഗ്രഹിക്കുന്നുണ്ടോ? ഡെക്കറേഷനും കേക്കും സംബന്ധിച്ച് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വീഡിയോ കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Want to celebrate a birthday on a houseboat? Ask in advance about decorations and cake arrangements. Send this video to your friends.',
 cap_mg='Houseboat-il birthday celebrate cheyyaan aagrahikkunundo? Decoration-um cake-um sambandichu munkootty chodichariyyuka. Ee video koottukaarkk ayachukodukko.')

duo('ptd101', 'anniversary', 'A', 'sunset', 'സർപ്രൈസ് സൺസെറ്റ്-ഇൽ പ്ലാൻ\nചെയ്യുന്നത് എങ്ങനെ?\nകൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കൂ', [('A', 'wide', 'ലിജോ, സർപ്രൈസ് സൺസെറ്റ്-ഇൽ പ്ലാൻ ചെയ്യുന്നത് എങ്ങനെ?'), ('V', 'V', 'രശ്മീ, സമയം വളരെ പ്രധാനപ്പെട്ടതാണോ?'), ('A', 'A', 'യാത്രാവേളയും ടൈമിംഗും വളരെ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'എല്ലാം മുൻകൂട്ടി വാട്സാപ്പിൽ എഴുതിവാങ്ങുക.')],
 'സമയം തെറ്റാതെ\nനോക്കുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='സൺസെറ്റ് സമയത്ത് സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ സമയം വളരെ പ്രധാനമാണ്. ബോട്ട് യാത്രാ സമയത്തെക്കുറിച്ച് കൃത്യമായി ചോദിച്ചറിയുക. ഈ യാത്ര ആരുമായാണ് പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='When planning a surprise at sunset, timing is crucial. Ask clearly about the boat cruise timings. Who are you planning this trip with?',
 cap_mg='Sunset samayathu surprise plan cheyyumpol samayam valiya pradhaanam aanu. Boat yaatra samayathe kurichu krithyamayi chodichariyyuka. Ee yaatra aarumaayaanu plan cheyyunnathu?')

duo('ptd102', 'proposal', 'B', 'balcony', 'ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസ്\nചെയ്യാൻ ആഗ്രഹമുണ്ടോ?\nതുടങ്ങി ചെയ്യേണ്ടത് എങ്ങനെ', [('A', 'wide', 'വിവേക്, ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, നല്ല ഒരു നിമിഷം കണ്ടെത്താൻ പറ്റുോ?'), ('A', 'A', 'ആളുകളുടെ എണ്ണവും ഡെക്കറേഷനും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതിവാങ്ങുക.')],
 'മികച്ച നിമിഷം\nകണ്ടെത്തുക', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ചെയ്യുകയാണോ? അതിനുള്ള സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുന്നത് നന്നായിരിക്കും. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en="Planning to propose during a boat trip? It's good to check the arrangements in advance. What is your opinion?",
 cap_mg='Boat yaatrayil propose cheyyaan plan cheyyukayanu? Athinuḷḷa saukaryangal munkootty chodichariyyunnaathu nannayirikkum. Ningalude abhipraayam enthaanu?')

duo('ptd103', 'baby_shower', 'B', 'veranda', 'വളകാപ്പ് ആഘോഷങ്ങൾ ബോട്ടിൽ\nനടത്താമോ?\nശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ', [('A', 'wide', 'ബാലാ, വളകാപ്പ് ആഘോഷങ്ങൾ ബോട്ടിൽ ചെയ്യാമോ?'), ('V', 'V', 'ശാന്തേ, ഗസ്റ്റ് ലിമിറ്റ് എത്രയെന്ന് അറിയാമോ?'), ('A', 'A', 'ബോട്ടിലെ ആളുകളുടെ പരിധി മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'സുരക്ഷിതമായി\nആഘോഷിക്കുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ വളകാപ്പ് ചടങ്ങുകൾ നടത്താൻ സാധിക്കുമോ? ഗസ്റ്റ് ലിമിറ്റിനെക്കുറിച്ചും മറ്റ് സൗകര്യങ്ങളെക്കുറിച്ചും മുൻകൂട്ടി ചോദിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് പങ്കുവെക്കൂ.',
 cap_en='Can you hold a baby shower ceremony on a houseboat? Ask in advance about the guest limit and other facilities. Share this info with friends.',
 cap_mg='Houseboat-il vaḷakaappu chadangukal nadathaan saadhikkumo? Guest limit-inekurichum marru saukaryangale-kurichum munkootty chodikkuka. Ee vivaram koottukaarkk pankuvekku.')

duo('ptd104', 'reunion', 'B', 'park', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര\nപ്ലാൻ ചെയ്യുമ്പോൾ?\nഅറിയേണ്ടത് 3 കാര്യം', [('A', 'wide', 'അനന്തു, കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര എവിടെ?'), ('V', 'V', 'ഗായത്രീ, റൂട്ടും സമയവും എങ്ങനെ തീരുമാനിക്കും?'), ('A', 'A', 'യാത്രാ റൂട്ടും ക്രൂയിസിങ് സമയവും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതിവാങ്ങാൻ മറക്കരുത്.')],
 'റൂട്ട് മുൻകൂട്ടി\nചോദിക്കുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുമൊത്ത് ഒരു ഒത്തുകൂടൽ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? റൂട്ടും സമയവും എങ്ങനെ തീരുമാനിക്കണം എന്ന് അറിയാമോ? ഈ വീഡിയോ കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Planning a reunion trip with friends? Do you know how to decide the route and timing? Send this video to your friends.',
 cap_mg='Koottukaarumothu oru othukkoodal yaatra plan cheyyunundo? Route-um samayum engane theerumaanikkanam ennu അറിയാമോ? Ee video koottukaarkk ayachukodukko.')

duo('ptt105', 'birthday', 'A', 'kitchen', '3 കാര്യം: ബോട്ടിൽ ആഘോഷങ്ങൾ\nപ്ലാൻ ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട പ്രധാന വിവരങ്ങൾ', [('A', 'wide', 'രാജേഷേ, ബോട്ടിൽ ആഘോഷങ്ങൾ പ്ലാൻ ചെയ്യുമ്പോൾ?'), ('V', 'V', 'ബിന്ദൂ, കേക്ക് സൂക്ഷിക്കാൻ സൗകര്യമുണ്ടോ?'), ('A', 'A', 'ഫ്രിഡ്ജ് സൗകര്യവും ഡെക്കറേഷനും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുക.')],
 'കൃത്യമായി\nചോദിക്കുക', topics.CTAS['party'][0], theme='tip',
 cap_ml='ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കുമ്പോൾ കേക്ക് സൂക്ഷിക്കാൻ ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് ചോദിക്കണം. ഈ ചെറിയ കാര്യം ശ്രദ്ധിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='When celebrating a birthday on a boat, ask if there is a fridge to store the cake. Pay attention to this small detail. What are your doubts?',
 cap_mg='Boat-il birthday aasharikkumbol cake sookshikkaan fridge undo ennu chodikkuka. Ee cheriya karyam shraddikkuka. Ningalude samshayangal enthenkokkeyaanu?')
