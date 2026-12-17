# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd227', 'short_time', 'B', 'jetty', 'സമയക്കുറവുണ്ടെങ്കിൽ ഈ റൂട്ട് നോക്കാമോ?', [('A', 'wide', 'അജ്മലേ, ഒരു ദിവസം മാത്രം സമയം ഉള്ളവർക്ക് എല്ലാ സ്ഥലങ്ങളും കാണാമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഇല്ല, റൂട്ടുകൾ ദിവസവും സമയവും അനുസരിച്ച് മാറും.'), ('A', 'A', 'സമയം കുറയുമ്പോൾ ഏത് ഭാഗമാണ് ആദ്യം കാണേണ്ടത്?'), ('V', 'wide', 'അത് ബോട്ട് സർവീസിനെയും അന്ന് നിലവിലുള്ള നിയമങ്ങളെയും ആശ്രയിക്കും.'), ('V', 'V', 'റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുകയാണ് നല്ലത്.'), ('A', 'wide', 'ശരി, സമയം ലാഭിക്കാൻ ഞാൻ ഇത് മുൻകൂട്ടി ചോദിക്കാം.')],
 'സമയം കുറവാണോ\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='കുറഞ്ഞ സമയം കൊണ്ട് ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ട് എങ്ങനെ ചോദിക്കണം? അറിഞ്ഞിരിക്കേണ്ട വിവരങ്ങൾ. യാത്ര പോകുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to plan your route when you have less time in Alleppey. Essential tips for short trips. Send this to your travel partner.',
 cap_mg='Kuranja samayam kondu Alappuzha trip plan cheyyumbozhaulla route chodyangal. Ithu trip plan cheyyunna frindinu ayachu kodukkuka.')
