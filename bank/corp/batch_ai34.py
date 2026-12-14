# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd139', 'hr_planner', 'A', 'office', 'ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ ബെറ്റർ?', [('A', 'wide', 'രാഹുലേ, ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ നല്ലതെന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'നേഹേ, സമയം എത്രയെന്ന് മുൻകൂട്ടി തീരുമാനിക്കുന്നത് വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും സമയം വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('V', 'wide', 'ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് കൃത്യമായ സമയം ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ഡേ ക്രൂയിസ് സമയം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ ഓവർനൈറ്റ് ആണോ മികച്ചത് എന്ന് തീരുമാനിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട ചില കാര്യങ്ങൾ. ഓരോ ബോട്ടിന്റെയും ക്രൂയിസിംഗ് സമയം വ്യത്യസ്തമായിരിക്കും. ഇത് സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Are you planning a team outing and confused between a day cruise and an overnight trip? Make sure to check the cruising hours and timings directly. Drop your questions in the comments below.',
 cap_mg='Team outingnu day cruise aano overnight aano better ennariyamo? Boat-inte timingum cruising hoursum munpootu chodichu manasilakkuka. Ithu patti entengilum doubts undo?')
