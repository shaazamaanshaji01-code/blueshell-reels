# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd087', 'first_kerala_meal', 'B', 'balcony', 'കേരള ഊണ് ആദ്യമായി കഴിക്കാൻ പോകുന്നോ?', [('A', 'wide', 'വിവേക്, നാടൻ ഊണ് കഴിക്കാൻ എല്ലാവർക്കും ഇഷ്ടമാണ്.'), ('V', 'V', 'അമ്മൂ, എന്തൊക്കെയാണ് വിഭവങ്ങൾ എന്ന് അറിയാമോ?'), ('A', 'A', 'ഓരോ ദിവസവും കറികൾ മാറാം.'), ('V', 'wide', 'വിശദമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'നാടൻ രുചികൾ\nഅറിഞ്ഞു ആസ്വദിക്കുക', topics.CTAS['food'][0], theme='new',
 cap_ml='കേരള ഊണിന്റെ പ്രത്യേകതകൾ എന്തൊക്കെയാണ്? ഭക്ഷണ കാര്യങ്ങൾ ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടാം. ഈ വീഡിയോ ആർക്കൊക്കെ അയച്ചു കൊടുക്കും?',
 cap_en='What are the specialties of Kerala meals? Food details can vary by boat. Who will you share this video with?',
 cap_mg='Kerala uninte prathyekathakal enthellanu? Food details boatukalil maram.')

duo('fdt089', 'seafood_lover', 'A', 'sunset', '3 കാര്യം: ബോട്ടിലെ ഫുഡ് ചോദിക്കാൻ', [('A', 'wide', 'ലിജോ, ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ സംശയങ്ങൾ ഉണ്ടോ?'), ('V', 'V', 'രശ്മീ, എന്തൊക്കെയാണ് പ്രധാനമായും ചോദിക്കേണ്ടത്?'), ('A', 'A', 'വെജ്, നോൺ വെജ് ചോദിക്കുക.'), ('V', 'wide', 'എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'ഫുഡ് സംശയങ്ങൾ\nഒഴിവാക്കാൻ ഇത് കാണുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ബോട്ടിലെ ഭക്ഷണത്തെക്കുറിച്ച് ചോദിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ. ഈ ചെറിയ ടിപ്സ് യാത്രയ്ക്ക് വലിയ സഹായമാകും. ഈ കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Three important things to ask about food on the boat. This tip will help your trip. Send this reel to your friend starting a shop.',
 cap_mg='Bottile foodine patti chodikkendaya 3 karyangal. Indu yathrakku sahayamakum. Oru shop thudangunna aa koottukaranu ithu ayachu kodukkuka.')

