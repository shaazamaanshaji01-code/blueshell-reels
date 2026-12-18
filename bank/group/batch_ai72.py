# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd355', 'college_friends', 'B', 'canal', 'രാത്രി ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാമോ?', [('A', 'wide', 'സുനിലേ, രാത്രി ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാമോ?'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിനും അതിന്റേതായ രാത്രി നിയമങ്ങൾ ഉണ്ട്.'), ('A', 'A', 'എല്ലായിടത്തും നിയമം ഒരേപോലെയാണോ?'), ('V', 'wide', 'അല്ല, ബോട്ടിന്റെ ഉടമയുടെ നിർദ്ദേശങ്ങൾ പാലിക്കണം.'), ('V', 'V', 'ശബ്ദ പരിധികളും സമയവും മുൻകൂട്ടി ചോദിച്ചറിയുക.'), ('A', 'wide', 'ഞാൻ ഇത് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിക്കാം.')],
 'രാത്രിയിലെ നിയമങ്ങൾ\nമുൻകൂട്ടി ചോദിച്ചറിയുക.', topics.CTAS['group'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രകളിൽ മ്യൂസിക് ഉപയോഗിക്കുന്നതിനെക്കുറിച്ചുള്ള സംശയങ്ങൾ ദൂരീകരിക്കാം.',
 cap_en='Know the rules about music and night time restrictions on houseboats before you book.',
 cap_mg='Houseboat yatrakalil music upayogikkunnathine kurichulla samshayangal.')
