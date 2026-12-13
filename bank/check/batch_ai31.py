# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd125', 'first_booking', 'B', 'houseboat', 'എസി രാത്രി മാത്രം ആണോ? ഇത് ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, എസി എപ്പോൾ മുതൽ പ്രവർത്തിക്കും?'), ('V', 'V', 'ലക്ഷ്മീ, രാത്രി മാത്രമാണോ എസി നൽകുന്നത്?'), ('A', 'A', 'സമയം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ'), ('V', 'wide', 'തുടക്കക്കാർ ഈ കാര്യം മറക്കരുത്.')],
 'കൃത്യമായ വിവരം\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എസി സമയത്തെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുക. ആലപ്പുഴ യാത്രയിൽ ഈ വിവരം അറിയാമോ?',
 cap_en='First time booking a houseboat? Always ask about AC timings on WhatsApp before paying. Did you know this tip for your Alappuzha trip?',
 cap_mg='First time booking a houseboat? AC timings chodikkan marakkalle. WhatsApp-il ezhuthi vanguka. Alappuzha trip-il ithu ariyamo?')

duo('ckd126', 'online_booker', 'B', 'jetty', 'ബോട്ട് ഫോട്ടോ പോലെ തന്നെ ആണോ?', [('A', 'wide', 'അജ്മലേ, ഫോട്ടോ മാത്രം കണ്ട് തീരുമാനിക്കരുത്'), ('V', 'V', 'ഫാത്തിമാ, യഥാർത്ഥ ബോട്ട് ഇപ്പോൾ എങ്ങനെയുണ്ട്?'), ('A', 'A', 'റീസെന്റ് വീഡിയോ ചോദിച്ചു നോക്കൂ'), ('V', 'wide', 'വ്യക്തത ഉറപ്പാക്കാൻ ഇത് സഹായിക്കും.')],
 'യഥാർത്ഥ വീഡിയോ\nചോദിച്ചു വാങ്ങുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഫോട്ടോകൾ കണ്ട് മാത്രം ബോട്ട് ബുക്ക് ചെയ്യരുത്. റീസെന്റ് വീഡിയോ ചോദിച്ചു നോക്കൂ. ആലപ്പുഴ ബാക്ക്വാട്ടർ യാത്ര സുരക്ഷിതമാക്കൂ.',
 cap_en="Don't book based on photos alone. Always ask for a recent video of the boat. Make your Alappuzha backwater trip smooth.",
 cap_mg='Photos matram kandu book cheyyaruthu. Recent video chodichu nokku. Alappuzha backwaters trip-il ithu shradhikkuka.')

duo('ckd129', 'burned_before', 'A', 'homestay', 'മഴ വന്നാൽ ക്യാൻസലേഷൻ റൂൾ എന്താണ്?', [('A', 'wide', 'ജോമോനേ, കാലാവസ്ഥ മോശമായാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ടീനേ, റീഫണ്ട് നിയമങ്ങൾ വ്യക്തമായി ചോദിക്കൂ'), ('A', 'A', 'വ്യവസ്ഥകൾ ബുക്ക് ചെയ്യും മുൻപ് അറിയുക'), ('V', 'wide', 'നഷ്ടങ്ങൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'റൂളുകൾ കൃത്യമായി\nമനസ്സിലാക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='മഴയോ മോശം കാലാവസ്ഥയോ വന്നാൽ ക്യാൻസലേഷൻ റൂൾ എന്താണെന്ന് അറിയാമോ? ആലപ്പുഴ യാത്രയ്ക്ക് മുൻപ് ചോദിക്കുക.',
 cap_en='What is the cancellation rule if it rains? Know the refund policy before booking your Alleppey trip.',
 cap_mg='Mazha vannal cancellation rule enthannu? Alleppey trip-il ithu munpu thanne chodichu manassilakkuka.')
