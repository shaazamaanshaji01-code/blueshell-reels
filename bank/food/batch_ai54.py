# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd252', 'veg_family', 'A', 'houseboat', 'വെജ് മാത്രം കഴിക്കുന്ന ഞങ്ങൾ', [('A', 'wide', 'ബൈജൂ, ഞങ്ങളുടെ ഫാമിലി വെജ് മാത്രമാണ്. ബോട്ടിൽ എന്തുണ്ട്?'), ('V', 'V', 'ലക്ഷ്മീ, മെനു ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('A', 'A', 'അതെങ്കിൽ ഞങ്ങൾക്ക് എങ്ങനെ ചോദിക്കണം?'), ('V', 'wide', 'വെജ് ഡിഷുകൾ ഉണ്ടോ എന്ന് വാട്ട്സ്ആപ്പിൽ ചോദിക്കൂ.'), ('V', 'V', 'ഉത്തരം ടെക്സ്റ്റായി ലഭിച്ചാൽ തന്നെ സംരക്ഷിതം.'), ('A', 'wide', 'രാവിലെ തന്നെ ഞങ്ങൾ ചോദിക്കാൻ പോകുന്നു.')],
 'വെജ് ഫാമിലിക്ക്\nഈ ടിപ്പ് സെയ്വ് ചെയ്യൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ വെജ് ഫാമിലിക്ക് ഭക്ഷണം എങ്ങനെ? മെനു ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും. വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് ഉത്തരം ലഭിച്ചാൽ തന്നെ സുരക്ഷിതം. നിങ്ങളുടെ ഫാമിലി വെജ് ആണോ?',
 cap_en='How do veg families eat on a houseboat? Menus vary by boat and day. Get the answer on WhatsApp for safety. Is your family vegetarian?',
 cap_mg='Hawsebooteil veg family ku bhakshanam engane? Menu boat nu divasathinnum anusari ke maaram. Whatsapp il chodich ottam labichchaa rannu surakshitham. Ninguude family veg aanoo?')

duo('fdd253', 'seafood_lover', 'B', 'canal', 'കരിമീൻ കിട്ടുമോ എന്ന് ചോദിക്കൂ', [('A', 'wide', 'സുനിലേ, കരിമീൻ ഫ്രൈ കഴിക്കാൻ ഞങ്ങൾ വന്നു.'), ('V', 'V', 'പ്രിയേ, കരിമീൻ ലോക്കൽ ഫേവറൈറ്റ്, പക്ഷേ മെനുമാറാം.'), ('A', 'A', 'എല്ലാ ദിവസവും ഒരേ മെനുണ്ടോ?'), ('V', 'wide', 'ഇല്ല. ബോട്ടിനും സീസണിനും അനുസരിച്ച് മാറും.'), ('V', 'V', 'ഈ ദിവസം കരിമീൻ ഉണ്ടോ എന്ന് ചോദിക്കൂ.'), ('A', 'wide', 'വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് ഉറപ്പുനോക്കുന്നു.')],
 'കരിമീൻ ഇഷ്ടം\nചോദിക്കാൻ മറക്കരുത്', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ കരിമീൻ കിട്ടുമോ? ഇത് ലോക്കൽ ഫേവറൈറ്റ് ആണെങ്കിലും മെനു മാറാം. ബോട്ടിനും സീസണിനും അനുസരിച്ച് വ്യത്യാസമുണ്ട്. ഈ ദിവസം കരിമീൻ ഉണ്ടോ എന്ന് ചോദിച്ചോ? നിങ്ങളുടെ ഫ്രണ്ട് കരിമീൻ ഇഷ്ടപ്പെടുന്നവനാണോ? അയാളെ റിമൈൻഡ് ചെയ്യൂ.',
 cap_en="Will you get karimeen on the houseboat? It's a local favorite but menus change. Differences depend on boat and season. Did you ask if karimeen is available today? Is your friend a karimeen lover? Remind him to ask.",
 cap_mg='Hawsebooteil karimeen kittumo? Ithu local favourite aanne kileem menu maaram. Boat nu season nu anusari ke vyathyasamundu. Ie divasam karimeen undo ennod chodichoo? Ninguude friend karimeen ishtapeduvannanano? Ayaale remind cheyyu.')

duo('fdd254', 'special_diet', 'A', 'sunset', 'അലർജിയുള്ളവർക്ക് ഭക്ഷണം', [('A', 'wide', 'ലിജോ, എനിക്ക് അലർജി ഉണ്ട്. ഭക്ഷണം സുരക്ഷിതമാണോ?'), ('V', 'V', 'രശ്മീ, അലർജിയുള്ളവർക്ക് പ്രത്യേകം ചോദിക്കണം.'), ('A', 'A', 'എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'wide', 'എന്താണ് അലർജി എന്ന് വാട്ട്സ്ആപ്പിൽ അറിയിക്കൂ.'), ('V', 'V', 'ഉത്തരം ടെക്സ്റ്റായി ലഭിച്ചാൽ സുരക്ഷിതം.'), ('A', 'wide', 'ഈ ടിപ്പ് ഉപയോഗിക്കാൻ പോകുന്നു.')],
 'അലർജിയുള്ളവർ\nഈ ടിപ്പ് പാലിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ അലർജിയുള്ളവർക്ക് ഭക്ഷണം സുരക്ഷിതമാണോ? അലർജിയുടെ വിവരം വാട്ട്സ്ആപ്പിൽ അറിയിച്ചാൽ മതി. ഉത്തരം ടെക്സ്റ്റായി ലഭിച്ചാൽ സുരക്ഷിതം. നിങ്ങളുടെ അലർജി ഏതാണ്?',
 cap_en='Is food safe for people with allergies on a houseboat? Just inform the allergy details on WhatsApp. Get the answer in text for safety. What is your allergy?',
 cap_mg='Hawsebooteil allergy ullavar ku bhakshanam surakshithamaano? Allergy udha vivaram whatsapp il arichchil mathi. Uttaram text aayi labichchaa rannu surakshitham. Ninguude allergy ethaan?')

duo('fdd255', 'first_kerala_meal', 'B', 'balcony', 'ആദ്യമായി കേരള ഊണ്', [('A', 'wide', 'വിവേക്, ആദ്യമായി കേരള ഊണ് കഴിക്കാൻ പോകുന്നു.'), ('V', 'V', 'അമ്മൂ, മെനു ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('A', 'A', 'എന്തൊക്കെ ഉണ്ടാകും എന്ന് അറിയാമോ?'), ('V', 'wide', 'വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് മെനു അറിയാൻ.'), ('V', 'V', 'ഇഷ്ടമുള്ള വിഭവങ്ങൾ ചോദിക്കാം.'), ('A', 'wide', 'ഇന്ന് തന്നെ ഞങ്ങൾ ചോദിക്കും.')],
 'കേരള ഊണ്\nഇഷ്ടപ്പെടണം', topics.CTAS['food'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ ആദ്യമായി കേരള ഊണ് കഴിക്കാൻ പോകുന്നു? മെനു ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും. വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് മെനു അറിയാൻ. നിങ്ങൾക്ക് ഏത് വിഭവമാണ് ഇഷ്ടം?',
 cap_en='Going to eat Kerala meals for the first time on a houseboat? Menus vary by boat and day. Ask on WhatsApp to know the menu. Which dish do you like?',
 cap_mg='Hawsebooteil aadhyamaai Kerala noon kazikkaan pokunnu? Menu boat nu divasathinnum anusari ke maaram. Whatsapp il chodich menu arinaan. Ningu ku eth vibhavamano ishtam?')
