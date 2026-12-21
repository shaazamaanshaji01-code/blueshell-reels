# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd371', 'veg_family', 'B', 'veranda', 'വെജിറ്റേറിയൻ ഫാമിലിക്ക് ബോട്ടിൽ ഫുഡ്?', [('A', 'wide', 'ബാലാ, വെജിറ്റേറിയൻ കുടുംബങ്ങൾക്ക് ബോട്ടിലെ ഭക്ഷണം ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, ബുദ്ധിമുട്ടാകില്ല, എങ്കിലും ബുക്കിംഗിന് മുമ്പ് മെനു ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ മീൽസും വെജ് ആയിരിക്കുമോ?'), ('V', 'wide', 'അത് ഓരോ ബോട്ടിന്റെയും പാചകരീതിക്ക് അനുസരിച്ച് മാറും.'), ('V', 'V', 'അതുകൊണ്ട് വെജ് ഓപ്ഷനുകൾ ഉണ്ടെന്ന് എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ വാട്സാപ്പിൽ വെജ് മെനു ചോദിച്ചുറപ്പിക്കാം.')],
 'വെജ് മെനു കൃത്യമായി\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഭക്ഷണത്തെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ടത്. വാട്സാപ്പിൽ ചോദിക്കുക.',
 cap_en='Important food tips for vegetarian families planning an Alleppey houseboat trip. Check menu details on WhatsApp.',
 cap_mg='Veg family houseboat booking cheyyumbol food details ariyuka. WhatsApp-il munp thanne chodikkanam.')

