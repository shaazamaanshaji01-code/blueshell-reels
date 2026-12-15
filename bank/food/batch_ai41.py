# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd195', 'first_kerala_meal', 'B', 'jetty', 'ഹൗസ്ബോട്ടിലെ ഊണ് എങ്ങനെയെന്ന് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, ആദ്യം ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ ഊണ് എങ്ങനെയാണ്?'), ('V', 'V', 'ഫാത്തിമാ, കേരള ഊണ് സാധാരണയായി ഹൗസ്ബോട്ടിൽ നൽകാറുണ്ട്.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും ഒരേ പോലെയാണോ ഭക്ഷണം?'), ('V', 'wide', 'അല്ല, മെനു ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'V', 'ഏതൊക്കെ മീലുകൾ ഉൾപ്പെടുത്തിയിട്ടുണ്ടെന്ന് ചോദിക്കണം.'), ('A', 'wide', 'ഞാൻ യാത്രയ്ക്ക് മുൻപ് മെനു ചോദിച്ചു നോക്കാം.')],
 'ഊണിന്റെ വിവരങ്ങൾ\nചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ ഭക്ഷണ മെനുവിനെക്കുറിച്ച് ചോദിച്ചു മനസ്സിലാക്കുക. ഓരോ ബോട്ടിലും നൽകുന്ന വിഭവങ്ങൾ വ്യത്യസ്തമായിരിക്കും.',
 cap_en='First-time houseboat travelers should check about the food menu in advance. The dishes provided vary by boat.',
 cap_mg='Adhyamayi houseboot yathra povunnavar food menuvripathiyil chodichu manassilakkuka. Ella boottilum nalkunna vibhavangal vyathyasamayirikkum.')
