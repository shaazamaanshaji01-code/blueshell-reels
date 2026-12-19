# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd332', 'far_away_booker', 'A', 'home', 'മഴ വന്നാൽ പണം നഷ്ടമാകുമോ?', [('A', 'wide', 'അരുണേ, യാത്രയ്ക്കിടയിൽ മഴ പെയ്താൽ ബുിക്കിംഗ് മാറ്റാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, അത് ഓരോ ബോട്ടിന്റെയും നിയമങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'മുൻകൂട്ടി പണം കൊടുത്താൽ തിരികെ കിട്ടുമോ?'), ('V', 'wide', 'ക്യാൻസലേഷൻ പോളിസി മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'ചിലപ്പോൾ റീഫണ്ട് ലഭിക്കാൻ പ്രത്യേക നിബന്ധനകൾ ഉണ്ടാകും.'), ('A', 'wide', 'ഞാൻ ആ നിയമങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കട്ടെ.')],
 'നിയമങ്ങൾ അറിയുക\nനഷ്ടം ഒഴിവാക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='മഴയോ മറ്റ് അത്യാഹിതങ്ങളോ ഉണ്ടായാൽ ക്യാൻസലേഷൻ നിയമം എന്താണെന്ന് ബുക്ക് ചെയ്യും മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Know the cancellation and refund rules in advance before booking your houseboat trip in Alappuzha.',
 cap_mg='Mazha vannal cancellation rule enthaanu ennu booking-nu munpu chodichu manassilakkuka.')
