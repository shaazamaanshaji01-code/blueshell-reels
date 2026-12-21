# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt345', 'seafood_lover', 'B', 'canal', '3 കാര്യം: കരിമീൻ ഫ്രൈ ബോട്ടിൽ കിട്ടാൻ', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ കരിമീൻ ഫ്രൈ കിട്ടുമെന്ന് ഉറപ്പായും പറയാമോ?'), ('V', 'V', 'പ്രിയേ, ഇല്ല, മെനു ദിവസവും ബോട്ടുകൾക്കനുസരിച്ച് മാറാം.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഇത് അറിയാൻ പറ്റുക?'), ('V', 'wide', 'മുൻകൂട്ടി മെനു ചോദിച്ചു വാട്സാപ്പിൽ ഉറപ്പിക്കുക.'), ('V', 'V', 'ഏതൊക്കെ മീൻ ഉണ്ടെന്ന് വ്യക്തമായി ചോദിക്കുക.'), ('A', 'wide', 'ശരി, ഞാൻ ഇത് മെസ്സേജ് അയച്ചു നോക്കാം.')],
 'കരിമീൻ ഫ്രൈ\nമുൻപ് ചോദിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='കരിമീൻ ഇഷ്ടപ്പെടുന്നവരാണോ? ബോട്ടിലെ മെനുവിനെക്കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Love seafood? Confirm your meal preferences in advance.',
 cap_mg='Karimeen ishtamulla aalano? Menu munp thanne chodichu urappikkuka.')
