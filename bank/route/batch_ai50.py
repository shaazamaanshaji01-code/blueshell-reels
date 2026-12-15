# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd209', 'short_time', 'B', 'ferry', 'രാത്രി ബോട്ട് എവിടെ നിർത്തും? അറിയാമോ?', [('A', 'wide', 'ടോണീ, രാത്രിയാകുമ്പോൾ ഹൗസ്ബോട്ട് എവിടെയാണ് നിർത്തിയിടുന്നത്?'), ('V', 'V', 'മീരേ, അത് ഫിക്സഡ് അല്ല, ബോട്ട് സർവീസ് നടത്തുന്ന റൂട്ടിനെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'എല്ലാ ബോട്ടും ഒരേ സ്ഥലത്താണോ രാത്രി നിർത്തുന്നത്?'), ('V', 'wide', 'അല്ല, സർക്കാരിന്റെ നിയമങ്ങളും കാലാവസ്ഥയും അനുസരിച്ച് രാത്രി നിർത്തുന്ന സ്ഥലം മാറും.'), ('V', 'V', 'രാത്രി ബോട്ട് എവിടെയാണ് നിർത്തുക എന്ന് വാട്സാപ്പിൽ ചോദിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'രാത്രിയിലെ നിർത്തം\nറൂട്ട് നോക്കി അറിയാം', topics.CTAS['route'][0], theme='faq',
 cap_ml='രാത്രിയിൽ ഹൗസ്ബോട്ട് എവിടെയാണ് നിർത്തിയിടുന്നത് എന്ന് അറിയാമോ? റൂട്ട് അനുസരിച്ച് ഇത് മാറാറുണ്ട്.',
 cap_en='Do you know where the houseboat stops for the night? This depends entirely on the route.',
 cap_mg='Rathriyil houseboat evideyannu nirttunnathu ennu ariyamo? Route anusarichu ithu maararum.')
