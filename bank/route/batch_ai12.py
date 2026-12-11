# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtt058', 'short_time', 'A', 'jetty', '3 കാര്യം: സമയം കുറവാണെങ്കിൽ.', [('A', 'wide', 'അജ്മലേ, ഒരു ദിവസം മാത്രം സമയമുള്ളവർ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ സ്ഥലത്തും പോകാൻ പറ്റുമോ?'), ('A', 'A', 'സമയം കുറവായാൽ റൂട്ട് ചുരുക്കേണ്ടി വരും.'), ('V', 'wide', 'ഏത് റൂട്ടാണ് കിട്ടുക എന്ന് ചോദിക്കൂ.')],
 'സമയം കുറഞ്ഞാൽ\nറൂട്ട് ചുരുങ്ങും', topics.CTAS['route'][0], theme='tip',
 cap_ml='സമയം കുറവുള്ള യാത്രയാണെങ്കിൽ ഏതൊക്കെ സ്ഥലങ്ങൾ കാണാൻ സാധിക്കുമെന്ന് മുൻകൂട്ടി ചോദിച്ചു വ്യക്തത വരുത്തുക.',
 cap_en='If you have less time, check which parts of the route can be covered in your duration.',
 cap_mg='Samayam kuravulla yathrayanennel ethokke sthalangal kanan sadikkumennu munkutti chodichu vyakthatha varuthuka.')
