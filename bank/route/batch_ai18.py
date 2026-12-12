# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd084', 'village_life', 'B', 'veranda', 'നാട്ടിൻപുറം കാണാൻ ഏത് വഴിയിലൂടെ പോകണം?', [('A', 'wide', 'ബാലാ, ഗ്രാമ കാഴ്ചകൾ കാണാൻ വലിയ താല്പര്യമാണ്.'), ('V', 'V', 'ശാന്തേ, അതിന് ഏത് റൂട്ട് ആണ് നല്ലത്?'), ('A', 'A', 'റൂട്ടുകൾ ബോട്ട് അനുസരിച്ച് വ്യത്യാസപ്പെടും.'), ('V', 'wide', 'രാത്രി എവിടെയാണ് നിർത്തുന്നത് എന്ന് നോക്കുക.')],
 'ഗ്രാമ കാഴ്ചകൾ\nറൂട്ട് പ്രധാനമാണ്', topics.CTAS['route'][0], theme='crm',
 cap_ml='നാട്ടിൻപുറം കാണാൻ ആഗ്രഹിക്കുന്നവർ റൂട്ടിനെക്കുറിച്ച് കൃത്യമായി ചോദിക്കണം. ബോട്ടിന്റെ ദൂരവും ദിവസവും അനുസരിച്ച് ഇത് മാറും.',
 cap_en='Want to see village life? Ask clearly about the route. It changes based on the boat and trip duration.',
 cap_mg='Naattinpuram kaanan agrahikkunvar routinekkupprri krithyamayi chodikkanam. Boattinte dooravum divasavum anusarichu ithu maarum.')
