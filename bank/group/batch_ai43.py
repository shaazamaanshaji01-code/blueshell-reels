# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd215', 'college_friends', 'A', 'canal', 'സംഗീതം വെക്കാമോ രാത്രി നിയമങ്ങൾ?', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാൻ പറ്റുമോ എന്നൊരു സംശയമുണ്ട്.'), ('V', 'V', 'പ്രിയേ, രാത്രികാലങ്ങളിലെ നിയമങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യാസങ്ങൾ ഉണ്ടാകാം.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ഈ നിയമങ്ങൾ ചോദിക്കുക.')],
 'നിയമങ്ങൾ പാലിക്കുക,\nയാത്ര സമാധാനപരമാക്കുക.', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാമോ? രാത്രിയിലെ നിയമങ്ങൾ എന്തൊക്കെയാണ്? അലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='Can you play music on a houseboat? Know the night rules for your Alleppey trip. Share this with your friends.',
 cap_mg='Houseboat-il music vekkaamo? Raathri rules enthu? Indu friends-nu share cheyyu.')
