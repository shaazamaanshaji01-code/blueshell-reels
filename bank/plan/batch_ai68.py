# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('plt343', 'train_arrival', 'B', 'railway', '3 കാര്യം: റെയിൽവേ സ്റ്റേഷനിൽ എത്തിയാൽ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ ഇറങ്ങി നേരെ ബോട്ട് യാത്രയ്ക്ക് പോകാമോ?'), ('V', 'V', 'ഷീബേ, ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷൻ ഉണ്ട്.'), ('A', 'A', 'സ്റ്റേഷനിൽ നിന്ന് ബോട്ടിന്റെ അടുത്ത് എത്താൻ?'), ('V', 'wide', 'ആകെയുള്ള ലഗ്ഗേജ് കൈകാര്യം ചെയ്യാൻ സമയം വേണം.'), ('V', 'V', 'ബോട്ടിന്റെ ചെക്ക് ഇൻ സമയം അറിഞ്ഞു മാത്രം എത്തുക.'), ('A', 'wide', 'ചെക്ക് ഇൻ സമയം ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ട്രെയിൻ യാത്രയ്ക്ക് ശേഷം\nസമയം പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ട്രെയിൻ വഴി ആലപ്പുഴ എത്തുമ്പോൾ ബോട്ട് യാത്രയ്ക്ക് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Important tips to plan your houseboat trip after arriving at Alappuzha railway station by train.',
 cap_mg='Train vazhi Alappuzha ethumbol boat yatrakku munpu arinjirikkenda pradhana karyangal.')
