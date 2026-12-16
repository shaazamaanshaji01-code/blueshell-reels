# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd291', 'college_friends', 'A', 'canal', 'മ്യൂസിക് വെക്കാമോ?\nരാത്രിയിലെ നിയമങ്ങൾ അറിയാമോ?', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാൻ എന്തെങ്കിലും നിയമങ്ങൾ ഉണ്ടോ?'), ('V', 'V', 'പ്രിയേ, ഉണ്ട്, ഓരോ ബോട്ടിനും അതിന്റേതായ സമയക്രമങ്ങളും നിയമങ്ങളും കാണും.'), ('A', 'A', 'രാത്രി സമയങ്ങളിൽ പാട്ട് വെക്കുന്നത് അനുവദനീയമാണോ?'), ('V', 'wide', 'അത് ഓരോ ഓപ്പറേറ്ററുടെയും ബോട്ട് റൂൾസ് അനുസരിച്ച് മാറും.'), ('V', 'V', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇക്കാര്യം വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ഞങ്ങൾ ഈ കാര്യം ആപ്ലിക്കേഷനിൽ അല്ല നേരിട്ട് ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'പാട്ട് നിയമങ്ങൾ ചോദിക്കുക\nസമയക്രമം അറിയുക', topics.CTAS['group'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ സംഗീതം വെക്കുന്നതിനെക്കുറിച്ചുള്ള പ്രധാന വിവരങ്ങൾ. രാത്രിയിലെ നിയമങ്ങൾ ഓരോ ബോട്ടിനും വ്യത്യസ്തമാകാം. അലപ്പുഴ യാത്രയ്ക്ക് മുൻപ് ഇത് ചോദിക്കുക.',
 cap_en='Know the music rules and night time guidelines for Alleppey houseboats. Always clarify these details with the operator before confirming your trip.',
 cap_mg='Houseboat-il sangeetham vekkunnathinekkurichulla vivarangal. Rathriyile niyamangal oru boat-inum vyathyasthamakal. Alleppey yathrakku munp ithu chodhikkuka.')
