# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld055', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ യാത്രയിൽ പ്ലാൻ തെറ്റാറുണ്ടോ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ വൈകിയെത്താൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഷീബേ, ബോട്ട് യാത്രയ്ക്ക് ഇത് ബാധകമോ?'), ('A', 'A', 'സമയം പലപ്പോഴും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'എല്ലാം ചോദിച്ചുറപ്പിച്ച് പ്ലാൻ ചെയ്യുക.')],
 'ട്രെയിൻ സമയം\nമുൻകൂട്ടി നോക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ വഴി വരുമ്പോൾ സമയം മാറാൻ സാധ്യതയുണ്ട്. ബോട്ട് യാത്രയ്ക്ക് മുമ്പ് കാര്യങ്ങൾ ചോദിച്ചറിയൂ.',
 cap_en='Times can change when coming by train. Ask about details before the boat trip.',
 cap_mg='Train vazhi varumboal samayam maran sadhyatayundu. Boat yatrakku mumbu karyangal chodichariyoo.')

duo('pld059', 'airport_arrival', 'B', 'office', 'എയർപോർട്ട് യാത്രാ പ്ലാൻ തെറ്റാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, എയർപോർട്ടിൽ നിന്ന് വരുമ്പോൾ.'), ('V', 'V', 'നേഹേ, യാത്രാ സമയം കൃത്യമായി കിട്ടുമോ?'), ('A', 'A', 'ഡ്രൈവിംഗ് സമയം മാറാൻ ഇടയുണ്ട്.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'യാത്രാ സമയം\nവ്യത്യാസപ്പെടാം', topics.CTAS['plan'][0], theme='new',
 cap_ml='എയർപോർട്ടിൽ നിന്ന് വരുമ്പോൾ യാത്രാ സമയം മാറാം. വാട്സാപ്പിൽ ചോദിച്ച് പ്ലാൻ ചെയ്യുക.',
 cap_en='Travel time from the airport can vary. Plan by asking on WhatsApp.',
 cap_mg='Airport-il ninnu varumboal yatra samayam maram. WhatsApp-il chodichu plan cheyyuka.')
