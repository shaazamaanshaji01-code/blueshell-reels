# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd228', 'veg_family', 'B', 'veranda', 'വെജ് മാത്രം കഴിക്കുന്ന ഫാമിലിക്ക്\nഭക്ഷണം റെഡിയാകുമോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങളുടെ കുടുംബത്തിൽ എല്ലാവരും വെജിറ്റേറിയൻ ആണ്. ബോട്ടിൽ അത് പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, തീർച്ചയായും, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമായി ബോട്ടിൽ നൽകാൻ സാധിക്കും.'), ('A', 'A', 'അതുകൊണ്ട് പ്രത്യേക പ്രായോഗിക ബുദ്ധിമുട്ടുകൾ ഉണ്ടാകില്ലല്ലോ?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്ത് തന്നെ നിങ്ങൾ വെജിറ്റേറിയൻ ആണെന്ന് വ്യക്തമായി പറയണം.'), ('V', 'V', 'മെനു വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങി അതിൽ നോൺ-വെജ് ഇല്ലെന്ന് ഉറപ്പ് വരുത്തുക.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, അങ്ങനെയെങ്കിൽ ധൈര്യമായി ബുക്ക് ചെയ്യാം.')],
 'വെജിറ്റേറിയൻ മെനു\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾക്ക് ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രത്യേക മെനു ആവശ്യപ്പെടാം. ബുക്കിംഗ് സമയത്ത് തന്നെ നിങ്ങളുടെ താല്പര്യം അറിയിക്കാൻ ശ്രദ്ധിക്കുക. വെജ് ഭക്ഷണം ലഭിക്കുമോ എന്ന കാര്യത്തിൽ ഇനിയും സംശയമുണ്ടോ?',
 cap_en='Vegetarian families can request specific menus on houseboats. Always inform your food preferences at the time of booking. Do you prefer only vegetarian food during your trips?',
 cap_mg='Veg family-kku houseboat-il prathyekam menu labhikkuo? Booking samayathu thanne veg food venam ennu parayanam. Food-ine kurichu kooduthal ariyanam ennu undo?')
