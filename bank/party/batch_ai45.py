# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd197', 'birthday', 'B', 'houseboat', 'ബേർത്ഡേ ആഘോഷം ബോട്ട്-ഇൽ ചെയ്യാമോ?', [('A', 'wide', 'ബൈജൂ, ബർത്ത്ഡേ ആഘോഷം ബോട്ട്-ഇൽ ചെയ്യാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും ചെയ്യാം, എന്നാൽ മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങൾ നമ്മൾ പ്രത്യേകം ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'ഡെക്കറേഷൻ, കേക്ക് എന്നിവയുടെ കാര്യങ്ങൾ ചോദിച്ചറിയുക.'), ('V', 'V', 'റൂട്ട്, സമയം, ബാക്കി സൗകര്യങ്ങൾ എന്നിവയും എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ ഇത് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്താം.')],
 'ആഘോഷങ്ങൾക്കായി വാട്സാപ്പിൽ\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബർത്ത്ഡേ ആഘോഷങ്ങൾ ബോട്ട്-ഇൽ പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം? ഈ കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ. സുഹൃത്തുക്കൾക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a birthday celebration on a boat? Here is what you need to ask. Send this to a friend who needs it.',
 cap_mg='Birthday aaghosham boat-il plan cheyyumpol enthokke chodikkanam? ee karyangal whatsapp-il chodichu manassilakkukoo. Friends-inu ee video anachhu kodukkoo.')

duo('ptd198', 'anniversary', 'B', 'sunset', 'സർപ്രൈസ് സൺസെറ്റ്-ഇൽ പ്ലാൻ ചെയ്യാം.', [('A', 'wide', 'ലിജോ, സർപ്രൈസ് സൺസെറ്റ്-ഇൽ പ്ലാൻ ചെയ്യുന്നത് എങ്ങനെ?'), ('V', 'V', 'രശ്മീ, സമയം വളരെ പ്രധാനമാണ്, കൃത്യമായി ക്രമീകരിക്കണം.'), ('A', 'A', 'ടൈമിംഗ് തെറ്റിയാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'യാത്രയുടെ സമയക്രമം മുൻകൂട്ടി ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'V', 'സൺസെറ്റ് കാണുന്ന സമയം റൂട്ടിൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ എന്ന് നോക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് യാത്രയ്ക്ക് മുൻപ് തന്നെ ചോദിച്ചു നോക്കാം.')],
 'കൃത്യമായ ടൈമിംഗ്\nഉറപ്പുവരുത്തുക', topics.CTAS['party'][0], theme='new',
 cap_ml='സൺസെറ്റ് സമയം സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്. ഈ വിവരം വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Planning a sunset surprise? Check the timing in advance. Send this to your travel partner.',
 cap_mg='Sunset samayam surprise plan cheyyumpol shraddhikkendathu. ee vivaram whatsapp-il chodichu manassilakkukoo.')
