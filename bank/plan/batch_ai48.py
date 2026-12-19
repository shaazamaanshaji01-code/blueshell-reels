# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('plt240', 'train_arrival', 'A', 'railway', '3 കാര്യം: ട്രെയിൻ ഇറങ്ങി നേരെ പോകാം?', [('A', 'wide', 'ദിനേശേ, റെയിൽവേ സ്റ്റേഷനിൽ എത്തിയാൽ ഉടൻ ബോട്ട് യാത്ര തുടങ്ങാമോ?'), ('V', 'V', 'ഷീബേ, ട്രെയിൻ സമയം നോക്കി വേണം ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യാൻ.'), ('A', 'A', 'ട്രെയിൻ വൈകിയാൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'യാത്രാവേളയിലെ ലഗ്ഗേജും മറ്റ് കാര്യങ്ങളും മുൻകൂട്ടി നോക്കണം.'), ('V', 'V', 'ആലപ്പുഴ സ്റ്റേഷനിൽ എത്തിയാൽ ബോട്ട് ബോർഡിംഗ് സമയം ചോദിച്ചറിയുക.'), ('A', 'wide', 'ഞാൻ ലഗ്ഗേജും സമയവും മുൻകൂട്ടി പ്ലാൻ ചെയ്തോളാം.')],
 'ട്രെയിൻ സമയം നോക്കി\nകൃത്യമായി പ്ലാൻ ചെയ്യുക.', topics.CTAS['plan'][0], theme='tip',
 cap_ml='റെയിൽവേ സ്റ്റേഷനിൽ എത്തിയാൽ ലഗ്ഗേജും സമയവും എങ്ങനെ പ്ലാൻ ചെയ്യണം? ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് പങ്കുവെക്കൂ.',
 cap_en='How to plan luggage and time upon reaching the railway station? Share this with friends.',
 cap_mg='Railway station-il ethiyal luggage-um samayum engane plan cheyyanam? Ee vivarangal suhruthukalkku pankuvekku.')
