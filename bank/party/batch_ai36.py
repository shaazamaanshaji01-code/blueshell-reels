# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd148', 'anniversary', 'A', 'sunset', 'സർപ്രൈസ് സൺസെറ്റിൽ പ്ലാൻ\nചെയ്യുന്നത് എങ്ങനെ?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സൺസെറ്റ് സമയത്ത് ഒരു സർപ്രൈസ് പ്ലാൻ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, തീർച്ചയായും പക്ഷെ ബോട്ട് ആ സമയത്ത് എവിടെയായിരിക്കും എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ക്രൂയിസിംഗ് സമയം ചോദിച്ച് സൺസെറ്റ് പോയിന്റിൽ നിർത്താൻ പറയാവുന്നതാണ്.'), ('V', 'wide', 'എല്ലാം എഴുതി തന്നെ വാങ്ങാൻ പ്രത്യേകം ശ്രദ്ധിക്കണം.')],
 'സമയം മുൻകൂട്ടി\nപറഞ്ഞുറപ്പിക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ ആനിവേഴ്സറി സർപ്രൈസ് ഒരുക്കാൻ ആഗ്രഹമുണ്ടോ? സൺസെറ്റ് ടൈമിംഗ് ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങൾ തയ്യാറാണോ?',
 cap_en='Want to plan an anniversary surprise on a houseboat? Ask the operator about the sunset timing and location. Are you ready?',
 cap_mg='Houseboat-il anniversary surprise orukkan aagraham undo? Sunset timing boat operatorodu chodichu manassilaakkoo. Ningal ready aano?')

duo('ptd149', 'proposal', 'A', 'jetty', 'ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യാൻ\nഡെക്കറേഷൻ ചെയ്യാമോ?', [('A', 'wide', 'അജ്മലേ, പ്രൊപ്പോസ് ചെയ്യാൻ വേണ്ടി ബോട്ട് ഡെക്കറേറ്റ് ചെയ്യാൻ അവർ അനുവദിക്കുമോ?'), ('V', 'V', 'ഫാത്തിമാ, പല ബോട്ടുകളിലും ഇതിന് അനുവാദമുണ്ട് പക്ഷെ നിയമങ്ങൾ മാറിയേക്കാം.'), ('A', 'A', 'എന്തൊക്കെ മാറ്റങ്ങൾ വരുത്താം എന്ന് ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'അനുവാദം നേരത്തെ വാങ്ങിയാൽ സർപ്രൈസ് പാളിപ്പോകില്ല.')],
 'ഡെക്കറേഷൻ നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ആലപ്പുഴ ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യം ശ്രദ്ധിക്കൂ. ഡെക്കറേഷൻ്റെ കാര്യത്തിൽ കൃത്യമായ വിവരം ചോദിക്കണം. അഭിപ്രായം എന്താണ്?',
 cap_en='Planning a proposal during an Alleppey boat trip? Make sure to ask about decoration rules in advance. What do you think?',
 cap_mg='Alleppey boat yathrayil propose cheyyan plan cheyyunnavar ee karyam shradhikkoo. Decoration-te karyathil krithyamaya vivaram chodikkanam. Abhiprayam enthanu?')

duo('ptd150', 'reunion', 'B', 'veranda', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര\nആളുകൾ കൂടിയാൽ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ കുറെ കൂട്ടുകാരുണ്ട് എല്ലാവർക്കും ഒരു ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിനും കയറ്റാവുന്ന ആളുകളുടെ എണ്ണത്തിന് പരിധിയുണ്ട്.'), ('A', 'A', 'ഗസ്റ്റ് ലിമിറ്റ് എത്രയാണെന്ന് ഓപ്പറേറ്ററോട് ചോദിച്ച് കൺഫേം ചെയ്യണം.'), ('V', 'wide', 'സുരക്ഷിതമായ യാത്രയ്ക്ക് ആളുകളുടെ എണ്ണം കൃത്യമായിരിക്കണം.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുമായി ആലപ്പുഴയിൽ ഒരു ഒത്തുകൂടൽ പ്ലാൻ ചെയ്യുകയാണോ? ഓരോ ബോട്ടിനും നിശ്ചിത ആളുകളെ മാത്രമേ കയറ്റാൻ കഴിയൂ. ഇത് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Planning a reunion in Alleppey with friends? Every boat has a guest limit, so confirm this before booking. Share your thoughts.',
 cap_mg='Koottukaarumayi Alleppey-il oru othukoodal plan cheyyukayano? Oro bottinum nishchitha aalukale mathrame kayattan kazhiyoo. Ithu chodichu manassilaakkoo.')

duo('ptd152', 'anniversary', 'B', 'railway', 'ആനിവേഴ്സറി കേക്ക് സൂക്ഷിക്കാൻ\nഫ്രിഡ്ജ് ഉണ്ടോ?', [('A', 'wide', 'ദിനേശേ, ബോട്ടിൽ കേക്ക് കൊണ്ടുവന്നാൽ അത് കേടു കൂടാതെ വെക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷീബേ, എല്ലാ ബോട്ടിലും ഫ്രിഡ്ജ് സൗകര്യം ഉണ്ടാകണമെന്നില്ല.'), ('A', 'A', 'ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുന്നത് നന്നായിരിക്കും.'), ('V', 'wide', 'സൗകര്യങ്ങൾ മുൻകൂട്ടി അറിഞ്ഞാൽ ആഘോഷം ഉഷാറാക്കാം.')],
 'സൗകര്യങ്ങൾ ചോദിച്ചു\nമനസ്സിലാക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി ആഘോഷത്തിന് കേക്ക് കൊണ്ടുവരുന്നവർ ഈ കാര്യം ശ്രദ്ധിക്കൂ. ഫ്രിഡ്ജ് സൗകര്യം ഉണ്ടോ എന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കണം. കൂടുതൽ അറിയണോ?',
 cap_en='Bringing a cake for an anniversary? Check with the operator if there is a fridge facility on the boat. Want to know more?',
 cap_mg='Anniversary aagoshathinu cake konduvarunnavar ee karyam shradhikkoo. Fridge soukaryam undo enn operatorodu chodikkanam. Kooduthal ariyano?')

duo('ptt153', 'birthday', 'B', 'beach', '3 കാര്യം: ബോട്ടിൽ\nആഘോഷങ്ങൾ നടത്തുമ്പോൾ', [('A', 'wide', 'നിഖിലേ, ബോട്ടിൽ ആഘോഷങ്ങൾ പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ദിവ്യേ, ആദ്യം ഗസ്റ്റ് ലിമിറ്റ് ചോദിക്കണം പിന്നെ ഡെക്കറേഷൻ്റെ കാര്യം.'), ('A', 'A', 'മൂന്നാമതായി സമയം കൃത്യമായി വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കണം.'), ('V', 'wide', 'ഇക്കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര മനോഹരമാക്കാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['party'][0], theme='tip',
 cap_ml='ബോട്ടിൽ ബർത്ത്ഡേയോ ആനിവേഴ്സറിയോ പ്ലാൻ ചെയ്യുന്നവർ അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ ഇതാ. പ്ലാനിംഗ് കൃത്യമാക്കാൻ ഇത് സഹായിക്കും. ഉപകാരപ്പെട്ടോ?',
 cap_en='Here are 3 things you must know when planning celebrations on a boat. This will help make your planning perfect. Was this helpful?',
 cap_mg='Bottil birthday-o anniversary-o plan cheyyunnavar arinjirikkenda 3 karyangal ithaa. Planning krithyamakkan ithu sahayikkum. Upakarappetto?')

