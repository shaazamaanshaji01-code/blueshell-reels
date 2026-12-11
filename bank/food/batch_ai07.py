# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd032', 'veg_family', 'A', 'houseboat', 'വെജ് എന്ന് കരുതി\nബോട്ട് ബുക്ക് ചെയ്തോ?\nമെനു വേറേയാകാം', [('A', 'wide', 'ബൈജൂ, എല്ലാവർക്കും വെജിറ്റേറിയൻ ആവശ്യമാണ്, പക്ഷേ ബോട്ടിൽ മീൽ ഉണ്ടോ എന്ന് ചോദിച്ചിട്ടില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തുകൊണ്ട് ഇത് ഏറെ പ്രധാനപ്പെട്ട കാര്യമാണെന്ന് നിങ്ങൾക്ക് വായിച്ചു മനസ്സിലായില്ലേ?'), ('A', 'A', 'വെജ് മാത്രം വേണം എന്ന് വാട്സാപ്പിൽ എഴുതി അയക്കുക, എഴുത്തിൽ വാക്കുകൾ ഉറപ്പിക്കുക.'), ('V', 'wide', 'മൗനം അല്ല, എഴുത്ത് മാത്രം ഉറപ്പിന്റെ മാർഗ്ഗം.')],
 'എഴുത്ത് ഉറപ്പ്\nമൗനം അപകടം', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ വ്യവഹാരങ്ങൾ വാട്സാപ്പിലാണെങ്കിലും, ഭക്ഷണ പരിധികൾ എഴുത്തിൽ ഉറപ്പിക്കണം. വെജ് മാത്രം വേണം എന്ന് വ്യക്തമാക്കി അയയ്ക്കുക. നിങ്ങളുടെ കുടുംബത്തിന് എങ്ങനെ ഭക്ഷണം വേണം?',
 cap_en='Houseboat arrangements are often via WhatsApp, but food restrictions must be in writing. Clearly state if you need only veg meals. What does your family need for the trip?',
 cap_mg='Houseboat arrangements often via WhatsApp, but food restrictions must be in writing. Clearly state if you need only veg meals. What does your family need for the trip?')

duo('fdd033', 'kids_food', 'A', 'home', 'കുട്ടിക്ക് എരിവ് വേണ്ട?\nബോട്ടിൽ മെനു ചോദിച്ചോ?\nഅല്ലെങ്കിൽ വിഷമം', [('A', 'wide', 'അരുണേ, കുഞ്ഞുങ്ങൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണം, പക്ഷേ ബോട്ടിൽ അത് ലഭിക്കുമോ എന്ന് അറിയില്ല.'), ('V', 'V', 'സ്നേഹേ, എന്തുകൊണ്ട് ഇത് ഒരു പ്രശ്നമാകും? എല്ലാ ബോട്ടിലും കുട്ടികൾക്കുള്ള പ്രത്യേക മെനു ഉണ്ടാകണമെന്നില്ല.'), ('A', 'A', 'കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണം എന്ന് ബോട്ടിൽ നിന്ന് ചോദിക്കുക, മറുപടി എഴുത്തിൽ വാങ്ങുക.'), ('V', 'wide', 'എഴുത്ത് മറുപടി കിട്ടിയാൽ തന്നെ ആശ്വസിക്കാം.')],
 'എഴുത്ത് മറുപടി\nആശ്വാസം', topics.CTAS['food'][0], theme='crm',
 cap_ml='കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണ്ടതായാൽ, അത് ബോട്ടിൽ ചോദിക്കുന്നത് അത്യാവശ്യമാണ്. മറുപടി എഴുത്തിൽ വാങ്ങുന്നത് ഭരണപരമായ ആശ്വാസം നൽകും. നിങ്ങളുടെ കുട്ടികൾക്ക് എന്ത് ഭക്ഷണം ഇഷ്ടമാണ്?',
 cap_en='If kids need non-spicy food, asking the boat is essential. Getting the answer in writing provides peace of mind. What food do your kids prefer?',
 cap_mg='If kids need non-spicy food, asking the boat is essential. Getting the answer in writing provides peace of mind. What food do your kids prefer?')

duo('fdd034', 'first_kerala_meal', 'A', 'jetty', 'കേരള ഭക്ഷണം ആദ്യമായി\nഅനുഭവിക്കുന്നു?\nഎന്ത് മെനു ഉണ്ടാകും?', [('A', 'wide', 'അജ്മലേ, കേരള ഭക്ഷണം ആദ്യമായി ട്രൈ ചെയ്യാൻ പോകുന്നു, പക്ഷേ എന്ത് മെനു ഉണ്ടാകും എന്ന് അറിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, അത് എങ്ങനെ അറിയും? ബോട്ടിൽ നിന്ന് മെനു ചോദിക്കുക, ലഭ്യത വ്യക്തമാക്കുക.'), ('A', 'A', 'എന്നാൽ ഓരോ ദിവസവും മെനു വ്യത്യാസപ്പെടാം, അതുകൊണ്ട് ചോദിക്കുന്നത് അത്യാവശ്യമാണ്.'), ('V', 'wide', 'ചോദിക്കാതെ തീരുമാനിക്കരുത്.')],
 'ചോദിക്കാതെ\nതീരുമാനിക്കരുത്', topics.CTAS['food'][0], theme='crm',
 cap_ml='കേരള ഭക്ഷണം ആദ്യമായി ട്രൈ ചെയ്യാൻ പോകുന്നവർക്ക്, മെനു ചോദിക്കുന്നത് അത്യാവശ്യമാണ്. ഓരോ ദിവസവും മെനു വ്യത്യാസപ്പെടാം. നിങ്ങൾക്ക് ഏത് കേരള വിഭവം ഇഷ്ടമാണ്?',
 cap_en='For those trying Kerala food for the first time, asking about the menu is essential. Menus vary by day. Which Kerala dish do you prefer?',
 cap_mg='For those trying Kerala food for the first time, asking about the menu is essential. Menus vary by day. Which Kerala dish do you prefer?')

duo('fdt035', 'veg_family', 'B', 'sunset', '3 കാര്യം:\nവെജ് ബുക്കിംഗിൽ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ലിജോ, വെജിറ്റേറിയൻ ബുക്കിംഗ് ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക.'), ('V', 'V', 'രശ്മീ, എന്തൊക്കെ? ഒന്ന്, വെജ് മാത്രം വേണം എന്ന് എഴുത്ത്. രണ്ട്, കുട്ടികൾക്ക് എരിവില്ലാത്തത്. മൂന്ന്, അലർജി കാര്യങ്ങൾ.'), ('A', 'A', 'ഇവയെല്ലാം വാട്സാപ്പിൽ അയയ്ക്കുക, മറുപടി എഴുത്തിൽ വാങ്ങുക.'), ('V', 'wide', 'എഴുത്ത് ഉറപ്പ്, യാത്ര സുരക്ഷിതം.')],
 'എഴുത്ത് ഉറപ്പ്\nയാത്ര സുരക്ഷിതം', topics.CTAS['food'][0], theme='tip',
 cap_ml='വെജിറ്റേറിയൻ ബുക്കിംഗ് ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക: എഴുത്ത്, കുട്ടികളുടെ ഭക്ഷണം, അലർജി. ഇവയെല്ലാം വാട്സാപ്പിൽ അയയ്ക്കുക. നിങ്ങൾക്ക് ഏത് ഭക്ഷണം ഇഷ്ടമാണ്?',
 cap_en="When booking veg, note 3 things: written confirmation, kids' food, allergies. Send these via WhatsApp. What food do you prefer?",
 cap_mg="When booking veg, note 3 things: written confirmation, kids' food, allergies. Send these via WhatsApp. What food do you prefer?")

duo('fdd036', 'seafood_lover', 'B', 'beach', 'കരിമീൻ കിട്ടും എന്ന്\nകരുതി ബുക്ക് ചെയ്തോ?\nഅത് തെറ്റായ അനുമാനം', [('A', 'wide', 'നിഖിലേ, കരിമീൻ കിട്ടും എന്ന് കരുത്ത് ബുക്ക് ചെയ്തു, പക്ഷേ ആ ദിവസം മെനുവിലില്ലായിരുന്നു.'), ('V', 'V', 'ദിവ്യേ, അത് എന്തുകൊണ്ടാണെന്ന് അറിയണമോ? ഓരോ ദിവസവും മെനു വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'എന്നാൽ ബോട്ടിൽ നിന്ന് മെനു ചോദിക്കുക, ലഭ്യത വ്യക്തമാക്കുക.'), ('V', 'wide', 'ചോദിക്കാതെ തീരുമാനിക്കരുത്.')],
 'ചോദിക്കാതെ\nതീരുമാനിക്കരുത്', topics.CTAS['food'][0], theme='crm',
 cap_ml='കരിമീൻ കിട്ടും എന്ന് കരുതി ബുക്ക് ചെയ്താൽ, മെനു വ്യത്യാസപ്പെടാൻ സാധ്യതയുണ്ട്. ബോട്ടിൽ നിന്ന് മെനു ചോദിക്കുന്നത് അത്യാവശ്യമാണ്. നിങ്ങൾക്ക് ഏത് മത്സ്യം ഇഷ്ടമാണ്?',
 cap_en='If you book expecting karimeen, the menu might vary. Asking the boat about the menu is essential. What fish do you prefer?',
 cap_mg='If you book expecting karimeen, the menu might vary. Asking the boat about the menu is essential. What fish do you prefer?')

