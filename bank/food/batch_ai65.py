# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd310', 'veg_family', 'B', 'houseboat', 'വെജ് മാത്രം കഴിക്കുന്ന ഞങ്ങൾ\nഹൗസ്ബോട്ടിൽ എന്ത് കഴിക്കും?', [('A', 'wide', 'ബൈജൂ, വെജ് മാത്രം കഴിക്കുന്ന ഞങ്ങൾ ഹൗസ്ബോട്ടിൽ എന്ത് കഴിക്കും?'), ('V', 'V', 'ലക്ഷ്മീ, മെനു ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'ഞങ്ങൾക്ക് വെജ് ഭക്ഷണം ഉറപ്പാക്കാൻ എന്ത് വേണം?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ചോദിച്ചു വാങ്ങി എഴുതി വാങ്ങണം.'), ('V', 'V', 'അല്ലെങ്കിൽ ഇഷ്ടമുള്ള വിഭവങ്ങൾ കിട്ടാതെ ബുദ്ധിമുട്ടേണ്ടി വരും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഇത് ചോദിച്ചു ഉറപ്പാക്കാം.')],
 'വെജ് മെനു മുൻകൂട്ടി ചോദിക്കൂ\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപ് മെനു ചോദിക്കണം. വെജ് ഭക്ഷണം ലഭിക്കുമോ എന്ന് എങ്ങനെ ഉറപ്പാക്കാം? നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Veg families must check the menu before booking an Alleppey houseboat. How to ensure veg food? Share your thoughts.',
 cap_mg='Veg families houseboattil booking-nu munpu menu chodikkanam. Veg food kittumo ennu engane urappaakkam? Opinion parayoo.')
