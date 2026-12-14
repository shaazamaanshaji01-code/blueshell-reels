# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd128', 'family_photos', 'A', 'jetty', 'ഫാമിലി ഫോട്ടോ എടുക്കാൻ എവിടെ നിൽക്കണം?', [('A', 'wide', 'അജ്മലേ, ഡെക്കിൽ നിൽക്കുമ്പോൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഫാത്തിമാ, കുട്ടികൾ കൂടെയുണ്ടോ?'), ('A', 'A', 'സുരക്ഷിതമായ സ്ഥലം കണ്ടെത്തുക.'), ('V', 'wide', 'എല്ലാവരുടെയും സുരക്ഷയാണ് പ്രധാനം.')],
 'സുരക്ഷ ഉറപ്പാക്കുക\nസന്തോഷത്തോടെ ഫോട്ടോ എടുക്കുക', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ഫാമിലി ഫോട്ടോ എടുക്കുമ്പോൾ ഡെക്കിലെ സുരക്ഷയെക്കുറിച്ച് അറിയുക. ഈ ചെറിയ കാര്യം ശ്രദ്ധിക്കൂ. കുടുംബത്തോടൊപ്പം യാത്ര ചെയ്യുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know about deck safety when taking family photos. Keep this in mind. Send this to family members.',
 cap_mg='Family photo edukkumbol deck-il sradhikkuka. Ithu share cheyyoo.')

duo('shd131', 'content_creator', 'B', 'houseboat', 'ഡ്രോൺ പറത്താൻ മുൻപ് അനുമതി നോക്കൂ.', [('A', 'wide', 'ബൈജൂ, നിയമങ്ങൾ അറിഞ്ഞിരിക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ചട്ടങ്ങൾ പരിശോധിച്ചോ?'), ('A', 'A', 'പെർമിഷൻ എടുക്കേണ്ടതാണ്.'), ('V', 'wide', 'സുരക്ഷിതമായി ഷൂട്ട് ചെയ്യാം.')],
 'അനുമതി വാങ്ങി പറത്തുക\nസുരക്ഷ ഉറപ്പാക്കുക', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ഡ്രോൺ പറത്താൻ ഉദ്ദേശിക്കുന്നുണ്ടോ? അനുമതിയെക്കുറിച്ചുള്ള ഈ വിവരം അറിഞ്ഞിരിക്കുക. കണ്ടന്റ് ചെയ്യുന്ന സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to fly a drone? Know about permissions. Send this reel to your content creator friend.',
 cap_mg='Drone parattaan munpu permission nokku. Content cheyyunna friend-nu send cheyyoo.')

