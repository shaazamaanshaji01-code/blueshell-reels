# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd344', 'first_kerala_meal', 'A', 'jetty', 'ആദ്യമായി കേരള ഊണ് കഴിക്കുന്നവർ അറിയാൻ', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിലെ ഉച്ചഭക്ഷണം എങ്ങനെയായിരിക്കും?'), ('V', 'V', 'ഫാത്തിമാ, കേരള ഊണ് സാധാരണയായി ചോറും കറികളും അടങ്ങിയതായിരിക്കും.'), ('A', 'A', 'ഇത് എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('V', 'wide', 'അല്ല, മെനു ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'V', 'ഏതൊക്കെ വിഭവങ്ങൾ ഉൾക്കൊള്ളുന്നു എന്ന് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഞാൻ യാത്രയ്ക്ക് മുൻപ് തന്നെ മെനു ചോദിച്ചു നോക്കാം.')],
 'ഉച്ചഭക്ഷണ മെനു\nമുൻകൂട്ടി അറിയൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ടിൽ കയറുന്നവരാണോ? അവിടുത്തെ ഭക്ഷണത്തെക്കുറിച്ചുള്ള ചില വിവരങ്ങൾ.',
 cap_en='First time trying traditional Kerala meals on a houseboat? Here is what to know.',
 cap_mg='First time houseboat pokunna friend-inu idhu share cheyyuka.')
