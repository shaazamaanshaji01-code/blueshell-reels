# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd054', 'first_booking', 'A', 'houseboat', 'ഫോട്ടോ മാത്രം കണ്ട് ബുക്ക് ചെയ്യാമോ?', [('A', 'wide', 'ബൈജൂ, ഫോട്ടോയിൽ കാണുന്ന ബോട്ട് തന്നെ കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ലെങ്കിൽ പിന്നെ എങ്ങനെ മനസ്സിലാക്കും?'), ('A', 'A', 'അസൽ ബോട്ടിന്റെ പുതിയ വീഡിയോ ചോദിക്കൂ.'), ('V', 'wide', 'കണ്ണ് കൊണ്ട് കണ്ടറിഞ്ഞു മാത്രം ഉറപ്പിക്കുക.')],
 'യഥാർത്ഥ വീഡിയോ കാണുക\nതട്ടിപ്പിൽ വീഴാതെ നോക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഫോട്ടോ മാത്രം കണ്ട് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കുക. യഥാർത്ഥ വീഡിയോ ചോദിച്ചു വാങ്ങണം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Be careful when booking a boat just by seeing photos. Always ask for a recent video. Share this tip with others.',
 cap_mg='ഫോട്ടോ മാത്രം കണ്ട് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കുക. യഥാർത്ഥ വീഡിയോ ചോദിച്ചു വാങ്ങണം. Share this video with a friend who needs it.')

duo('ckd055', 'online_booker', 'A', 'jetty', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങിയോ?', [('A', 'wide', 'അജ്മലേ, പറഞ്ഞ കാര്യങ്ങൾ ഒന്നും രേഖയായി ഇല്ലേ?'), ('V', 'V', 'ഫാത്തിമാ, പിന്നെ എന്തിന് അഡ്വാൻസ് നൽകി?'), ('A', 'A', 'എസി സമയവും ഭക്ഷണവും എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'വാക്ക് മാത്രം വിശ്വസിച്ചു ചെന്നാൽ പണി കിട്ടും.')],
 'എഴുതി വാങ്ങിയില്ലെങ്കിൽ\nയാത്ര പാളിപ്പോകാം', topics.CTAS['check'][0], theme='crm',
 cap_ml='വാക്കുകൾ വിശ്വസിച്ച് പണം നൽകരുത്. എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ അടുത്ത യാത്രയ്ക്ക് ഇത് ഉപകാരപ്പെടുമോ?',
 cap_en="Don't trust mere words. Get everything in writing on WhatsApp. Will this help your next trip?",
 cap_mg='വാക്കുകൾ വിശ്വസിച്ച് പണം നൽകരുത്. എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. Will this help your next trip?')

duo('ckd056', 'burned_before', 'B', 'canal', 'അഡ്വാൻസ് കൊടുത്ത ശേഷം ടെൻഷൻ ആണോ?', [('A', 'wide', 'സുനിലേ, തുക നൽകിയ ശേഷം രസീത് കിട്ടിയില്ലേ?'), ('V', 'V', 'പ്രിയേ, ഇനി ആരെ ബന്ധപ്പെടും എന്ന് ആശങ്കയുണ്ടോ?'), ('A', 'A', 'ആർക്കാണ് പണം നൽകിയത് എന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'കൃത്യമായ രസീത് കൈയിൽ കരുതുക.')],
 'രസീത് ചോദിച്ചു വാങ്ങുക\nസുരക്ഷിതമായി യാത്ര ചെയ്യുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='അഡ്വാൻസ് തുക നൽകിയാൽ ഉടൻ രസീത് വാങ്ങണം. ആർക്കാണ് പണം നൽകിയത് എന്ന് കൃത്യമായി അറിയുക. ഈ കാര്യം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.',
 cap_en='Always get a receipt after paying the advance. Know who you are paying to. Share this important tip.',
 cap_mg='അഡ്വാൻസ് തുക നൽകിയാൽ ഉടൻ രസീത് വാങ്ങണം. ആർക്കാണ് പണം നൽകിയത് എന്ന് കൃത്യമായി അറിയുക. Share this important tip with others.')
