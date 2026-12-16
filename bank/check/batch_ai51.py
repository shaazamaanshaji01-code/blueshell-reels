# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd221', 'avoid_surprises', 'B', 'office', 'ഹൗസ്ബോട്ടിൽ എസി എപ്പോൾ കിട്ടും?\nബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കൂ', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ടിൽ എപ്പോഴും എസി കിട്ടില്ലേ? ഉച്ചക്ക് നല്ല ചൂടായിരിക്കില്ലേ?'), ('V', 'V', 'നേഹേ, പല ബോട്ടുകളിലും എസി രാത്രി മാത്രമാണ് പ്രവർത്തിക്കുന്നത്.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? പകൽ സമയത്ത് എസി വേണമെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'എസി ജനറേറ്ററിലാണ് പ്രവർത്തിക്കുന്നത്. മിക്ക ബോട്ടിലും രാത്രി എട്ട് മുതൽ രാവിലെ വരെയാണ് സമയം.'), ('V', 'V', 'പകൽ എസി വേണമെങ്കിൽ അത് ബുക്കിംഗിന് മുൻപേ ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, എസി സമയം കൃത്യമായി അറിഞ്ഞിട്ട് ഇനി ബുക്ക് ചെയ്യാം.')],
 'എസി സമയം കൃത്യമായി\nഎഴുതി വാങ്ങുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ എസി സമയം ചോദിക്കാൻ മറക്കരുത്. പല ബോട്ടുകളിലും രാത്രി മാത്രമാണ് എസി ലഭ്യമാകുന്നത്. പകൽ സമയം വേണമെങ്കിൽ മുൻകൂട്ടി അറിയിക്കണോ?',
 cap_en='Ask about AC hours before booking your Alleppey houseboat. Most boats provide AC only at night. Do you need it during the day too?',
 cap_mg='Alleppey houseboat bookingil AC hours chodikkan marakkallu. Rathri mathram AC ulla botukalund. Pakal venamenkil mune chodikkumo?')

duo('ckd223', 'burned_before', 'B', 'home', 'ബോട്ട് ഫോട്ടോ കണ്ട് പണി കിട്ടിയോ?\nവീഡിയോ ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'അരുണേ, കഴിഞ്ഞ തവണ ഫോട്ടോയിൽ കണ്ട ബോട്ടല്ല എനിക്ക് കിട്ടിയത്, വല്ലാത്ത ചതിയായി പോയി.'), ('V', 'V', 'സ്നേഹേ, പഴയ ഫോട്ടോകൾ കണ്ട് ബുക്ക് ചെയ്താൽ ഇങ്ങനെ സംഭവിക്കാം.'), ('A', 'A', 'ഇനി ഇത് ആവർത്തിക്കാതിരിക്കാൻ എന്താണ് ഒരു വഴി?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന ബോട്ടിന്റെ പേരും ഇപ്പോഴത്തെ അവസ്ഥ കാണിക്കുന്ന വീഡിയോയും ചോദിക്കണം.'), ('V', 'V', 'ബാത്റൂമും ബെഡ്റൂമും വൃത്തിയുള്ളതാണോ എന്ന് വീഡിയോ കണ്ട് ഉറപ്പുവരുത്തുക.'), ('A', 'wide', 'ശരിയാണ്, ഇനി മുതൽ വീഡിയോ കണ്ടിട്ട് മാത്രമേ ഞാൻ പണം അയക്കൂ.')],
 'ബോട്ടിലെ പുതിയ വീഡിയോ\nചോദിച്ചു വാങ്ങുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ വെറും ഫോട്ടോ മാത്രം വിശ്വസിക്കരുത്. ബോട്ടിന്റെ പേരും ഇപ്പോഴത്തെ വീഡിയോയും ചോദിച്ചു വാങ്ങുക. നിങ്ങൾ വീഡിയോ ചോദിക്കാറുണ്ടോ?',
 cap_en="Don't trust old photos for houseboat booking. Always ask for the boat's name and a recent video. Do you check videos before booking?",
 cap_mg='Houseboat bookinginu mumpu recent video chodikkanam. Photo pole avanam ennilla. Ningal video chodikkarundo?')

duo('ckd225', 'first_booking', 'A', 'homestay', 'അഡ്വാൻസ് പണം അയക്കും മുൻപ്\nഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ജോമോനേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യാൻ അഡ്വാൻസ് അയക്കാൻ പറഞ്ഞു, പേടിയാവുന്നു.'), ('V', 'V', 'ടീനേ, ആർക്കാണ് പണം അയക്കുന്നത് എന്നും റിസീറ്റ് കിട്ടുമോ എന്നും ചോദിക്കണം.'), ('A', 'A', 'അഡ്വാൻസ് കൊടുത്താൽ ബുക്കിംഗ് ഉറപ്പാണെന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'ബോട്ടിന്റെ പേരും തീയതിയും കാണിച്ചുള്ള ഒഫീഷ്യൽ റിസീറ്റ് വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'V', 'ബാക്കി തുക എപ്പോൾ നൽകണം എന്നും മുൻകൂട്ടി സംസാരിക്കണം.'), ('A', 'wide', 'ശരി, റിസീറ്റ് കിട്ടുമെന്ന് ഉറപ്പാക്കിയിട്ട് ഞാൻ പണം അയക്കാം.')],
 'അഡ്വാൻസ് അയച്ചാൽ\nറിസീറ്റ് വാങ്ങുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗിന് അഡ്വാൻസ് അയക്കുമ്പോൾ ശ്രദ്ധിക്കുക. പണം അയക്കുന്നതിന് മുൻപ് റിസീറ്റ് ചോദിച്ചു വാങ്ങണം. നിങ്ങൾ റിസീറ്റ് വാങ്ങാറുണ്ടോ?',
 cap_en='Be careful while paying advance for houseboat booking. Always ask for an official receipt. Do you ask for receipts?',
 cap_mg='Houseboat bookinginu advance kodukkumbol receipt chodikkanam. Ithu nalla oru sheelamanu. Ningal receipt vangarundo?')

duo('ckd226', 'big_group_booking', 'A', 'office', 'പകുതി വഴിയിൽ ക്രൂയിസ് നിർത്തിയാലോ?\nസമയം നേരത്തെ ചോദിക്കൂ', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ടിൽ എത്ര സമയം കറങ്ങാൻ കിട്ടും? ചിലർ നേരത്തെ നിർത്തുമെന്ന് കേട്ടു.'), ('V', 'V', 'നേഹേ, ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയവും ക്രൂയിസ് സമയവും കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'വാക്കാൽ പറഞ്ഞാൽ മതിയോ? പിന്നീട് മാറ്റം വന്നാലോ?'), ('V', 'wide', 'ഒരിക്കലും പോരാ, ഭക്ഷണം, എസി സമയം, ക്രൂയിസ് സമയം എന്നിവ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'എന്തൊക്കെ കാര്യങ്ങൾ ഉൾപ്പെടുന്നു എന്ന് കൃത്യമായി അറിഞ്ഞാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.'), ('A', 'wide', 'ഇനി മുതൽ എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'യാത്ര പോകുന്ന സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ സമയത്തെ ചൊല്ലിയുള്ള തർക്കങ്ങൾ ഒഴിവാക്കാൻ എല്ലാം എഴുതി വാങ്ങുക. ആലപ്പുഴക്ക് പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Avoid timing disputes during your houseboat trip by getting everything in writing. Send this to a friend planning a trip.',
 cap_mg='Houseboat cruise timings WhatsApp-il ezhuthi vangu. Alappuzha pokunna koottukaranu ithu ayachu kodukkuka.')
