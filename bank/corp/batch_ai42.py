# corp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd175', 'startup_team', 'A', 'jetty', 'ഇൻവോയ്സ് വേണോ? മുൻപേ പറയാറുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ഓഫീസ് ട്രിപ്പ് ബുക്ക് ചെയ്യുമ്പോൾ ഇൻവോയ്സ് വേണം.'), ('V', 'V', 'ഫാത്തിമാ, ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് അത് എഴുതി പറയണം.'), ('A', 'A', 'ശേഷം ചോദിച്ചാൽ പ്രോബ്ലേമോ?'), ('V', 'wide', 'ലേറ്റായി ചോദിച്ചാൽ പ്രോബ്ലേം വരാം.'), ('V', 'V', 'വാട്ട്സ്ആപ്പിൽ മെസ്സേജ് ചെയ്ത് കോൺഫേം ചെയ്യാം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ മെസ്സേജ് ചെയ്യും.')],
 'ഇൻവോയ്സ് വേണോ\nമുൻപേ ചോദിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ട്രിപ്പിന് ഇൻവോയ്സ് വേണോ എന്ന് മറന്നാൽ പ്രോബ്ലേം. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് അത് എഴുതി പറയുന്നത് എത്ര വഴക്കമാണ്? നിങ്ങൾക്കിൻവോയ്സ് വേണോ എന്ന് പറയൂ.',
 cap_en='Do you need an invoice for your Alappuzha houseboat trip? Forgetting to ask before booking can cause issues. How essential is confirming billing details in writing? Do you need an invoice for your office trip?',
 cap_mg='Alappuzha houseboat trip-nu invoice venam ellon marnnaal problem. Book cheyyunnaathin munte athu ezhuthi parayanu edra vazhakamaanu? Ninge invoice venam ellon parayoo.')

duo('cpd178', 'award_trip', 'A', 'veranda', 'അവാർഡ് ട്രിപ്പിൽ ഇൻവോയ്സ് ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ബാലാ, അവാർഡ് വിൻണേഴ്സിനുള്ള യാത്രയിൽ ഇൻവോയ്സ് വേണോ?'), ('V', 'V', 'ശാന്തേ, വേണം. മുൻപേ അത് എഴുതി പറയണം.'), ('A', 'A', 'എന്തുകൊണ്ട് മുൻപേ പറയണം?'), ('V', 'wide', 'ശേഷം ചോദിച്ചാൽ പ്രോബ്ലേം വരാം.'), ('V', 'V', 'വാട്ട്സ്ആപ്പിൽ മെസ്സേജ് ചെയ്ത് കോൺഫേം ചെയ്യാം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ മെസ്സേജ് ചെയ്യും.')],
 'അവാർഡ് ട്രിപ്പ്\nഇൻവോയ്സ് മറക്കരുത്', topics.CTAS['corp'][0], theme='new',
 cap_ml='അവാർഡ് വിൻണേഴ്സിനുള്ള ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഇൻവോയ്സ് വേണോ? മുൻപേ അത് എഴുതി പറയുന്നത് എത്ര വഴക്കമാണ്? നിങ്ങൾക്കിത് ചെയ്യാൻ കഴിഞ്ഞോ?',
 cap_en='Do winners need an invoice for their Alappuzha houseboat trip? How important is confirming this in writing beforehand? Did you manage to handle the billing for your award trip?',
 cap_mg='Award winners-nu alleAlappuzha houseboat yaatra-il invoice venam? Munte athu ezhuthi parayanu edra vazhakamaanu? Ninge ithu cheyyaan kazhinjao?')

duo('cpt179', 'hr_planner', 'B', 'home', '3 കാര്യം: ഹെഡ്കൗണ്ട് കൃത്യമാക്കി', [('A', 'wide', 'അരുണേ, ടീം ഔട്ടിംഗിൽ ആളുകളുടെ എണ്ണം എങ്ങനെ പറയണം?'), ('V', 'V', 'സ്നേഹേ, കൃത്യമായ എണ്ണം അവസാന തീരുമാനം വരെ പറയൂ.'), ('A', 'A', 'എന്തുകൊണ്ട് അത് പ്രധാനം?'), ('V', 'wide', 'ആളുകൾ കൂടുതലായാൽ ബുദ്ധിമുട്ട് വരാം.'), ('V', 'V', 'വാട്ട്സ്ആപ്പിൽ എഴുത്തായി കോൺഫേം ചെയ്യാം.'), ('A', 'wide', 'ഞാൻ എഴുത്തായി ചോദിക്കും.')],
 'ഹെഡ്കൗണ്ട് കൃത്യം\nഎഴുത്തായി കോൺഫേം', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ട്രിപ്പിന് ആളുകളുടെ എണ്ണം കൃത്യമായി പറയുന്നത് എത്ര വഴക്കമാണ്? ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ നിങ്ങൾ എന്ത് ചെയ്യും? ആളുകളുടെ എണ്ണം കൃത്യമായി ചോദിച്ചോ?',
 cap_en='How important is stating the exact headcount for your Alappuzha houseboat trip? What will you do while planning your team outing? Did you confirm the headcount accurately?',
 cap_mg='Alappuzha houseboat trip-nu aalukiude ennathu krrthyamaagi parayanu edra vazhakamaanu? Team outing plan cheyyumbol ninge enna cheyyum? Aalukiude ennathu krrthyamaagi chodiikkao?')
