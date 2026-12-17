# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt236', 'veg_family', 'A', 'home', '3 കാര്യം: വെജ് ഫാമിലിക്ക് ഭക്ഷണം', [('A', 'wide', 'അരുണേ, വെജ് ഫാമിലിക്ക് ബോട്ടിൽ ഭക്ഷണം കിട്ടും. 3 കാര്യം എന്താണ്?'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്: വെജ് റിക്വസ്റ്റ് വാട്ട്സ്ആപ്പിൽ എഴുതി അയക്കൂ.'), ('A', 'A', 'രണ്ട് എന്താണ്?'), ('V', 'wide', 'രണ്ട്: ഏതൊക്കെ വിഭവങ്ങൾ ഉണ്ടെന്ന് ചോദിക്കൂ.'), ('V', 'V', 'മൂന്ന്: മിസ്ഫുഡ് തിരിച്ചറിയാൻ എഴുത്ത് ആവശ്യമാണ്.'), ('A', 'wide', 'ശരി, ഈ 3 കാര്യം ചെയ്യാം.')],
 'എഴുതി വാങ്ങൂ\nഭക്ഷണം സമാധാനം', topics.CTAS['food'][0], theme='tip',
 cap_ml='വെജ് ഫാമിലിക്ക് ബോട്ടിൽ ഭക്ഷണം കിട്ടാൻ 3 കാര്യം മതി. വെജ് റിക്വസ്റ്റ് എഴുതി അയക്കുക, വിഭവങ്ങൾ ചോദിക്കുക, എഴുത്ത് വാങ്ങുക. നിങ്ങളുടെ ഫാമിലിക്ക് ഇത് അറിയിക്കേണ്ടതുണ്ടോ?',
 cap_en='For veg families to get food on a boat, 3 things are enough. Send your veg request in writing, ask about dishes, and get it in writing. Do you need to inform your family about this?',
 cap_mg='Veg family-ku bottil bhashanam kittuna 3 karyam mathi. Veg request elluthi ayukku, vibhavangal chodikku, elluthi vanguku. Ninge family-ku idu ariyikkenda undo?')

