# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd111', 'save_the_date', 'B', 'sunset', 'സേവ് ദി ഡേറ്റ് ഷൂട്ട് എപ്പോൾ ചെയ്യണം?', [('A', 'wide', 'ലിജോ, സമയം തെറ്റിയാൽ ഭംഗി കുറയും.'), ('V', 'V', 'രശ്മീ, ഏത് സമയത്താണ് നല്ലത്?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് സമയം ചോദിക്കൂ.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ നേടുക.')],
 'ശരിയായ സമയം\nകണ്ടെത്തുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ട് ചെയ്യുമ്പോൾ സമയം വളരെ പ്രധാനം. ഓപ്പറേറ്ററോട് സംസാരിച്ച് സമയം തീരുമാനിക്കുക.',
 cap_en='When should you do a save-the-date shoot? Timing is everything. Discuss with the operator.',
 cap_mg='Save the date shoot cheyyumbol samayam valare pradhanam. Operator-odu samsaarichu samayam theerumaanikkuka.')
