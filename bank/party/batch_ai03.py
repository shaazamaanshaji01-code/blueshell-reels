# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd010', 'birthday', 'B', 'houseboat', 'ബോട്ടിൽ കേക്ക് മുറിക്കുമ്പോൾ\nസമയം എപ്പോൾ?', [('A', 'wide', 'ബൈജൂ, ബർത്ത്ഡേ ആഘോഷിക്കാൻ ബോട്ട് എടുത്തു,\nകേക്കും വാങ്ങി.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ കേക്ക് എപ്പോൾ കട്ട് ചെയ്യും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിച്ച്\nസമയം ഉറപ്പിക്കണം.'), ('V', 'wide', 'യാത്രയുടെ പ്ലാൻ അനുസരിച്ച്\nമാറാം.')],
 'കൃത്യമായ സമയം\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ ബർത്ത്ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ കേക്ക് മുറിക്കുന്ന സമയം ഓപ്പറേറ്ററോട് ചോദിക്കണം. യാത്രയുടെ പ്ലാൻ അനുസരിച്ച് ഇത് മാറാം. നിങ്ങളുടെ അടുത്ത സുഹൃത്ത് ബോട്ടിൽ ആഘോഷിക്കാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='When planning a birthday on a houseboat, always ask the operator about the cake cutting timing. This can vary based on the trip plan. Does your friend plan to celebrate on a boat?',
 cap_mg='Housboat-il birthday plan cheyyumpol cake murikkunna samayam operator-odu chodikkanam. Yathrayude plan anusarichu ithu maaram. Ningalude adutha suhruthu boat-il aagoshikkan plan cheyyunnundo?')

duo('ptd011', 'anniversary', 'B', 'sunset', 'ആനിവേഴ്സറി സർപ്രൈസ്\nഎങ്ങനെ പ്ലാൻ ചെയ്യും?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സർപ്രൈസ് ഒരുക്കാൻ\nതീരുമാനിച്ചു.'), ('V', 'V', 'രശ്മീ, ഡെക്കറേഷനും മറ്റും ആര് ചെയ്യും?'), ('A', 'A', 'എന്തൊക്കെ ക്രമീകരിക്കാം എന്ന്\nഓപ്പറേറ്ററോട് ചോദിക്കുക.'), ('V', 'wide', 'ആവശ്യമായ സാധനങ്ങൾ നാം തന്നെ\nകൊണ്ടുപോകേണ്ടി വരാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി സർപ്രൈസിനായി എന്തൊക്കെ ക്രമീകരിക്കാമെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കുക. എന്തൊക്കെ നമ്മൾ കൊണ്ടുവരണം എന്ന് മുൻകൂട്ടി അറിയാം. നിങ്ങൾ ഇത് ആർക്കെങ്കിലും അയച്ചു കൊടുക്കാറുണ്ടോ?',
 cap_en='Ask the operator what arrangements can be made for your anniversary surprise. Know what you need to bring yourself. Do you send this to someone?',
 cap_mg='Anniversary surprise-inaayi enthokke kramീകരിക്കaamenru operator-odu chodikkukha. Enthokke nammal konduvaranam ennu munkootti ariyaam. Ningal ithu aarukkengilum ayachu kodukkaarundo?')

duo('ptd012', 'proposal', 'B', 'canal', 'ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യാൻ\nഒരുങ്ങുകയാണോ?', [('A', 'wide', 'സുനിലേ, റൊമാന്റിക് ആയി പ്രൊപ്പോസ് ചെയ്യാൻ\nബോട്ട് ബുക്ക് ചെയ്തു.'), ('V', 'V', 'പ്രിയേ, മൂഡ് പെട്ടെന്ന് മാറിമറിഞ്ഞാലോ?'), ('A', 'A', 'സുരക്ഷയും ആശ്വാസവും ഉറപ്പാക്കാൻ\nമുൻകരുതലുകൾ വേണം.'), ('V', 'wide', 'ഡെക്കറേഷൻ കാര്യങ്ങൾ നേരത്തെ\nസംസാരിക്കുക.')],
 'സുരക്ഷിതമായിരിക്കണം\nആഘോഷങ്ങൾ എന്നും', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യുമ്പോൾ ഡെക്കറേഷനും മറ്റ് ഒരുക്കങ്ങളും സംബന്ധിച്ച് ഓപ്പറേറ്ററോട് സംസാരിക്കണം. സുരക്ഷയ്ക്കാണ് എപ്പോഴും മുൻഗണന. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Talk to the operator about decorations and arrangements when proposing on a boat. Safety is always the priority. Share this info with friends.',
 cap_mg='Boat-il propose cheyyumpol decoration-um matru orukkangalum sambandhichu operator-odu samsarikkanam. Surakshakkanu eppozhum munnadana. Ee vivaram koottukarkku share cheyoo.')

duo('ptd013', 'baby_shower', 'B', 'balcony', 'വളകാപ്പ് ആഘോഷങ്ങൾ\nബോട്ടിൽ ചെയ്യാമോ?', [('A', 'wide', 'വിവേക്, വളകാപ്പ് യാത്രയ്ക്കായി ബോട്ട്\nതെരഞ്ഞെടുത്തു.'), ('V', 'V', 'അമ്മൂ, കുട്ടികളും മുതിർന്നവരും ഉണ്ടെങ്കിൽ\nശ്രദ്ധിക്കണം.'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും\nഉണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'അരികുകളിൽ ഇരിക്കുമ്പോൾ\nവളരെ ശ്രദ്ധ വേണം.')],
 'സുരക്ഷയാണ്\nഏറ്റവും പ്രധാനം', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബോട്ടിലെ വളകാപ്പ് ആഘോഷങ്ങളിൽ കുട്ടികളും മുതിർന്നവരും സുരക്ഷിതരായിരിക്കണം. ലൈഫ് ജാക്കറ്റുകളുടെ കാര്യം ഒരിക്കലും മറക്കരുത്. ഇത്തരം യാത്രകൾ ആഗ്രഹിക്കുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Kids and elders must stay safe during a baby shower trip on a boat. Never forget life jackets. Send this to those who want such trips.',
 cap_mg='Boat-ile valakapp aagoshangalil kuttyalum muthirndavarum surakshitharayirikkanam. Life jacket-ukalude karyam orikkalum marakkruthu. Ithrem yathrakal aagrahikkunnavarkku ithu ayachu kodukku.')

duo('ptd015', 'birthday', 'A', 'home', 'ബർത്ത്ഡേ ആഘോഷങ്ങൾ\nപദ്ധതിയിടുന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, യാത്രയിൽ ബർത്ത്ഡേ കേക്ക് മുറിക്കാൻ\nപദ്ധതിയിട്ടു.'), ('V', 'V', 'സ്നേഹേ, ആവശ്യമായ സാധനങ്ങൾ ആര്\nകൊണ്ടുവരണം?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിച്ച്\nവ്യക്തത വരുത്തുക.'), ('V', 'wide', 'ചില കാര്യങ്ങൾ നമ്മൾ തന്നെ\nകരുതേണ്ടി വരും.')],
 'ചോദ്യങ്ങൾ ചോദിക്കാൻ\nമടിക്കരുത്', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബർത്ത്ഡേ ആഘോഷങ്ങൾക്കായി ബോട്ട് എടുക്കുമ്പോൾ എന്തൊക്കെ ക്രമീകരിക്കാമെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. ചെറിയ കാര്യങ്ങൾ പോലും മുൻകൂട്ടി സംസാരിക്കാം. ഇത് ആർക്കാണ് ഏറ്റവും ആവശ്യം?',
 cap_en='Understand what can be arranged by asking the operator when taking a boat for birthday celebrations. Discuss even small things in advance. Who needs this the most?',
 cap_mg='Birthday aagoshangalkkaayi boat edukkumpol enthokke kramീകരിക്കaamenru chodichu manassilakkuktha. Cheriya karyangal polum munkootti samsarikkaam. Ithu aarukku etravum aavashyam?')

duo('ptd016', 'anniversary', 'A', 'ferry', 'ആനിവേഴ്സറി യാത്ര\nവിജയകരമാക്കാൻ?', [('A', 'wide', 'ടോണീ, ആനിവേഴ്സറി യാത്ര പ്ലാൻ ചെയ്ത്\nതുടങ്ങി.'), ('V', 'V', 'മീരേ, ഡെക്കറേഷനും ടൈമിംഗും\nഎങ്ങനെ ശരിയാക്കും?'), ('A', 'A', 'ബോട്ട് ഓപ്പറേറ്ററുടെ നിർദ്ദേശങ്ങൾ\nഅനുസരിച്ച് നീങ്ങുക.'), ('V', 'wide', 'സുരക്ഷിതമായ ആഘോഷം\nഉറപ്പാക്കാം.')],
 'അനിയന്ത്രിതമായ തിരക്കുകൾ\nഒഴിവാക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ആനിവേഴ്സറി യാത്രയിൽ ഡെക്കറേഷനും സമയക്രമീകരണവും ഓപ്പറേറ്ററോട് ചോദിച്ച് മനസ്സിലാക്കുക. സേഫ്റ്റി കാര്യങ്ങളിൽ പ്രത്യേകം ശ്രദ്ധ വേണം. ഈ ബിസിനസ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand decoration and timing for your anniversary trip by asking the operator. Pay special attention to safety. Send this to your friend planning a similar trip.',
 cap_mg='Anniversary yathrayil decoration-um samayakramakaranavum operator-odu chodichu manassilakkuktha. Safety karyangalil prathyeka shraddha venam. Ee business plan cheyyunna koottukaranu ithu ayachu kodukku.')

