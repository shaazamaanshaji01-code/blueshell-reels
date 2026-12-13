# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd175', 'girls_trip', 'A', 'veranda', 'ഫ്രണ്ട്സ് ഗാംഗിന് ഹൗസ്ബോട്ട് കിട്ടുമോ?', [('A', 'wide', 'ബാലാ, സുഹൃത്തുക്കൾ ഒന്നിച്ച് പോകാൻ നോക്കുമ്പോൾ.'), ('V', 'V', 'ശാന്തേ, ബോട്ടിന്റെ നിയമങ്ങൾ ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിനും ഓരോ നിബന്ധനകളുണ്ട്.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nയാത്ര ചെയ്യുക.', topics.CTAS['group'][0], theme='faq',
 cap_ml='പെൺകുട്ടികളുടെ സംഘം യാത്ര പോകുമ്പോൾ ബോട്ടിന്റെ നിയമങ്ങളെക്കുറിച്ച് കൃത്യമായ ധാരണ ഉണ്ടായിരിക്കണം.',
 cap_en='Friends groups should always check the specific rules of the houseboat before making plans.',
 cap_mg='Friends group trip pokumbol boat-inte rules engane anennu munpute chodhichu manasilakkuka.')
