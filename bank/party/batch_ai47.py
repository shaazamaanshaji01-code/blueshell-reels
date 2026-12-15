# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd205', 'birthday', 'A', 'houseboat', 'ബർത്ത്ഡേ ആഘോഷം ബോട്ട് ഹൗസിൽ \nപ്ലാൻ ചെയ്യുന്നുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ആലപ്പുഴയിൽ ബോട്ടിൽ വെച്ച് ബർത്ത്ഡേ ആഘോഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും, പക്ഷെ ഡെക്കറേഷൻ കാര്യങ്ങൾ നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'കേക്ക് ബോട്ടിൽ കിട്ടുമോ അതോ നമ്മൾ കൊണ്ട് വരണോ?'), ('V', 'wide', 'ചിലർ അറേഞ്ച് ചെയ്യും, ചിലപ്പോൾ നമ്മൾ വാങ്ങേണ്ടി വരും.'), ('V', 'V', 'എന്തൊക്കെ അവർ ചെയ്യും എന്നത് വാട്സാപ്പിൽ എഴുതി ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ കേക്കിന്റെ കാര്യം ഇപ്പോഴേ മെസ്സേജ് അയച്ച് ചോദിക്കാം.')],
 'ആഘോഷങ്ങൾ പ്ലാൻ ചെയ്യുമ്പോൾ \nവാട്സാപ്പിൽ ഉറപ്പിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ ഒരു ബർത്ത്ഡേ ആഘോഷം ആഗ്രഹിക്കുന്നുണ്ടോ? കേക്ക്, ഡെക്കറേഷൻ എന്നിവയെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങളുടെ പ്ലാൻ എന്താണ്?',
 cap_en='Planning a birthday on an Alleppey houseboat? Always ask about cake and decorations in advance on WhatsApp. What are your plans?',
 cap_mg='Alleppey houseboat-il birthday celebrate cheyyan plan undo? Cake-um decoration-um munkootti chodichu urappikkaam. Ningalude plan enthaanu?')

duo('ptd206', 'reunion', 'A', 'veranda', 'കൂട്ടുകാരുടെ റീയൂണിയൻ യാത്ര \nപ്ലാൻ ചെയ്യുകയാണോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ കുറെ പഴയ കൂട്ടുകാർ ചേർന്ന് ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'ശാന്തേ, എല്ലാവർക്കും കയറാൻ പറ്റുന്ന ബോട്ട് ആണോ എന്ന് ആദ്യം നോക്കണം.'), ('A', 'A', 'ആളുകൾ കൂടിയാൽ എന്തെങ്കിലും പ്രശ്നം ഉണ്ടോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും ഗസ്റ്റ് ലിമിറ്റ് ഉണ്ട്, അത് ചോദിച്ചു ഉറപ്പിക്കണം.'), ('V', 'V', 'റൂമുകളുടെ എണ്ണവും സൗകര്യങ്ങളും ലിസ്റ്റായി വാട്സാപ്പിൽ വാങ്ങണം.'), ('A', 'wide', 'ഗ്രൂപ്പിൽ ചർച്ച ചെയ്തിട്ട് ലിമിറ്റ് എത്രയാണെന്ന് ചോദിക്കാം.')],
 'ഗ്രൂപ്പ് ട്രിപ്പുകൾക്ക് \nലിമിറ്റ് ചോദിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുമായി ഒരു ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ ചെയ്യുകയാണോ? ബോട്ടിന്റെ ഗസ്റ്റ് ലിമിറ്റ് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. ഈ വീഡിയോ നിങ്ങളുടെ ഗ്രൂപ്പിലേക്ക് അയക്കൂ.',
 cap_en='Planning a reunion trip to Alleppey? Make sure to check the guest limit of the boat first. Send this to your squad.',
 cap_mg='Koottukaarumayi Alleppey trip plan cheyyukayaano? Boat-inte guest limit krithyamayi chodichu manassilaakkanam. Ee video group-ilekku ayaykkoo.')

duo('ptd207', 'baby_shower', 'B', 'houseboat', 'ബേബി ഷവർ ആഘോഷം \nബോട്ടിൽ നടക്കുമോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ വെച്ച് വളകാപ്പ് ചടങ്ങ് നടത്താൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, പറ്റും, പക്ഷെ സുരക്ഷയ്ക്കാണ് ഏറ്റവും മുൻഗണന നൽകേണ്ടത്.'), ('A', 'A', 'ഗർഭിണികൾക്ക് കയറാൻ ബുദ്ധിമുട്ട് ഉണ്ടാവുമോ?'), ('V', 'wide', 'ബോർഡിംഗ് സൗകര്യം എങ്ങനെയാണെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'V', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ ഡെക്കിൽ പ്രത്യേക ശ്രദ്ധ വേണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷ ഉറപ്പാക്കിയിട്ട് ബാക്കി പ്ലാൻ ചെയ്യാം.')],
 'സുരക്ഷിതമായ ആഘോഷം \nആദ്യം ഉറപ്പാക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ വളകാപ്പ് ചടങ്ങുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ സുരക്ഷയ്ക്കാണ് പ്രാധാന്യം. ബോർഡിംഗ് സൗകര്യങ്ങളെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. എന്താണ് നിങ്ങളുടെ അഭിപ്രായം?',
 cap_en="Safety first when planning a baby shower on a boat. Don't forget to ask about boarding facilities for elders and pregnant women. What do you think?",
 cap_mg='Houseboat-il baby shower plan cheyyumpol surakshakkaanu praadhaanyam. Boarding facility-ye kurichu chodikkaan marakkallu. Ningalude abhiprayam enthaanu?')

duo('ptd208', 'anniversary', 'A', 'home', 'ആനിവേഴ്സറി യാത്രയിൽ സർപ്രൈസ് \nഫുഡ് വേണോ?', [('A', 'wide', 'അരുണേ, ആനിവേഴ്സറി ട്രിപ്പിന് സ്പെഷ്യൽ മെനു കിട്ടാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'സ്നേഹേ, ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ സ്പെഷ്യൽ ആവശ്യങ്ങൾ പറയണം.'), ('A', 'A', 'മെനുവിൽ മാറ്റം വരുത്താൻ പറ്റുമോ?'), ('V', 'wide', 'പലപ്പോഴും സാധിക്കും, പക്ഷെ അത് നേരത്തെ വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'എന്തൊക്കെ വിഭവങ്ങൾ ഉണ്ടാകുമെന്ന് ലിസ്റ്റ് ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'എങ്കിൽ ഇഷ്ടമുള്ള വിഭവങ്ങൾ ഉണ്ടോ എന്ന് ഇപ്പോൾ തന്നെ നോക്കാം.')],
 'ഭക്ഷണത്തിന്റെ ലിസ്റ്റ് \nനേരത്തെ വാങ്ങൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ആലപ്പുഴ യാത്രയിൽ സ്പെഷ്യൽ ഭക്ഷണം ആഗ്രഹിക്കുന്നുണ്ടോ? മെനുവിനെക്കുറിച്ച് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Want a special menu for your Alleppey trip? Discuss the food options with the operator in advance. Message us for more info.',
 cap_mg='Alleppey yathrayil special food aagrahikkunnundo? Menu-vine kurichu operator-odu munkootti chodichu manassilaakkoo. Kooduthal ariyan message cheyyu.')

