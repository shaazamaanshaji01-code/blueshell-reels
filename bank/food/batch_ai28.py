# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt137', 'seafood_lover', 'A', 'hotellobby', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ ഫുഡ് കിട്ടും?', [('A', 'wide', 'ജെയ്സൺ, യാത്രയ്ക്ക് മുൻപ് അറിയേണ്ട പ്രധാന കാര്യം.'), ('V', 'V', 'നീതൂ, ഏതൊക്കെ മീൻ വിഭവങ്ങൾ ലഭിക്കും?'), ('A', 'A', 'ഓരോ ബോട്ടിലെയും മെനു വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കുക.')],
 'ഫുഡ് വിവരങ്ങൾ,\nചോദിച്ചു ഉറപ്പാക്കുക.', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിൽ എന്ത് ഭക്ഷണം കിട്ടും എന്ന് യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക. മെനു ബോട്ട് അനുസരിച്ച് മാറും. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Ask what food is available on the houseboat before your trip. Menus vary by boat. When is your next trip planned?',
 cap_mg='Houseboat-il enthu food kittum ennu yathraykku munpu chodikkuka. Menu boat anusarichu marum. When is your next backwater trip?')

