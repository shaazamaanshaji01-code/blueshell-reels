# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd166', 'college_friends', 'B', 'classroom', 'Friends gang-inu houseboat kittumo?', [('A', 'wide', 'ആദർശേ, കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ സംശയങ്ങൾ ഉണ്ടാകാം.'), ('V', 'V', 'നിമ്മീ, ബാച്ചിലർ ഗ്രൂപ്പുകൾക്ക് ബോട്ട് കിട്ടുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ മാറും.'), ('V', 'wide', 'നേരത്തെ ചോദിച്ച് ഉറപ്പ് വരുത്തുക.')],
 'ചോദിച്ച് അറിയൂ\nസൂക്ഷിച്ചു പ്ലാൻ ചെയ്യൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='കോളജ് കൂട്ടുകാർക്ക് ഹൗസ്ബോട്ട് കിട്ടാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ബോട്ടിന്റെ നിബന്ധനകൾ ഓരോന്നിലും വ്യത്യാസപ്പെടാം.\nഈ റീൽ നിങ്ങളുടെ ഗ്രൂപ്പിലെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can friend groups easily get houseboats in Alleppey? Rules differ by operator so always ask first.\nSend this to your travel group.',
 cap_mg='College friends-nu houseboat kittumo ennathu chodhichu manassilakkuka. Rules boat-1um maarum.\nEe reel friends-nu send cheyyu.')
