# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd127', 'birthday', 'B', 'houseboat', 'ബർത്ത്ഡേ ബോട്ട്-ഇൽ ആഘോഷിക്കാൻ\nപറ്റുമോ? അറിയേണ്ട 3 കാര്യം', [('A', 'wide', 'ബൈജൂ, ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ബർത്ത്ഡേ കേക്ക് ഒക്കെ വെട്ടാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും! പക്ഷേ ഡെക്കറേഷൻ അവർ ചെയ്തു തരുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'കേക്ക് നമ്മൾ കൊണ്ടുവരണോ അതോ അവർ വാങ്ങുമോ എന്നും വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങിയാൽ ബർത്ത്ഡേ ആഘോഷം ഗംഭീരമാക്കാം.')],
 'വിവരങ്ങൾ വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ബർത്ത്ഡേ ആഘോഷിക്കാൻ പ്ലാൻ ഉണ്ടോ? ഡെക്കറേഷൻ, കേക്ക് എന്നിവയുടെ കാര്യത്തിൽ വ്യക്തത വരുത്തണം. എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ. ആഘോഷങ്ങൾക്കായി ബോട്ട് ഹൗസ് തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെ?',
 cap_en='Planning a birthday on an Alleppey houseboat? Always clarify decoration and cake arrangements with the operator beforehand. Get everything in writing on WhatsApp. What are your celebration plans?',
 cap_mg='Alleppey houseboat yathrayil birthday celebration plan undo? Decoration, cake enniva munkootti chodichu urappikkaanam. Ellaam WhatsApp-il chodikkuka. Houseboat celebrations engane plan cheyyaam?')

duo('ptd128', 'anniversary', 'A', 'sunset', 'സർപ്രൈസ് സൺസെറ്റ്-ഇൽ പ്ലാൻ\nചെയ്യുന്നത് എങ്ങനെ? ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സൺസെറ്റ് സമയത്ത് ഒരു സർപ്രൈസ് പ്ലാൻ ചെയ്യണം.'), ('V', 'V', 'രശ്മീ, അത് നല്ലതാണ്, പക്ഷേ ആ സമയത്ത് ബോട്ട് എവിടെയായിരിക്കുമെന്ന് ചോദിക്കണം.'), ('A', 'A', 'ക്രൂയിസിംഗ് സമയം അനുസരിച്ചേ സൺസെറ്റ് കാണാൻ പറ്റൂ, അത് നേരത്തെ ചോദിക്കണം.'), ('V', 'wide', 'സമയം കൃത്യമായി പ്ലാൻ ചെയ്താൽ സർപ്രൈസ് പൊളിക്കും.')],
 'സഞ്ചാര സമയം\nനേരത്തെ ചോദിക്കണം', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി സർപ്രൈസ് സൺസെറ്റ് സമയത്ത് പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ടിന്റെ സഞ്ചാര സമയം പ്രധാനമാണ്. ക്രൂയിസിംഗ് സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കൂ. ഹൗസ്ബോട്ട് യാത്രയിൽ ഇത്തരം സർപ്രൈസുകൾ പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en="Planning an anniversary surprise at sunset? Check the boat's cruising schedule carefully with the operator. Have you planned a surprise on a houseboat before?",
 cap_mg='Anniversary surprise sunset samayathu plan cheyyumpol cruising time pradhaanam aanu. Ellaam munkootti chodikkuka. Houseboat-il surprise plan cheythittundo?')

duo('ptd129', 'proposal', 'B', 'jetty', 'പ്രൊപ്പോസ് ചെയ്യാൻ ബോട്ടിൽ\nഎന്തൊക്കെ സൗകര്യം കിട്ടും?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ പ്രത്യേകമായി എന്തെങ്കിലും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിലും സൗകര്യങ്ങൾ മാറും, ഡെക്കറേഷൻ ചെയ്യാൻ പറ്റുമോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'നമ്മൾ എന്തൊക്കെ കൊണ്ടുവരണം എന്ന് ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെസ്സേജ് അയച്ചു വിവരങ്ങൾ ഉറപ്പാക്കുന്നത് നന്നായിരിക്കും.')],
 'സൗകര്യങ്ങൾ മുൻകൂട്ടി\nചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ പ്രൊപ്പോസൽ പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഓരോ ബോട്ട് ഓപ്പറേറ്ററും നൽകുന്ന സൗകര്യങ്ങൾ വ്യത്യസ്തമായിരിക്കും. ഡെക്കറേഷൻ കാര്യങ്ങൾ നേരത്തെ ചോദിക്കണം. നിങ്ങളുടെ പ്രൊപ്പോസൽ പ്ലാൻ എന്താണ്?',
 cap_en="Planning a proposal in Alleppey? Facilities vary by boat, so ask about decoration options in advance. Get all details confirmed on WhatsApp. What's your dream proposal plan?",
 cap_mg='Alleppey-il proposal plan cheyyunnavar ee karyangal sredhikkuka. Decoration saukaryangal oro boat-ilum vyathyastham aayirikkum. Ningalude proposal plan enthaanu?')

duo('ptd130', 'reunion', 'A', 'canal', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര?\nഈ തെറ്റ് ചെയ്യരുത്', [('A', 'wide', 'സുനിലേ, ഞങ്ങൾ പത്തു പേരുണ്ട്, എല്ലാവർക്കും ഒരു ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിനും ഗസ്റ്റ് ലിമിറ്റ് ഉണ്ട്, അത് ആദ്യം തന്നെ ചോദിക്കണം.'), ('A', 'A', 'ബെഡ്റൂമുകളുടെ എണ്ണവും ഗസ്റ്റ് ലിമിറ്റും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'കൂട്ടുകാരുമായി പോകുമ്പോൾ ഈ വിവരങ്ങൾ അറിഞ്ഞിരിക്കണം.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുമായി ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണം പ്രധാനമാണ്. ഓരോ ബോട്ടിനും നിശ്ചയിച്ചിട്ടുള്ള ഗസ്റ്റ് ലിമിറ്റ് എത്രയാണെന്ന് ചോദിക്കണം. ഈ വീഡിയോ നിങ്ങളുടെ യാത്രാ സംഘത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a reunion trip to Alleppey? Every boat has a guest limit, so check the capacity and bedroom count first. Send this video to your travel group.',
 cap_mg='Friends-umayi Alleppey houseboat yathra plan cheyyumpol guest limit pradhaanam aanu. Ee video ningalude friends-inu ayachu kodukkuka.')

duo('ptd131', 'anniversary', 'B', 'veranda', 'ആനിവേഴ്സറി ആഘോഷിക്കാൻ ഏത്\nസമയമാണ് ഏറ്റവും നല്ലത്?', [('A', 'wide', 'ബാലാ, ആനിവേഴ്സറി ആഘോഷിക്കാൻ ഡേ ക്രൂയിസ് ആണോ സ്റ്റേ ആണോ നല്ലത്?'), ('V', 'V', 'ശാന്തേ, അത് നിങ്ങളുടെ ഇഷ്ടമാണ്, പക്ഷേ ഓരോന്നിന്റെയും സമയം ചോദിക്കണം.'), ('A', 'A', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('V', 'wide', 'സമയം അറിഞ്ഞാൽ ആഘോഷങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'സമയക്രമം വാട്സാപ്പിൽ\nചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി ആഘോഷങ്ങൾക്കായി ഡേ ക്രൂയിസ് അല്ലെങ്കിൽ സ്റ്റേ തിരഞ്ഞെടുക്കുമ്പോൾ സമയക്രമം ശ്രദ്ധിക്കണം. ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിക്കണം. നിങ്ങൾ ഏതാണ് ഇഷ്ടപ്പെടുന്നത്, ഡേ ക്രൂയിസ് അതോ സ്റ്റേ?',
 cap_en='Choosing between a day cruise or stay for your anniversary? Always confirm the check-in and check-out timings with the operator first. Which do you prefer, day cruise or overnight stay?',
 cap_mg='Anniversary celebrations-inu day cruise aano stay aano nallath? Check-in, check-out samayam oro boat-ilum vyathyastham aayirikkum. Ningalkku ethaanu ishtam?')

duo('ptd132', 'baby_shower', 'B', 'home', 'വളകാപ്പ് ആഘോഷം ബോട്ടിൽ\nനടത്താൻ പറ്റുമോ? അറിയേണ്ടത്', [('A', 'wide', 'അരുണേ, വീട്ടുകാർക്കൊപ്പം ബോട്ടിൽ ഒരു വളകാപ്പ് ചടങ്ങ് നടത്താൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, പറ്റും, പക്ഷേ സുരക്ഷയ്ക്കായി കുറച്ചു കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ മുതിർന്നവരുടെ മേൽനോട്ടം എപ്പോഴും വേണം.'), ('V', 'wide', 'കയറുന്ന സ്ഥലത്തെ സൗകര്യവും സുരക്ഷയും മുൻകൂട്ടി ചോദിക്കണം.')],
 'ഈ വീഡിയോ നിങ്ങളുടെ\nകൂട്ടുകാർക്ക് അയയ്ക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ടിൽ വളകാപ്പ് ചടങ്ങുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ സുരക്ഷയ്ക്കാണ് മുൻഗണന നൽകേണ്ടത്. കുട്ടികളുടെ സുരക്ഷയും ബോർഡിംഗ് സൗകര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കണം. ഈ വിവരം അറിയേണ്ട സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Safety is priority when planning a baby shower on a boat. Check boarding facilities and ensure supervision for kids. Send this to someone planning a family celebration.',
 cap_mg='Boat-il valakaappu chadangukal plan cheyyumpol safety pradhaanam aanu. Ee vivaram ariyeenda koottukaarkku ayachu kodukkuka.')
