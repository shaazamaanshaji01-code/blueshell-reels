# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt065', 'monsoon_lover', 'B', 'homestay', '3 കാര്യം: മഴക്കാല യാത്ര', [('A', 'wide', 'ജോമോനേ, മഴക്കാല യാത്രയിൽ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ടീനേ, കാലാവസ്ഥ പ്രവചനം നോക്കാറുണ്ടോ?'), ('A', 'A', 'എസി സമയവും റൂട്ടും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങുക.')],
 '3 പ്രധാന കാര്യം\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['season'][1], theme='tip',
 cap_ml='മഴക്കാല യാത്രയ്ക്ക് മുൻപ് കാലാവസ്ഥ നോക്കുക, റൂട്ടും സമയവും ചോദിക്കുക, എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങുക. ഈ ടിപ്സ് നിങ്ങൾക്ക് ഇഷ്ടപ്പെട്ടോ?',
 cap_en='Three things for monsoon travel: check weather, ask for timings, and get everything in writing. Did you find this useful?',
 cap_mg='Mazhakkala yathraykku munpu kalavastha nokkuka, routum samayavum chodikkuka, ella karyangalum ezhuthi vanguka. Ee tips ningalkku ishtappetto?')

