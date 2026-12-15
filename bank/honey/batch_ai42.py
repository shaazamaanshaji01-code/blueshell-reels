# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd199', 'newly_married', 'B', 'houseboat', 'ഹണിമൂണിന് ഷെയറിങ് ബോട്ട് ഒഴിവാക്കണോ?\nഇതറിയാതെ ബുക്ക് ചെയ്യരുത്', [('A', 'wide', 'ബൈജൂ, ഹണിമൂൺ യാത്രയ്ക്ക് ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഷെയറിങ് ബോട്ട് മതിയോ?'), ('V', 'V', 'ലക്ഷ്മീ, രണ്ടുപേർക്ക് മാത്രമായിട്ടുള്ള പ്രൈവറ്റ് ബോട്ട് എടുക്കുന്നതാണ് എപ്പോഴും നല്ലത്.'), ('A', 'A', 'ഷെയറിങ് ബോട്ട് എടുത്താൽ എന്തെങ്കിലും ബുദ്ധിമുട്ടുണ്ടോ?'), ('V', 'wide', 'മറ്റു കുടുംബങ്ങളോ ഗ്രൂപ്പുകളോ കൂടെയുണ്ടാകും, അപ്പോൾ നമുക്ക് വേണ്ട സ്വകാര്യത കിട്ടില്ല.'), ('V', 'V', 'ബെഡ്റൂം ഒഴികെ ഡൈനിങ് ഏരിയയും സിറ്റൗട്ടും എല്ലാവർക്കും ഒരുപോലെ ഉപയോഗിക്കേണ്ടി വരും.'), ('A', 'wide', 'ശരിയാണ്, അപ്പോൾ പ്രൈവറ്റ് ബോട്ട് തന്നെയായിരിക്കും സമാധാനം.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nപ്രൈവറ്റ് ബോട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ സ്വകാര്യത ആഗ്രഹിക്കുന്നുണ്ടോ? ഹണിമൂൺ യാത്രകൾക്ക് പ്രൈവറ്റ് ബോട്ട് തിരഞ്ഞെടുക്കുന്നതാണ് നല്ലത്. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning a honeymoon in an Alleppey houseboat? Private boats are better than shared ones for privacy. Send a message to know more.',
 cap_mg='Alleppey houseboat yathrayil privacy aagrahikkunnundo? Honeymoon yathrakalkku private boat thirannidukkunnathaanu nallathu. Kooduthal ariyan message cheyyoo.')

duo('hnd200', 'surprise_planner', 'B', 'jetty', 'ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ കിട്ടുമോ?\nഇക്കാര്യം മുൻകൂട്ടി ചോദിക്കണം', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ ഹണിമൂൺ സർപ്രൈസ് ആയി കേക്കും ഡെക്കറേഷനും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, തീർച്ചയായും, പക്ഷെ ഇത് ബോട്ട് ഓപ്പറേറ്റർ തന്നെ ഒരുക്കുമെന്ന് ഉറപ്പുവരുത്തണം.'), ('A', 'A', 'അവർ തന്നെ എല്ലാം ചെയ്തു തരുമോ അതോ നമ്മൾ പറയണോ?'), ('V', 'wide', 'എന്ത് തരം അലങ്കാരമാണ് വേണ്ടതെന്നും കേക്കിന്റെ കാര്യവും വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ഓരോ ബോട്ടിലും ഇത്തരം കാര്യങ്ങൾ നൽകുന്ന രീതി വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'എല്ലാം മുൻകൂട്ടി ചോദിച്ച് എഴുതി വാങ്ങുന്നതാണ് സുരക്ഷിതം അല്ലെ?')],
 'അലങ്കാരങ്ങൾ മുൻകൂട്ടി\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ഡെക്കറേഷൻ കാര്യങ്ങൾ നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ ചോദിക്കൂ.',
 cap_en='Planning a surprise on a houseboat? Ask about decorations and cake arrangements in advance via WhatsApp. Ask your doubts here.',
 cap_mg='Houseboat yathrayil surprise plan cheyyunnundo? Decoration karyangal nerathe chodichu manassilaakkuka. Samshayangal undenkil chodikkoo.')
