# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd171', 'newly_married', 'B', 'houseboat', 'ഹണിമൂണിന് ഷെയറിങ് ബോട്ട് വേണ്ട\nഎന്തുകൊണ്ട്?', [('A', 'wide', 'ബൈജൂ, ഹണിമൂൺ യാത്രയ്ക്ക് ആരും ഷെയറിങ് ബോട്ട് എടുക്കരുതെന്ന് പറയുന്നത് എന്തിനാണ്?'), ('V', 'V', 'ലക്ഷ്മീ, അത് ചോദിച്ചാൽ പ്രൈവസി തന്നെ കാര്യം. വേറെ കുടുംബങ്ങൾ കൂടെ കാണുമല്ലോ.'), ('A', 'A', 'അപ്പോൾ രണ്ട് പേർക്ക് മാത്രമായി ബോട്ട് കിട്ടുമോ? അത് മുൻകൂട്ടി ചോദിക്കണോ?'), ('V', 'wide', 'തീർച്ചയായും. പ്രൈവറ്റ് ബോട്ട് ആണോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്തണം.')],
 'പ്രൈവസി വേണമെങ്കിൽ\nപ്രൈവറ്റ് ബോട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രൈവസി ആഗ്രഹിക്കുന്നവർ ഇത് ശ്രദ്ധിക്കുക. ഷെയറിങ് ബോട്ടും പ്രൈവറ്റ് ബോട്ടും തമ്മിലുള്ള വ്യത്യാസം ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങളുടെ യാത്ര എങ്ങനെയായിരിക്കണം?',
 cap_en='Planning a houseboat trip in Alleppey? Understand the difference between shared and private boats for your privacy. What kind of experience are you looking for?',
 cap_mg='Alleppey houseboat yathrayil privacy aagrahikkunnavar ithu sredhikkuka. Sharing boatum private boatum thammilulla vyathyasam chodichu manassilaakkoo. Ningalude yathra engane aayirikkanam?')

duo('hnd172', 'surprise_planner', 'A', 'jetty', 'ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ\nആര് ചെയ്യും?', [('A', 'wide', 'അജ്മലേ, ബോട്ടിൽ കേക്കും പൂക്കളും ഒക്കെ സെറ്റ് ചെയ്യാൻ പറ്റുമോ? എനിക്ക് സർപ്രൈസ് നൽകണം.'), ('V', 'V', 'ഫാത്തിമാ, തീർച്ചയായും ചെയ്യാം. പക്ഷെ ഇത് ബോട്ട് ഓപ്പറേറ്റർ തന്നെ ചെയ്യുമോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'അവർ ചെയ്തു തരുമെന്ന് പറഞ്ഞാൽ പോരെ? വേറെ എന്തെങ്കിലും ശ്രദ്ധിക്കണോ?'), ('V', 'wide', 'എന്തൊക്കെ കാര്യങ്ങൾ അവർ ഒരുക്കും എന്ന് കൃത്യമായി എഴുതി വാങ്ങുന്നതാണ് നല്ലത്.')],
 'സർപ്രൈസ് പ്ലാനുകൾ\nഎഴുതി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. അലങ്കാരങ്ങളും കേക്കും ആര് ഒരുക്കും എന്ന് മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങൾ സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Planning a surprise on a houseboat? Always ask who will arrange the decorations and cake in advance. Are you planning a surprise?',
 cap_mg='Houseboat-il surprise plan cheyyunnavar ee karyangal sredhikkuka. Decorationum cake-um aaru orukkum ennu munkootti chodikkanam. Ningal surprise plan cheyyunnundo?')
