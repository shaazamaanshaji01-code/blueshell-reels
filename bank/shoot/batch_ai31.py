# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd146', 'content_creator', 'A', 'jetty', 'ഡ്രോൺ പറത്താamo?', [('A', 'wide', 'അജ്മലേ, എല്ലായിടത്തും ഡ്രോൺ പറത്താൻ പറ്റില്ല.'), ('V', 'V', 'ഫാത്തിമാ, ചട്ടങ്ങൾ കൃത്യമായി പരിശോധിക്കണം.'), ('A', 'A', 'അനുമതി ഇല്ലാതെ പറത്തുന്നത് തെറ്റാണ്.'), ('V', 'wide', 'നിയമങ്ങൾ പാലിച്ച് മാത്രം ഷൂട്ട് ചെയ്യുക.')],
 'ഡ്രോൺ പറത്തുമ്പോൾ\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ഈ റീൽ ഒരു ഫ്രണ്ട് ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന ആൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to a friend who is planning a shoot.',
 cap_mg='Ee reel shoot plan cheyyunna oru frind-inu ayachu kodukkoo.')

