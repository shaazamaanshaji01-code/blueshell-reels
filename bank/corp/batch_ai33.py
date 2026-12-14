# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd138', 'hr_planner', 'A', 'veranda', 'സെഷനുകൾ ഉണ്ടെങ്കിൽ മുൻകൂട്ടി പറയേണ്ടേ?', [('A', 'wide', 'ബാലാ, യാത്രയിൽ സെഷനുകൾ പ്ലാൻ ചെയ്യാറുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, ഇത് ബോട്ട് യാത്രയിൽ എങ്ങനെ നടക്കും?'), ('A', 'A', 'ആവശ്യങ്ങൾ മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'സെഷനുകൾക്കായി\nമുൻകൂട്ടി സംസാരിക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='യാത്രയിൽ സെഷനുകളോ മീറ്റിംഗുകളോ ഉണ്ടെങ്കിൽ അത് തുടക്കത്തിൽ തന്നെ സംസാരിച്ച് ഉറപ്പാക്കണം. എച്ച് ആർ പ്ലാനർ ആയ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='If there are sessions or meetings during the trip, discuss and confirm them initially. Send this to your HR planner friend.',
 cap_mg='Yatrayil session-ukalo meeting-ukalo undengil athu thudakkathil thanne samsarichu urappakkanam. HR planner aaya koottukaranu ithu ayachu kodukkuka.')

