# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd115', 'first_kerala_meal', 'B', 'veranda', 'കേരള ഊണ് എല്ലാവർക്കും ഒരേപോലെയോ?', [('A', 'wide', 'ബാലാ, നാടൻ ഊണ് കഴിക്കാൻ ആഗ്രഹിച്ചു വന്നതാണോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടിലും ഒരേ മെനുവാണോ?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ച് ഭക്ഷണരീതി മാറും.'), ('V', 'wide', 'അതുകൊണ്ട് ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്.')],
 'ചോദിച്ചറിയൂ\nവ്യത്യാസം അറിയൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='കേരള ഊണ് എല്ലാ ബോട്ടിലും ഒരേപോലെ ആയിരിക്കില്ല. ഓരോ ബോട്ട് അനുസരിച്ചും മെനു മാറും. നിങ്ങളുടെ ആദ്യത്തെ നാടൻ ഊണ് അനുഭവം എങ്ങനെയ ነበር?',
 cap_en='Kerala meals might not be the same on all boats. The menu changes according to each boat. How was your first traditional meal experience?',
 cap_mg='Kerala oon ella bottilum orepole ayirikkilla. Oro boat അനുസരിച്ചും menu maarum. Ningalude adyathe nadan oon anubhavam enganeyayirunnu?')

duo('fdd117', 'seafood_lover', 'B', 'kitchen', 'ഇഷ്ടമുള്ള വിഭവം ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'രാജേഷേ, പ്രത്യേക ഡിഷ് വേണമെന്ന് ബോട്ടിൽ പറയാമോ?'), ('V', 'V', 'ബിന്ദൂ, എല്ലാവർക്കും ഇത് സാധിക്കുമോ?'), ('A', 'A', 'ചില ബോട്ടുകളിൽ ചോദിച്ചാൽ തയാറാക്കി തരാറുണ്ട്.'), ('V', 'wide', 'എന്നാൽ ഇത് മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കണം.')],
 'മുൻകൂട്ടി ചോദിക്കൂ\nആഹാരം ആസ്വദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='ഇഷ്ടമുള്ള പ്രത്യേക വിഭവം വേണമെങ്കിൽ മുൻകൂട്ടി ചോദിക്കുന്നത് നന്നായിരിക്കും. എല്ലാ ബോട്ടിലും ഇത് നടക്കണമെന്നില്ല. ഇത് നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='If you want a special dish, it is better to ask in advance. This might not be possible on all boats. Send this to your friend.',
 cap_mg='Ishtamulla prathyeka vishavam venamennal munkooti chodikkunnathu nannayirikkum. Ella bottilum ith nadakkanamennilla. Ith ningalude koottukaran anachu kodukku.')

