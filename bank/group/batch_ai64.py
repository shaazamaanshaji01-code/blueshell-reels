# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd314', 'office_friends', 'A', 'office', 'യാത്രയ്ക്കിടയിൽ ഗ്രൂപ്പ് സൈസ് മാറിയാൽ?', [('A', 'wide', 'രാഹുലേ, യാത്രയ്ക്ക് തൊട്ടുമുമ്പ് ആളുകളുടെ എണ്ണം കൂടിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ഗ്രൂപ്പ് സൈസ് മാറിയാൽ ഉടൻ തന്നെ ബോട്ട് ഓപ്പറേറ്ററെ അറിയിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും അധിക ആളുകളെ കയറ്റാൻ പറ്റുമോ?'), ('V', 'wide', 'ഇല്ല, ഓരോ ബോട്ടിനും അനുയോജ്യമായ ആളെണ്ണ പരിധി ഉണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് ആളെണ്ണം മാറുമ്പോൾ അത് സാധ്യമാണോ എന്ന് ചോദിച്ചറിയണം.'), ('A', 'wide', 'ഞാൻ യാത്രയ്ക്ക് മുൻപ് തന്നെ ഈ കാര്യം സംസാരിച്ച് വ്യക്തത വരുത്താം.')],
 'ആളെണ്ണം മാറിയാൽ\nഉടൻ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='യാത്രയ്ക്കിടയിൽ ആളുകളുടെ എണ്ണം മാറിയാൽ എന്ത് ചെയ്യണം? അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='What to do if the group size changes during the trip? Important things to know.',
 cap_mg='Yathraykkiidayil aalukalude ennam mariyal enthu cheyyanam? Important karyangal.')
