# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd236', 'first_timer_route', 'B', 'home', 'മഴക്കാലത്ത് റൂട്ട് മാറും എന്നറിയാമോ?', [('A', 'wide', 'അരുണേ, മഴക്കാലത്ത് ബോട്ട് യാത്രയുടെ വഴി മാറുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ജലനിരപ്പും സർക്കാർ നിയമങ്ങളും അനുസരിച്ച് റൂട്ട് മാറും.'), ('A', 'A', 'ഇത് എപ്പോഴാണ് അറിയാൻ കഴിയുക?'), ('V', 'wide', 'യാത്ര പോകുന്ന ദിവസം മാത്രേ കൃത്യമായി പറയാൻ പറ്റൂ.'), ('V', 'V', 'അതുകൊണ്ട് ഏത് റൂട്ടാണ് കിട്ടുക എന്ന് അപ്പോൾ തന്നെ ചോദിക്കുക.'), ('A', 'wide', 'മഴക്കാലയാത്രയ്ക്ക് ഇത് വളരെ പ്രയോജനപ്പെടും.')],
 'മഴക്കാലത്ത്\nറൂട്ട് മാറാം', topics.CTAS['route'][0], theme='new',
 cap_ml='മഴക്കാലത്ത് ബോട്ട് യാത്രയുടെ റൂട്ട് മാറാൻ സാധ്യതയുണ്ട്. ജലനിരപ്പും മറ്റ് നിയമങ്ങളും ഇതിനെ ബാധിക്കാം. മഴക്കാല യാത്രകൾ നിങ്ങൾക്ക് ഇഷ്ടമാണോ?',
 cap_en='Monsoon can change boat routes due to water levels and rules. Always check on the day of the trip. Do you love monsoon trips?',
 cap_mg='Mazhakaalathu boat route maarum. Water level anusarichaanu ithu marunnathu. Mazhakaala yathrakal ishtamaano?')
