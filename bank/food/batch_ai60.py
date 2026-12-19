# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt292', 'veg_family', 'A', 'kitchen', '3 കാര്യം: വെജ് ഫുഡ് അറിയാൻ ഇത് ചെയ്യുക', [('A', 'wide', 'രാജേഷേ, വെജിറ്റേറിയൻ കുടുംബങ്ങൾക്ക് ഹൗസ്ബോട്ടിൽ ഭക്ഷണം എങ്ങനെയെന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'ബിന്ദൂ, ആദ്യം തന്നെ മീൽസ് വെജ് ആണോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'വെജ് കറികൾ ഏതൊക്കെയാണ് എന്ന് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, മറ്റെന്തെങ്കിലും ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ മുൻകൂട്ടി പറയണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഞാൻ ഇനി ബുക്കിംഗിന് മുൻപ് നോക്കാം.')],
 '3 കാര്യം ശ്രദ്ധിക്കുക\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. 3 കാര്യം: വെജ് ഫുഡ് അറിയാൻ ഇത് ചെയ്യുക',
 cap_en='3 things vegetarian families must check about food before booking an Alleppey houseboat.',
 cap_mg='3 karyam: Veg family houseboat food chodikkan eppozhum ee karyam cheyyuka.')

