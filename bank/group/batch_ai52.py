# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd259', 'college_friends', 'A', 'ferry', 'സുഹൃത്തുക്കൾക്ക് ഹൗസ്ബോട്ട് കിട്ടുമോ?', [('A', 'wide', 'ടോണീ, ബാച്ചിലർ ഗ്രൂപ്പുകൾക്ക് ബുദ്ധിമുട്ടാകാറുണ്ടോ?'), ('V', 'V', 'മീരേ, നിയമങ്ങൾ ഓരോ ബോട്ടിനും മാറും.'), ('A', 'A', 'ബോട്ടുകളുടെ നിർദ്ദേശങ്ങൾ പാലിക്കുക.'), ('V', 'wide', 'ആദ്യം തന്നെ സംസാരിച്ചു ഉറപ്പിക്കുക.')],
 'ചോദ്യങ്ങൾ ചോദിച്ച്\nകാര്യങ്ങൾ അറിയുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുടെ സംഘത്തിന് ഹൗസ്ബോട്ട് കിട്ടാൻ ബോട്ട് അധികാരികളുടെ അനുവാദവും നിയമങ്ങളും അറിഞ്ഞിരിക്കണം.',
 cap_en='Friends groups should always check the specific rules of each boat before planning the trip.',
 cap_mg='Kuttukarude sangathinu houseboat kittan boat adhikariyude anuvadavum niyamangalum arinjirikkanam.')
