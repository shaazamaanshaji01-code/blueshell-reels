# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd138', 'birthday', 'A', 'houseboat', 'ബേർത്ഡേ ആഘോഷം ബോട്ട്-ഇൽ ചെയ്യാമോ?\nഅറിയേണ്ടത് 3 കാര്യം', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ ആഘോഷങ്ങൾ ചെയ്യാൻ സാധിക്കും'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെ ക്രമീകരിക്കാൻ പറ്റും?'), ('A', 'A', 'ആദ്യം വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ'), ('V', 'wide', 'വ്യക്തത വരുത്തുക എല്ലാ കാര്യത്തിലും')],
 'ആഘോഷങ്ങൾ സുരക്ഷിതമായി\nനടത്തുക എന്നും', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ ജന്മദിനം ആഘോഷിക്കുന്നത് എങ്ങനെ എന്ന് അറിയാമോ. ഓപ്പറേറ്ററോട് കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Curious about celebrating birthdays on a houseboat? Always ask the operator in advance. Send this video to your friend.',
 cap_mg='Houseboat-il birthday celebrate cheyyunnathu engane ennariyamo. Operator-odu karyangal chodikku. Indha video unga friend-ku send pannunga.')

duo('ptt139', 'anniversary', 'B', 'sunset', '3 കാര്യം: ആനിവേഴ്സറി\nയാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ലിജോ, സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നവർ ശ്രദ്ധിക്കുക'), ('V', 'V', 'രശ്മീ, സമയം എങ്ങനെ ക്രമീകരിക്കണം?'), ('A', 'A', 'ഡെക്കറേഷൻ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ'), ('V', 'wide', 'എഴുതി വാങ്ങി സൂക്ഷിക്കുക വിവരങ്ങൾ')],
 'കരുതലോടെ ചെയ്യുക\nഓരോ കാര്യവും', topics.CTAS['party'][0], theme='tip',
 cap_ml='ആനിവേഴ്സറി യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Important things to keep in mind while planning an anniversary trip. Get everything in writing. Share this with someone who needs it.',
 cap_mg='Anniversary trip plan cheyumbol shraddhikkanulla karyangal. Whatsapp-il chodichu urappu varuthu. Indha reel share pannunga.')
