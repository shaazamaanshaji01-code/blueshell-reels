# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd106', 'content_creator', 'B', 'canal', 'ഡ്രോൺ പറത്താമോ? ചട്ടങ്ങൾ ആദ്യം നോക്കൂ', [('A', 'wide', 'സുനിലേ, ഡ്രോൺ പറത്താൻ അനുമതി എവിടെ നിന്നു കിട്ടും?'), ('V', 'V', 'പ്രിയേ, സ്വന്തമായി പറത്താൻ പറ്റില്ലേ?'), ('A', 'A', 'ഇന്ത്യയിലെ ഡ്രോൺ നിയമങ്ങൾ പരിശോധിക്കണം'), ('V', 'wide', 'അനുമതി ഇല്ലാതെ പറത്തുന്നത് ഒഴിവാക്കുക')],
 'നിയമങ്ങൾ പാലിച്ചാൽ\nഷൂട്ട് സുരക്ഷിതമാക്കാം', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കണ്ടന്റ് ഷൂട്ടിനിടയിൽ ഡ്രോൺ പറത്താമോ? ഇന്ത്യയിലെ ഡ്രോൺ ചട്ടങ്ങൾ ആദ്യം പരിശോധിക്കണം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en="Can you fly a drone during a content shoot? Check India's drone rules first. Share this important update with others.",
 cap_mg='Content shoot-il drone parattaamo? India-yude drone chattangal aadyam parisodhikkanam. Ee vivaram mattullavarilekku ethikkoo.')
