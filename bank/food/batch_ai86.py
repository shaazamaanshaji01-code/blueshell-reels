# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd394', 'first_kerala_meal', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ ഭക്ഷണം കിട്ടും?\nഇതറിയാതെ ബുക്ക് ചെയ്യരുത്', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിലെ ഒരു ദിവസത്തെ യാത്രയിൽ എന്തൊക്കെ ഭക്ഷണമാണ് നമുക്ക് കിട്ടുക?'), ('V', 'V', 'ലക്ഷ്മീ, സാധാരണയായി ഉച്ചഭക്ഷണം, വൈകുന്നേരത്തെ ചായ, അത്താഴം, പ്രഭാതഭക്ഷണം എന്നിവ ഉണ്ടാകും.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ വിഭവങ്ങൾ ഉണ്ടാകുമെന്ന് നേരത്തെ അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും, കേരള ഊണാണ് പൊതുവെ വിളമ്പാറുള്ളത്.'), ('V', 'V', 'മീൻ കറിയും പച്ചക്കറി വിഭവങ്ങളും ചോറും ഒക്കെ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'അപ്പോൾ മെനുവിനെ കുറിച്ച് വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ചോദിക്കുന്നത് നന്നായിരിക്കും അല്ലെ?')],
 'മെനു നേരത്തെ ചോദിച്ചു\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിലെ ഭക്ഷണത്തെക്കുറിച്ച് കൂടുതൽ അറിയണോ? ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും. നിങ്ങൾ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് മെനു ചോദിച്ചു മനസ്സിലാക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a houseboat trip and wondering about the food? Menus vary by boat and day. Always ask for the menu in writing before booking. Comment for more info.',
 cap_mg='Houseboat-il enthokke food kittum ennu ariyamo? Menu oro boat-ilum vyathyastham aayirikkum. Booking-nu munpu menu chodichu manassilaakkuka. Kooduthal ariyan comment cheyyoo.')
