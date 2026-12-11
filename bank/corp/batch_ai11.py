# corp: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd050', 'award_trip', 'A', 'beach', 'അവാർഡ് ട്രിപ്പ് എന്ത് ചോദിക്കണം', [('A', 'wide', 'നിഖിലേ, A: അവാർഡ് ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ എന്തു വിവരങ്ങൾ വേണം?'), ('V', 'V', 'ദിവ്യേ, B: ആദ്യത്തെ ചോദ്യമൊക്കെ?'), ('A', 'A', 'A: ദിനം, ഹെഡ്\u200cകൗണ്ട്, ഭക്ഷണം, ആക്റ്റിവിറ്റി, ഏക കോൺടാക്ട്, ഇൻവോയ്\u200cസ്, ബോർഡിംഗ്, റിപ്പോർട്ട് സമയം വാട്ട്സ്ആപ്പ്‑ൽ ചോദിക്കുക.'), ('V', 'wide', 'B: എല്ലാം എഴുതി ഉറപ്പാക്കൂ.')],
 'അവാർഡ് ട്രിപ്പ് സ്മൂത്ത്\nവിവരം കൈപ്പറ്റൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് ട്രിപ്പ് പ്ലാനിംഗ് ചെയ്യുമ്പോൾ ദിനം, ആളുകളുടെ എണ്ണം, ഭക്ഷണം, ആക്റ്റിവിറ്റി, കോൺടാക്ട്, ഇൻവോയ്\u200cസ്, ബോർഡിംഗ്, റിപ്പോർട്ട് സമയം വാട്ട്സ്ആപ്പ്‑ൽ ചോദിക്കുക. ഇതോടെ പ്രശ്നമില്ല. നിങ്ങളുടെ അവാർഡ് ട്രിപ്പ് എളുപ്പമാകുമോ?',
 cap_en='When planning an award trip, ask day, headcount, food, activity, contact, invoice, boarding, reporting time on WhatsApp. No issues. Will your award trip be easy?',
 cap_mg='Award trip plan cheyyumbol day, headcount, food, activity, contact, invoice, boarding, reporting time WhatsApp-il chodikkuka. Problems illa. Trip easy aakumo?')

