# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd162', 'bachelor_trip', 'A', 'park', 'മ്യൂസിക് വെക്കാമോ രാത്രി റൂൾസ് എന്താ?', [('A', 'wide', 'അനന്തു, ബാച്ചിലർ സംഘങ്ങൾ യാത്ര പോകുമ്പോൾ'), ('V', 'V', 'ഗായത്രീ, കൂടുതൽ ആളുകൾ ചോദിക്കുന്ന സംശയം'), ('A', 'A', 'രാത്രിയിലെ ശബ്ദ നിയമങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'ബോട്ട് ജീവനക്കാരോട് ഇത് ചോദിക്കുക')],
 'നിയമങ്ങൾ അറിഞ്ഞു\nമാത്രം പാട്ട് വെക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='ബാച്ചിലർ യാത്രകളിൽ പാട്ട് വെക്കുന്നതിനെക്കുറിച്ചും രാത്രി നിയമങ്ങളെക്കുറിച്ചും അറിയേണ്ടതെല്ലാം. ഈ റീൽ നിങ്ങളുടെ ബാച്ചിലർ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the music and night rules for bachelor trips in Alleppey backwaters. Send this reel to your travel buddy.',
 cap_mg='Bachelor yathrakalil paattu vekkunnathinekkurichum rathri niyamangalechum ariyandathellam. Ee reel ningalude bachelor koottukaranu ayachu kodukku.')

