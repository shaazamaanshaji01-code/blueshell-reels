# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnt372', 'newly_married', 'A', 'beach', '3 കാര്യം: ഹണിമൂൺ ബോട്ട്', [('A', 'wide', 'നിഖിലേ, ഹണിമൂൺ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണോ?'), ('V', 'V', 'ദിവ്യേ, അതെ. സ്വകാര്യത, സൗകര്യം, റൂട്ട് എന്നിവ ചോദിക്കണം.'), ('A', 'A', 'എന്തുപെരുകൊണ്ട്?'), ('V', 'wide', 'ഓരോ ബോട്ടും വ്യത്യസ്തമാണ്. നിങ്ങളുടെ ആവശ്യം എഴുതി ചോദിക്കൂ.'), ('V', 'V', 'ലേഖനം കിട്ടിയില്ലെങ്കിൽ പ്രശ്നമാകാം.'), ('A', 'wide', 'ശരി, ഞങ്ങൾ ചോദിക്കാം.')],
 '3 കാര്യം ചോദിക്കൂ \nപ്രശ്നം ഇല്ലാതിരിക്കാം.', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ഹണിമൂൺ ബോട്ട് ബുക്കിംഗ് ചെയ്യുമ്പോൾ 3 കാര്യം ചോദിക്കുക: സ്വകാര്യത, സൗകര്യം, റൂട്ട്. ഓരോ ബോട്ടും വ്യത്യസ്തമാണ്. ലേഖനം കിട്ടിയാൽ മാത്രം ബുക്ക് ചെയ്യൂ.',
 cap_en='When booking a honeymoon boat, ask 3 things: privacy, facilities, route. Every boat is different. Book only if you get it in writing.',
 cap_mg='Honeymoon boat booking-il 3 karyam chodi: privacy, facilities, route. Orav boat-um vyathasama. Lekhanam kittiyil maram book cheyyu.')

