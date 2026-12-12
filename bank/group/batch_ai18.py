# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd090', 'bachelor_trip', 'A', 'canal', 'യാത്രയ്ക്കിടയിൽ ആളുകൾ കൂടിയാൽ എന്ത്?', [('A', 'wide', 'സുനിലേ, തുടക്കത്തിൽ പറഞ്ഞ എണ്ണത്തിൽ നിന്നും ആളുകൾ കൂടിയാലോ.'), ('V', 'V', 'പ്രിയേ, ബോട്ട് മാറേണ്ടി വരുന്ന സാഹചര്യം ഉണ്ടാകാറുണ്ടോ?'), ('A', 'A', 'ആളെണ്ണം മാറുന്നതനുസരിച്ച് ബോട്ടും റൂമും മാറിയേക്കാം.'), ('V', 'wide', 'ഇത്തരം മാറ്റങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'ആളെണ്ണം മാറിയാൽ\nഉടൻ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='യാത്രയ്ക്കിടയിൽ ആളെണ്ണം കൂടിയാൽ ബോട്ട് മാറേണ്ടി വന്നേക്കാം. ഇത് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='If group size changes during the trip, boat requirements might change. Comment GROUP for details.',
 cap_mg='Yatraykkiidayil alennam koodiyal bottu marandi vannekkam. Itu munkooti chodichariyuka. GROUP ennu comment cheyoo.')
