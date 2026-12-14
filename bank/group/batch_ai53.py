# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grt262', 'office_friends', 'A', 'office', '3 കാര്യം: ഗ്രൂപ്പ് ബോട്ട് ബുക്കിംഗ്', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് കൂട്ടായ്മയ്ക്ക് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'നേഹേ, ആളുകളുടെ എണ്ണവും റൂമുകളും നോക്കണം.'), ('A', 'A', 'ബോട്ടിലെ സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ശ്രദ്ധയോടെ ചെയ്യൂ\nസുരക്ഷിതമായി യാത്ര ചെയ്യൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഓഫീസ് കൂട്ടായ്മയ്ക്കായി ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. റൂമുകളുടെ എണ്ണവും മറ്റ് വിവരങ്ങളും കൃത്യമായി ചോദിച്ചറിയുക. ഈ വിവരം സഹപ്രവർത്തകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Office trip planning tips for houseboat stay. Check room counts and rules. Send this to your colleague.',
 cap_mg='Office trip plan cheyyumbozhum ithu send cheyyoo.')

duo('grd265', 'college_friends', 'A', 'railway', 'പാട്ട് വെക്കാമോ രാത്രി നിയമങ്ങൾ?', [('A', 'wide', 'ദിനേശേ, യാത്രയിൽ പാട്ട് കേൾക്കാൻ ആഗ്രഹിക്കുന്നവർ.'), ('V', 'V', 'ഷീബേ, രാത്രിയിലെ നിയന്ത്രണങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യാസമുണ്ട്.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കി മാത്രം ബുക്ക് ചെയ്യുക.')],
 'നിയമങ്ങൾ പാലിക്കുക\nസന്തോഷത്തോടെ ഇരിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ സംഗീതം വെക്കുന്നതുമായി ബന്ധപ്പെട്ട നിയമങ്ങൾ ഓരോ ബോട്ട് അനുസരിച്ചും മാറും. ഈ വിവരം നിങ്ങളുടെ യാത്രാ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you play music on a houseboat? Know the night rules. Send this to your friend.',
 cap_mg='Music vekkamo raathri rules undo? Ithu friend-inu send cheyyoo.')
