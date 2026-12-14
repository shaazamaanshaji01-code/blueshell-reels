# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd135', 'brand_shoot', 'A', 'houseboat', 'ഡ്രോൺ പറത്താamo? നിയമങ്ങൾ അറിയാമോ?', [('A', 'wide', 'ബൈജൂ, ബ്രാൻഡ് ഷൂട്ടിന് ഡ്രോൺ ഉപയോഗിക്കാറുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇന്ത്യയിലെ ഡ്രോൺ നിയമങ്ങൾ പരിശോധിക്കണം.'), ('A', 'A', 'അനുമതി ഇല്ലാതെ ഒരിക്കലും പറത്തരുത്.'), ('V', 'wide', 'സുരക്ഷിതമായി മാത്രം ചിത്രീകരിക്കുക.')],
 'ഈ റീൽ നിങ്ങളുടെ\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ബ്രാൻഡ് ഷൂട്ടിനായി ഡ്രോൺ ഉപയോഗിക്കുമ്പോൾ ഇന്ത്യയുടെ ഡ്രോൺ ചട്ടങ്ങൾ പാലിക്കണം. അനുമതി ഉറപ്പാക്കിയ ശേഷം മാത്രം പറത്തുക. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en="Follow India's drone rules when using drones for brand shoots. Always fly only after confirming permissions. Send this reel to a friend who needs to know this.",
 cap_mg='Brand shoot-inaayi drone upayogikkumbol India-yude drone chattangal paalikkanam. Anumathi urappaakiya sesham maathram parattuka. ee vivaram ariyenda suhruthinu ee reel ayachu kodukkoo.')

