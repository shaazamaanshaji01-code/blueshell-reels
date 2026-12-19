# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd391', 'newly_married', 'A', 'weddinghall', 'ഹണിമൂൺ യാത്രയ്ക്ക് ഷെയറിങ് ബോട്ട്\nഎടുക്കാമോ? ഇതാണ് സത്യം', [('A', 'wide', 'ശരത്, ഹണിമൂൺ യാത്രയ്ക്ക് ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഷെയറിങ് ബോട്ട് മതിയോ?'), ('V', 'V', 'കാവ്യേ, രണ്ട് പേർക്ക് മാത്രമായി പ്രൈവസി വേണമെങ്കിൽ ഷെയറിങ് ബോട്ട് ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'അതെന്താ ഷെയറിങ് ബോട്ടിൽ പ്രൈവസി കിട്ടില്ലേ?'), ('V', 'wide', 'മറ്റ് കുടുംബങ്ങളും ഗ്രൂപ്പുകളും കൂടെ ഉണ്ടാകും, നിങ്ങൾക്ക് മാത്രമായി സമയം കിട്ടില്ല.'), ('V', 'V', 'ഡൈനിങ് ഏരിയയും ഉമ്മറവും എല്ലാവർക്കും പൊതുവായ ഇടങ്ങളായിരിക്കും.'), ('A', 'wide', 'അപ്പോൾ രണ്ട് പേർക്ക് മാത്രമുള്ള ബോട്ട് തന്നെ ചോദിച്ചു വാങ്ങണം അല്ലേ.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nപ്രൈവറ്റ് ബോട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രൈവസി പ്രധാനമാണോ? ഷെയറിങ് ബോട്ടും പ്രൈവറ്റ് ബോട്ടും തമ്മിലുള്ള വ്യത്യാസം അറിഞ്ഞിരിക്കണം. നിങ്ങൾ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് ശ്രദ്ധിക്കുമല്ലോ?',
 cap_en='Planning a houseboat trip in Alleppey? Understand the difference between shared and private boats for your privacy. Have you decided which one to choose?',
 cap_mg='Alleppey houseboat yathrayil privacy pradhanamaano? Shared boatum private boatum thammilulla vyathyasam arinjirikkanam. Ningal yathra plan cheyyumbol ithu shradhikumallo?')

duo('hnd392', 'surprise_planner', 'A', 'home', 'ഹണിമൂൺ ബോട്ടിൽ സർപ്രൈസ് കേക്ക്\nവേണോ? ഇത് മുൻകൂട്ടി ചോദിക്കൂ', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ടിൽ വൈകുന്നേരം ഒരു സർപ്രൈസ് കേക്ക് അറേഞ്ച് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, പക്ഷെ ഇത് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ പറയണം.'), ('A', 'A', 'അവർ തന്നെ എല്ലാം സെറ്റ് ചെയ്യുമോ അതോ നമ്മൾ കൊണ്ട് പോകണോ?'), ('V', 'wide', 'പല ബോട്ടുകാരും കേക്കും ഡെക്കറേഷനും ചെയ്തു തരാറുണ്ട്, എന്ത് ചെയ്യുമെന്ന് ചോദിക്കണം.'), ('V', 'V', 'എന്തൊക്കെ കാര്യങ്ങൾ അവർ ഒരുക്കും എന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, സർപ്രൈസ് പാളിപ്പോകാതിരിക്കാൻ നേരത്തെ ചോദിക്കാം.')],
 'സർപ്രൈസുകൾ മുൻകൂട്ടി\nപറഞ്ഞു ഉറപ്പിക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഒരു സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? കേക്കും ഡെക്കറേഷനും ബോട്ടിൽ ലഭ്യമാണോ എന്ന് നേരത്തെ ചോദിക്കണം. നിങ്ങളുടെ പ്ലാൻ എന്താണ്?',
 cap_en="Planning a surprise on a houseboat? Ask in advance if cake and decorations are available. What's your surprise plan?",
 cap_mg='Houseboat yathrayil oru surprise plan cheyyunnundo? Cakeum decorationum boatil labhyamaano ennu nerathe chodikkanam. Ningalude plan enthanu?')

duo('hnd394', 'nri_couple', 'B', 'jetty', 'ബെഡ്റൂം ഫോട്ടോ പോലെ തന്നെയാകുമോ?\nഹൗസ്ബോട്ട് ബുക്കിംഗ് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ കാണുന്ന ഫോട്ടോ പോലെ തന്നെയാകുമോ മുറി?'), ('V', 'V', 'ഫാത്തിമാ, പലപ്പോഴും ഫോട്ടോ പഴയതാകാം, ഏറ്റവും പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'അത് നിർബന്ധമാണോ? ഫോട്ടോ ഉണ്ടല്ലോ.'), ('V', 'wide', 'വീഡിയോ ആണെങ്കിൽ മുറിയുടെ ഇപ്പോഴത്തെ അവസ്ഥയും വൃത്തിയും കൃത്യമായി അറിയാം.'), ('V', 'V', 'ബാത്ത്റൂമും എസി സൗകര്യങ്ങളും വീഡിയോയിൽ കാണിച്ചു തരാൻ പറയണം.'), ('A', 'wide', 'ശരിയാണ്, വീഡിയോ കണ്ട് ഉറപ്പിച്ചിട്ട് ബുക്ക് ചെയ്യുന്നതാണ് സുരക്ഷിതം.')],
 'ഏറ്റവും പുതിയ വീഡിയോ\nചോദിച്ചു ഉറപ്പുവരുത്തുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് ബെഡ്റൂം ഫോട്ടോ കണ്ട് മാത്രം ബുക്ക് ചെയ്യരുത്. ഏറ്റവും പുതിയ വീഡിയോ അയച്ചു തരാൻ ആവശ്യപ്പെടുക. ഈ ടിപ്പ് ഉപകാരപ്പെട്ടോ?',
 cap_en="Don't book a houseboat just by looking at bedroom photos. Ask for the latest video. Was this tip helpful?",
 cap_mg='Houseboat bedroom photo kandu mathram book cheyyaruthu. Ettavum puthiya video ayachu tharan aavashyapeduka. Ee tip upakarappetto?')

duo('hnd395', 'newly_married', 'A', 'canal', 'ഹണിമൂൺ യാത്രയിൽ ഒരുമിച്ചുള്ള\nനിമിഷങ്ങൾ വേണോ? ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'സുനിലേ, ഹണിമൂൺ യാത്രയിൽ മറ്റാരുടെയും ശല്യമില്ലാത്ത ശാന്തമായ സ്ഥലം വേണം.'), ('V', 'V', 'പ്രിയേ, എങ്കിൽ ജനക്കൂട്ടമില്ലാത്ത ഉൾനാടൻ തോടുകളിലൂടെയുള്ള റൂട്ട് തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'അത് നമ്മൾ നേരത്തെ പറയണോ?'), ('V', 'wide', 'അതെ, തിരക്ക് കുറഞ്ഞ റൂട്ടിലൂടെ യാത്ര ചെയ്യാൻ ബോട്ടുകാരോട് സംസാരിക്കണം.'), ('V', 'V', 'നിശബ്ദമായ സ്ഥലങ്ങളിൽ ബോട്ട് നിർത്താൻ കഴിയുമോ എന്നും ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ മാത്രമേ സമാധാനമായി സമയം ചിലവഴിക്കാൻ പറ്റൂ.')],
 'ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യതയും സമാധാനവും ആഗ്രഹിക്കുന്നവർക്കായി ഒരു ടിപ്പ്. ഈ വിവരം നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='A tip for those who desire privacy and peace on their honeymoon. Send this information to your loved ones.',
 cap_mg='Honeymoon yathrayil privacy-yum samadhanavum agrahikkunnavarkkayi oru tip. Ee vivaram ningalude priyappettavarkku ayachu kodukku.')
