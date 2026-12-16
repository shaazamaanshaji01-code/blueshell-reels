# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd216', 'veg_family', 'B', 'veranda', 'വെജിറ്റേറിയൻ ഫാമിലിക്ക്\nബോട്ടിൽ ഭക്ഷണം ബുദ്ധിമുട്ടാകുമോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ വെജിറ്റേറിയൻ ആണ്, ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ ഫുഡ് പ്രശ്നമാകുമോ?'), ('V', 'V', 'ശാന്തേ, ഒരിക്കലുമില്ല, വെജ് മെനു മാത്രമായി നൽകുന്ന ബോട്ടുകൾ ഒരുപാടുണ്ട്.'), ('A', 'A', 'പക്ഷെ നോൺ വെജ് ഉണ്ടാക്കുന്ന അതേ പാത്രത്തിൽ തന്നെയാണോ ഇതും ഉണ്ടാക്കുക?'), ('V', 'wide', 'അതൊക്കെ നമുക്ക് നേരത്തെ ചോദിച്ചു വ്യക്തമാക്കാം. അതാണ് ബുദ്ധി.'), ('V', 'V', 'ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ എന്തെങ്കിലും പ്രത്യേക നിർബന്ധം ഉണ്ടെങ്കിൽ അത് എഴുതി നൽകണം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, വെജ് മെനു എന്താണെന്ന് ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'വെജ് മെനു\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണത്തെ ഓർത്ത് വിഷമിക്കേണ്ടതില്ല. നിങ്ങളുടെ താല്പര്യങ്ങൾക്കനുസരിച്ചുള്ള മെനു ചോദിച്ചു വാങ്ങാൻ സാധിക്കും.',
 cap_en="Vegetarian families don't need to worry about food on houseboats. You can request a specific veg menu in advance.",
 cap_mg='Veg family-ku houseboat-il food prashnam aagumo? Ila, veg menu mathramayum labhikkaam. Munkootti chodichu urappikkaam.')

duo('fdd217', 'kids_food', 'B', 'kitchen', 'കുട്ടികൾക്ക് എരിവ് കുറഞ്ഞ\nഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'രാജേഷേ, ഹൗസ്ബോട്ടിലെ ഭക്ഷണം കുട്ടികൾക്ക് കഴിക്കാൻ പറ്റുന്ന രീതിയിൽ കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, തീർച്ചയായും, എരിവ് കുറഞ്ഞ വിഭവങ്ങൾ വേണമെന്ന് നേരത്തെ പറഞ്ഞാൽ മതി.'), ('A', 'A', 'അവർക്ക് മാത്രമായി വേറെ ഉണ്ടാക്കി തരുമോ?'), ('V', 'wide', 'അത് ഓരോ ബോട്ട് അനുസരിച്ചിരിക്കും. കുട്ടികൾക്ക് പ്രത്യേക ഭക്ഷണം വേണോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'പാൽ, മുട്ട അല്ലെങ്കിൽ ചെറിയ കുട്ടികൾക്കുള്ള കുറുക്ക് എന്നിവയുടെ കാര്യവും ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, കുട്ടികളുടെ കാര്യം നേരത്തെ പറഞ്ഞാൽ അവർക്കും യാത്ര ആസ്വദിക്കാം.')],
 'കുട്ടികളുടെ മെനു\nനേരത്തെ പറയൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ അവരുടെ ഭക്ഷണ കാര്യത്തിൽ ആശങ്ക വേണ്ട. എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെന്ന് ബുക്കിംഗ് സമയത്ത് തന്നെ ആവശ്യപ്പെടാം.',
 cap_en="Traveling with kids? Don't worry about spicy food. You can request mild meals or specific items for children when you book.",
 cap_mg='Kuttikalkku erivu kuranja food kittumo? Booking samayathu paranjal mathi. Special items undo ennum chodikkam.')

duo('fdd219', 'veg_family', 'A', 'weddinghall', 'ഹൗസ്ബോട്ട് മെനു മാറ്റാൻ\nനമുക്ക് അവകാശമുണ്ടോ?', [('A', 'wide', 'ശരത്, ബോട്ടിൽ അവർ തരുന്ന ഭക്ഷണം തന്നെ കഴിക്കണം എന്നുണ്ടോ?'), ('V', 'V', 'കാവ്യേ, ഇല്ല, നമുക്ക് ഇഷ്ടമുള്ള ഡിഷ് വേണമെന്ന് ആവശ്യപ്പെടാം.'), ('A', 'A', 'അതിന് അവർ സമ്മതിക്കുമോ?'), ('V', 'wide', 'പലപ്പോഴും സാധിക്കും, പക്ഷേ അധികമായി എന്തെങ്കിലും വേണമെങ്കിൽ നേരത്തെ അറിയിക്കണം.'), ('V', 'V', 'ചില വിഭവങ്ങൾക്ക് കൂടുതൽ സമയം വേണ്ടിവരും, അതുകൊണ്ട് ബുക്കിംഗ് സമയത്ത് തന്നെ ചോദിക്കണം.'), ('A', 'wide', 'ഇത് എന്റെ ആ സുഹൃത്തിന് കൂടി അയച്ചു കൊടുക്കാം, അവൻ ഫുഡി ആണ്.')],
 'ഈ ഫുഡി\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ നിങ്ങൾക്ക് ഇഷ്ടമുള്ള വിഭവങ്ങൾ ആവശ്യപ്പെടാൻ സാധിക്കുമെന്ന് അറിയാമോ? കൂടുതൽ വിവരങ്ങൾക്കായി ഈ വീഡിയോ നിങ്ങളുടെ ഫുഡി സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Did you know you can request your favorite dishes on a houseboat? Send this to your foodie friend who is planning a trip.',
 cap_mg='Houseboat-il ishtamulla food chodikkaam. Ee video food ishtamulla koottukaaranu ayachu kodukku.')

