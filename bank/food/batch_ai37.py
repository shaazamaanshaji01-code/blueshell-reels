# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt175', 'first_kerala_meal', 'B', 'veranda', '3 കാര്യം: ഹൗസ്ബോട്ട് ഫുഡ് അറിയാൻ', [('A', 'wide', 'ബാലാ, കേരള ഊണ് കഴിക്കാൻ ആഗ്രഹിച്ചാണ് പലരും വരുന്നത്.'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടിലെയും ഊണ് ഒരുപോലെ ആകണമെന്നില്ല.'), ('A', 'A', 'ഏതൊക്കെ വിഭവങ്ങൾ ഉണ്ടെന്ന് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെനു വാങ്ങി കൺഫോം ചെയ്യുക.')],
 'മെനു ചോദിക്കൂ\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ടിലെ കേരള ഊണ് ആസ്വദിക്കാൻ ഈ 3 കാര്യം ശ്രദ്ധിക്കുക. ഏതൊക്കെ വിഭവങ്ങൾ ഉണ്ടെന്ന് ചോദിച്ചു മനസ്സിലാക്കണം.',
 cap_en='Keep these 3 things in mind regarding Kerala meals on Alleppey houseboats. Always ask about the menu items.',
 cap_mg='Alappuzha houseboat-ile Kerala oon aasvaadikkukan ee 3 karyam ശ്രദ്ധിക്കുക. Ethokke vibhavangal undennu chodichu manassilaakkanam.')

duo('fdd176', 'seafood_lover', 'A', 'jetty', 'കടൽ വിഭവങ്ങൾ മാത്രം മതിയോ ഹൗസ്ബോട്ടിൽ?', [('A', 'wide', 'അജ്മലേ, മീൻ വിഭവങ്ങൾ മാത്രം കഴിക്കാൻ ഇഷ്ടപ്പെടുന്നവരുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിൽ സാധാരണ നൽകുന്നത് നാടൻ ഊണ്ണാണ്.'), ('A', 'A', 'കൂടുതൽ സീഫുഡ് വേണമെങ്കിൽ മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സീഫുഡ് ആവശ്യം\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='കടൽ വിഭവങ്ങൾ മാത്രം ഹൗസ്ബോട്ടിൽ ആഗ്രഹിക്കുന്നവർ ഇക്കാര്യം ശ്രദ്ധിക്കുക. ആവശ്യങ്ങൾ മുൻകൂട്ടി സംസാരിച്ച് വ്യക്തമാക്കുക.',
 cap_en='Seafood lovers should discuss their meal preferences in advance before boarding an Alleppey houseboat.',
 cap_mg='Kadal vibhavangal maathram houseboat-il agrahikkunavar ikkaryam ശ്രദ്ധിക്കുക. Aavasyangal munകൂട്ടി samsaarichu vyaktamaakkuka.')

