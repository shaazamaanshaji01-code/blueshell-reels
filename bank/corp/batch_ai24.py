# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpt108', 'award_trip', 'A', 'canal', '3 കാര്യം: സെഷനുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ വെച്ച് മീറ്റിംഗോ സെഷനോ ഉണ്ടോ?'), ('V', 'V', 'പ്രിയേ, എങ്കിൽ അക്കാര്യം നേരത്തെ പറയണം.'), ('A', 'A', 'ആളുകളുടെ എണ്ണവും കൃത്യമായി അറിയിക്കുക.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങി ഉറപ്പിക്കുക.')],
 'മുൻകൂട്ടിയുള്ള പ്ലാൻ\nസൂപ്പർ യാത്ര തരും', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ബോട്ടിൽ വെച്ച് എന്തെങ്കിലും സെഷനുകളോ മീറ്റിംഗോ ഉണ്ടെങ്കിൽ അത് ബുക്കിംഗ് സമയത്ത് തന്നെ സംസാരിക്കുക. ആളുകളുടെ എണ്ണവും മറ്റ് വിവരങ്ങളും കൃത്യമായി ചോദിച്ചറിയുക. ഈ അറിവ് നിങ്ങൾക്ക് ഉപകാരപ്പെട്ടോ?',
 cap_en='If there are meetings or sessions on the boat, discuss it during booking. Confirm headcount and details clearly. Was this info helpful to you?',
 cap_mg='Boat-il meetingso sessionso undo enkil athu booking samayathu thanne sansarikkuka. Aalukalude ennam angane ella detailsum chodhichariyuka. Ithu upakarappettuo?')
