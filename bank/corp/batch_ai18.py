# corp: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd082', 'award_trip', 'A', 'ferry', 'അവാർഡ് ട്രിപ്പ് മുൻപ് ചോദിക്കേണ്ടത്?', [('A', 'wide', 'ടോണീ, അവാർഡ് ട്രിപ്പ് ബുക്ക് ചെയ്യുന്നതിനു മുൻപ്, എന്തു ചോദിക്കണം?'), ('V', 'V', 'മീരേ, പ്ലാൻ ശരിയായി നടക്കണം എന്ന് ആഗ്രഹമുണ്ടോ?'), ('A', 'A', 'ദിവസം, ഹെഡ്\u200cകൗണ്ട്, ഭക്ഷണം, സിംഗിൾ കോൺടാക്റ്റ്, ഇൻവോയ്\u200cസ്, ബോർഡിംഗ് പോയിന്റ്, സമയം വാട്ട്സ്ആപ്പ് ൽ ഉറപ്പാക്കൂ.'), ('V', 'wide', 'എഴുത്തിൽ ഉറപ്പ്, പ്രശ്നം ഇല്ല.')],
 'വിസ്മയം ഉറപ്പായി\nട്രിപ്പ് സ്മൂത്ത്', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് ട്രിപ്പ് മുൻപ് ചോദിക്കേണ്ട പ്രധാന ചോദ്യങ്ങൾ ഇതാണ്. എല്ലാം വാട്ട്സ്ആപ്പ് വഴി ഉറപ്പാക്കൂ. ഇത് നിങ്ങളെ സഹായിക്കുമോ?',
 cap_en='These are the key pre‑trip questions for an award journey. Confirm via WhatsApp. Does this help you?',
 cap_mg='Award trip munpe key questions ivide. WhatsApp il urappakkuka. Ith helpful ano?')
