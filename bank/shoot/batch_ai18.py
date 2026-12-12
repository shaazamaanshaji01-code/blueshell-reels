# shoot: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd087', 'content_creator', 'B', 'canal', 'ഡ്രോൺ പറത്താൻ മുൻകൂർ നോക്കൂ.', [('A', 'wide', 'സുനിലേ, പലർക്കും ബോട്ടിൽ ഡ്രോൺ പറത്താൻ മറയ്ക്കും.'), ('V', 'V', 'പ്രിയേ, ചട്ടങ്ങൾ അറിയാതെ പറത്തരുത്, പ്രശ്നം ഉണ്ടാകും.'), ('A', 'A', 'ഇന്ത്യയുടെ ചട്ടങ്ങൾ അനുസരിച്ച് അനുമതി വേണം.'), ('V', 'wide', 'മുൻകൂർ പരിശോധിക്കൂ, പിന്നിൽ വിഷമം ഒഴിയാം.')],
 'മുൻകൂർ നോക്കിയാൽ\nവിഷമം ഒഴിയാം.', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ബോട്ടിൽ കണ്ടന്റ് ഷൂട്ട് ചെയ്യുമ്പോൾ ഡ്രോൺ പറത്താൻ മുൻകൂർ അനുമതി വേണം. ഇന്ത്യയുടെ ചട്ടങ്ങൾ അനുസരിച്ച് അത് നേടണം. അനുമതി ഇല്ലാതെ പറത്തരുത്. നിങ്ങൾക്കും ഇത് അറിയണോ?',
 cap_en='Always check drone rules before flying on a boat. You need proper permission under Indian regulations. Do not fly without checking. Do you need this info?',
 cap_mg='Boat-il content shoot cheyyunnu drone parthanna mun-kuth ayam thal-kunna anuthi veyanam. India-yude chatthangalu anusaricchu ath nethanam. Anuthi illathe partharu. Neengkum eth ayirathu?')

