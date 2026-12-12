# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd091', 'offsite_day', 'B', 'veranda', 'ഓഫ്സൈറ്റ് ഡേ സമയം തെറ്റാറുണ്ടോ?', [('A', 'wide', 'ബാലാ, ബോർഡിംഗ് പോയിന്റിൽ ആളുകൾ വൈകാറുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാവരെയും ഒരേ സമയം അറിയിക്കാറുണ്ടോ?'), ('A', 'A', 'റിപ്പോർട്ടിംഗ് സമയം കൃത്യമായി നൽകുക.'), ('V', 'wide', 'സമയം പാലിച്ചാൽ യാത്ര സുഖകരമാകും.')],
 'കൃത്യമായ സമയം\nയാത്ര സൂപ്പർ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് സമയവും എല്ലാവർക്കും കൃത്യമായി നൽകുക. സമയം തെറ്റാതെ നോക്കുക. നിങ്ങളുടെ ഓഫീസിൽ ഓഫ്സൈറ്റ് ഉണ്ടാകാറുണ്ടോ?',
 cap_en='Provide exact boarding points and reporting times for everyone on offsite days. Ensure timely arrival. Does your office have offsites?',
 cap_mg='ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് സമയവും എല്ലാവർക്കും കൃത്യമായി നൽകുക. സമയം തെറ്റാതെ നോക്കുക. നിങ്ങളുടെ ഓഫീസിൽ ഓഫ്സൈറ്റ് ഉണ്ടാകാറുണ്ടോ?')
