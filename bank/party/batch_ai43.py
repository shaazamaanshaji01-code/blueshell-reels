# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd185', 'anniversary', 'B', 'sunset', 'സർപ്രൈസ് സൺസെറ്റ്. ടൈമിംഗ്\nതെറ്റിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സൺസെറ്റ് ടൈമിൽ ഒരു സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ട്. അത് നടക്കുമോ?'), ('V', 'V', 'രശ്മീ, സൂര്യൻ അസ്തമിക്കുന്ന സമയം കൃത്യമായി അറിഞ്ഞിരിക്കണം. ഓരോ സീസണിലും ഇത് മാറും.'), ('A', 'A', 'ബോട്ട് അപ്പോൾ എവിടെയായിരിക്കുമെന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'പല റൂട്ടിലും സൺസെറ്റ് വ്യൂ വ്യത്യസ്തമാണ്. ഏത് ലൊക്കേഷനിൽ എത്തുമെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'V', 'പിന്നെ കാലാവസ്ഥ കൂടി നോക്കണം. മഴയുണ്ടെങ്കിൽ സൺസെറ്റ് കാണാൻ ബുദ്ധിമുട്ടായിരിക്കും.'), ('A', 'wide', 'എന്നാൽ റൂട്ടിനെ പറ്റി നേരത്തെ തന്നെ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'റൂട്ടും സമയവും\nനേരത്തെ ചോദിക്കുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ സൺസെറ്റ് സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ടിനെ പറ്റി കൃത്യമായി ചോദിക്കണം. ഓരോ ബോട്ടിലും റൂട്ടും സമയവും മാറിയേക്കാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning a sunset surprise on a houseboat? Always ask about the route and timing in advance. Details vary by boat and season.',
 cap_mg='Houseboat-il sunset surprise plan cheyyunundo? Route-um timing-um munkootti chodikkanam. Oro boat-ilum ithu vyathyasamaayirikkum. Kooduthal ariyan message cheyyoo.')

duo('ptd186', 'proposal', 'A', 'jetty', 'പ്രൊപ്പോസ് ചെയ്യാൻ ബോട്ടിൽ\nസൗകര്യം ഉണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴയിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ ഒരു ബോട്ട് ഹൗസ് നോക്കുന്നുണ്ട്. എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, നിങ്ങളുടെ ആവശ്യം ഓപ്പറേറ്ററോട് നേരത്തെ പറയണം. ഡെക്കിന്റെ മുകളിൽ ഇതിനുള്ള സൗകര്യം കാണും.'), ('A', 'A', 'ഡെക്കറേഷൻ ഒക്കെ അവർ ചെയ്തു തരുമോ?'), ('V', 'wide', 'ഓരോ ഓപ്പറേറ്ററും ഓരോ രീതിയിലാണ് ഇത് ചെയ്യുന്നത്. അഡീഷണൽ കാര്യങ്ങൾ എന്തൊക്കെയെന്ന് ചോദിക്കണം.'), ('V', 'V', 'എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങിയാൽ പിന്നീട് തർക്കം ഒഴിവാക്കാം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, എല്ലാം കൃത്യമായി ചോദിക്കാം.')],
 'ആവശ്യങ്ങൾ നേരത്തെ\nപറഞ്ഞു ഉറപ്പിക്കുക', topics.CTAS['party'][0], theme='new',
 cap_ml='ആലപ്പുഴ ബോട്ട് ഹൗസ് യാത്രയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹമുണ്ടോ? ഡെക്കറേഷനും മറ്റും ഓപ്പറേറ്ററോട് മുൻകൂട്ടി സംസാരിക്കണം. നിങ്ങളുടെ പ്ലാനുകൾക്കായി ഈ ടിപ്സ് ശ്രദ്ധിക്കൂ.',
 cap_en='Thinking of a proposal on an Alleppey boat house? Talk to your operator about decorations and arrangements early. Get all details in writing.',
 cap_mg='Alleppey boat house yathrayil propose cheyyan agrahundo? Decorations okke operator-odu munkootti samsarikkanam. Ningalude plan-ukalkkayi ee tips shradhikkas.')

duo('ptd187', 'reunion', 'B', 'canal', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ.\nആളുകൾ കൂടിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'സുനിലേ, ഞങ്ങൾ കുറെ പഴയ കൂട്ടുകാർ ആലപ്പുഴയിൽ ഒരു ഗെറ്റ് ടുഗദർ പ്ലാൻ ചെയ്യുന്നുണ്ട്. എത്ര പേർക്ക് കയറാം?'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിനും അനുവദിച്ചിട്ടുള്ള ആളുകളുടെ എണ്ണത്തിൽ മാറ്റമുണ്ടാകും. അത് ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'കുറേ പേരുണ്ടെങ്കിൽ വലിയ ബോട്ട് എടുക്കേണ്ടി വരുമല്ലോ?'), ('V', 'wide', 'അതെ, ബെഡ്റൂമുകളുടെ എണ്ണവും ഗസ്റ്റ് ലിമിറ്റും ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്.'), ('V', 'V', 'വലിയ ഗ്രൂപ്പ് ആണെങ്കിൽ പ്ലാൻ ചെയ്യുന്നതിന് മുൻപ് ബോട്ടിന്റെ കപ്പാസിറ്റി വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, എണ്ണം കൃത്യമായി അറിഞ്ഞാലേ എല്ലാവരെയും വിളിക്കാൻ പറ്റൂ.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nനേരത്തെ ചോദിക്കുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ കൂട്ടുകാരുടെ ഒത്തുകൂടൽ പ്ലാൻ ചെയ്യുകയാണോ? ഓരോ ഹൗസ്ബോട്ടിനും നിശ്ചിത ആളുകളെ മാത്രമേ കയറ്റാൻ കഴിയൂ. പ്ലാൻ ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Planning a reunion in Alleppey? Every houseboat has a specific guest limit. Confirm the capacity with your operator before inviting everyone.',
 cap_mg='Alleppey-il koottukarude reunion plan cheyyukayaano? Oro houseboat-inum guest limit undu. Plan cheyyunnu munpu ithu chodikkanam. Kooduthal ariyan message cheyyoo.')

duo('ptd188', 'baby_shower', 'B', 'veranda', 'ബേബി ഷവർ ബോട്ടിൽ.\nസുരക്ഷാ കാര്യങ്ങൾ എന്തൊക്കെ?', [('A', 'wide', 'ബാലാ, കുടുംബത്തോടൊപ്പം ഒരു ബേബി ഷവർ ഫങ്ക്ഷൻ ബോട്ടിൽ നടത്തണം. എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, പ്രധാനമായും സുരക്ഷയാണ് നോക്കേണ്ടത്. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'പ്രായമായവർ കയറുമ്പോൾ എന്തെങ്കിലും ബുദ്ധിമുട്ട് ഉണ്ടാകുമോ?'), ('V', 'wide', 'ബോട്ടിന്റെ എൻട്രൻസിൽ റാംപ് സൗകര്യം ഉണ്ടോ എന്ന് ചോദിക്കണം. മുതിർന്നവർക്ക് അത് ഉപകരിക്കും.'), ('V', 'V', 'പിന്നെ കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർ ഡെക്കിന്റെ അരികിൽ പോകാതെ എപ്പോഴും ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷയ്ക്കാണ് നമ്മൾ മുൻഗണന നൽകേണ്ടത്.')],
 'സുരക്ഷാ കാര്യങ്ങൾ\nനേരത്തെ ചോദിക്കുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ ആഘോഷങ്ങൾ നടത്തുമ്പോൾ സുരക്ഷ വളരെ പ്രധാനമാണ്. ലൈഫ് ജാക്കറ്റും ബോർഡിംഗ് സൗകര്യങ്ങളും മുൻകൂട്ടി ചോദിക്കണം. ഈ വിവരങ്ങൾ നിങ്ങളുടെ ഗ്രൂപ്പിൽ ഷെയർ ചെയ്യൂ.',
 cap_en='Safety is key for celebrations on a houseboat. Ask about life jackets and boarding facilities for elders in advance. Share this with your family group.',
 cap_mg='Houseboat-il celebrations nadathumpol safety valare pradhanamaanu. Life jacket-um boarding facility-yum munkootti chodikkanam. Ithu ningalude group-il share cheyyoo.')

duo('ptd189', 'anniversary', 'A', 'home', 'ആനിവേഴ്സറി യാത്ര.\nആദ്യമേ ചോദിക്കേണ്ട 3 കാര്യം', [('A', 'wide', 'അരുണേ, ആനിവേഴ്സറിക്ക് ഒരു ഹൗസ്ബോട്ട് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നു. എന്താണ് ആദ്യം ചോദിക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമാണ്: ചെക്ക് ഇൻ ടൈം, ക്രൂയിസിംഗ് സമയം, പിന്നെ എസി വർക്ക് ചെയ്യുന്ന സമയം.'), ('A', 'A', 'എസി എപ്പോഴും കിട്ടില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഓരോ ബോട്ടിലും എസി ടൈമിംഗ് വ്യത്യസ്തമായിരിക്കും. അത് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'പിന്നെ റൂട്ട് ഏതാണെന്നും മെനുവിൽ എന്തൊക്കെ ഉണ്ടെന്നും കൂടി കൃത്യമായി ചോദിക്കണം.'), ('A', 'wide', 'ഇതൊക്കെ നേരത്തെ അറിഞ്ഞാൽ യാത്ര സമാധാനമായി നടത്താം.')],
 'വിവരങ്ങൾ വാട്സാപ്പിൽ\nചോദിച്ചു വാങ്ങുക', topics.CTAS['party'][0], theme='new',
 cap_ml='ആനിവേഴ്സറി യാത്രയ്ക്കായി ആലപ്പുഴ ഹൗസ്ബോട്ട് നോക്കുന്നവർ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. എസി സമയം, ക്രൂയിസിംഗ് സമയം, ചെക്ക് ഇൻ സമയം എന്നിവ കൃത്യമായി ചോദിക്കണം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning an anniversary trip to Alleppey? Ask about AC hours, cruising time, and check-in time before booking. Message us for more tips.',
 cap_mg='Anniversary yathraykkau Alleppey houseboat nokkunnavar ee 3 karyam shradhikkas. AC time, cruising time, check-in time enniva chodikkanam. Kooduthal ariyan message cheyyoo.')
