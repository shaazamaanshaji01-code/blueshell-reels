# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd111', 'first_timer_route', 'A', 'balcony', 'വെമ്പനാട് കായൽ കാണാൻ ആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'വിവേക്, വലിയ കായലും തോടുകളും ഒരുപോലെ കാണാമോ?'), ('V', 'V', 'അമ്മൂ, എല്ലാ റൂട്ടും എല്ലാവർക്കും ഒരേപോലെയാണോ?'), ('A', 'A', 'അതല്ല, ബോട്ടിന്റെ സ്വഭാവം അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ഏതൊക്കെ മേഖലകൾ സന്ദർശിക്കുമെന്ന് ചോദിക്കുക.')],
 'മേഖലകൾ ചോദിക്കുക\nവാട്സാപ്പിൽ നേടുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='വെമ്പനാട് കായലും ഇടുങ്ങിയ തോടുകളും ഒരു യാത്രയിൽ കാണാൻ റൂട്ട് പ്രധാനമാണ്. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കാമോ?',
 cap_en='Covering both Vembanad lake and canals depends entirely on your chosen route. Will you share this with your group?',
 cap_mg='Vembanad kayalum thodukalum kanan route chodhichu manasilakkanam. Idhu friendinu send cheyyumo?')

