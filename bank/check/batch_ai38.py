# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd154', 'online_booker', 'A', 'office', 'എസി രാത്രി മാത്രം ആണോ?\nബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കണം', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ടിൽ എസി രാത്രി മാത്രമാണോ അതോ പകലും ഉണ്ടോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'നേഹേ, അത് പല ബോട്ടിലും പല രീതിയിൽ ആയിരിക്കില്ലേ?'), ('A', 'A', 'അതെ, അതുകൊണ്ട് എസി വർക്ക് ചെയ്യുന്ന കൃത്യം സമയം വാട്സാപ്പിൽ എഴുതി ചോദിച്ച് വാങ്ങണം.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിക്കുന്നത് തന്നെയാ നല്ലത്.')],
 'എസി സമയം മുൻകൂട്ടി\nഎഴുതി ചോദിക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ എസി സമയം പലപ്പോഴും തർക്കത്തിന് കാരണമാകാറുണ്ട്. ബുക്കിംഗിന് മുൻപ് ഇത് കൃത്യമായി ചോദിക്കണം. ഈ കാര്യങ്ങൾ എഴുതി വാങ്ങുന്നത് ഉറപ്പാണോ?',
 cap_en='AC hours in houseboats can vary by boat. Always confirm the exact timings on WhatsApp before paying the advance. Do you ask for this in writing?',
 cap_mg='Houseboat-il AC hours pala tharithil aavam. Booking-nu munpu ithu WhatsApp-il ezhuthi vaanguka. Ithu chodikkaarundo?')

duo('ckd155', 'burned_before', 'B', 'home', 'ബോട്ട് ഫോട്ടോ പോലെ തന്നെ ആണോ?\nറീസെന്റ് വീഡിയോ ചോദിക്കൂ', [('A', 'wide', 'അരുണേ, പഴയ ഫോട്ടോ കണ്ട് ബുക്ക് ചെയ്തിട്ട് അവസാനം ബോട്ട് മാറിപ്പോയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, അതിന് ഒരു വഴിയുണ്ട്, ഫോട്ടോ മാത്രം പോരാ എന്ന് പറയണം.'), ('A', 'A', 'ബോട്ടിലെ ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ ലേറ്റസ്റ്റ് വീഡിയോയും പേരും ചോദിക്കണം.'), ('V', 'wide', 'അത് കണ്ട് ബോധ്യപ്പെട്ട ശേഷം മാത്രം അഡ്വാൻസ് നൽകുക.')],
 'ഫോട്ടോ മാത്രം പോരാ\nവീഡിയോ ചോദിക്കുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ വെറും ഫോട്ടോ മാത്രം വിശ്വസിക്കരുത്. ബോട്ടിലെ ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ ഒരു ലേറ്റസ്റ്റ് വീഡിയോ ആവശ്യപ്പെടുക. നിങ്ങൾ വീഡിയോ ചോദിക്കാറുണ്ടോ?',
 cap_en="Don't rely only on photos when booking a houseboat. Ask for a recent video and the boat's name to see its current condition. Do you check videos?",
 cap_mg='Houseboat book cheyyumbol photo maathram nokkaruthu. Recent video chodichu manassilaakkuka. Ningal video chodikkaarundo?')

duo('ckd156', 'far_away_booker', 'B', 'balcony', 'യാത്രയിൽ എന്തൊക്കെ ഉൾപ്പെടുന്നു?\nവാട്സാപ്പിൽ എഴുതി വാങ്ങണം', [('A', 'wide', 'വിവേക്, ഭക്ഷണവും ക്രൂയിസിംഗ് സമയവും ഒക്കെ നമ്മൾ ഉദ്ദേശിച്ച പോലെ കിട്ടുമോ?'), ('V', 'V', 'അമ്മൂ, വാക്കാലുള്ള ഉറപ്പ് മാത്രം വിശ്വസിക്കരുത്, എല്ലാം വാട്സാപ്പിൽ ലിസ്റ്റ് ആയി വാങ്ങണം.'), ('A', 'A', 'ഭക്ഷണം, എസി സമയം, ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് എന്നിവ കൃത്യമായി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി കിട്ടിയാൽ പിന്നെ പേടിക്കാനില്ലല്ലോ.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് പാക്കേജിൽ എന്തൊക്കെ ഉൾപ്പെടുന്നു എന്ന് കൃത്യമായി അറിഞ്ഞിരിക്കണം. ഭക്ഷണവും സമയവും എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കും. ഇത് ചെയ്യാറുണ്ടോ?',
 cap_en='Know exactly what is included in your houseboat trip. Get details like meals, AC hours, and timings in writing on WhatsApp. Do you get it in writing?',
 cap_mg='Houseboat-il enthokke ulppedunnu ennu vyakthamayi ariyanam. Meals, AC hours, timings ellam ezhuthi vaanguka. Ithu cheyyaarkundo?')

duo('ckd157', 'first_booking', 'B', 'sunset', 'അഡ്വാൻസ് കൊടുത്താൽ റിസീറ്റ് വേണം\nപണം അയക്കും മുൻപ് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ലിജോ, അഡ്വാൻസ് പണം അയച്ചു കഴിഞ്ഞാൽ പിന്നെ എങ്ങനെ ഉറപ്പിക്കും?'), ('V', 'V', 'രശ്മീ, ആർക്കാണോ പണം അയക്കുന്നത് അവരുടെ കയ്യിൽ നിന്ന് റിസീറ്റ് ചോദിക്കണം.'), ('A', 'A', 'അഡ്വാൻസ് എത്ര നൽകി എന്നും ബാക്കി എത്ര ഉണ്ടെന്നും അതിൽ ഉണ്ടാവണം.'), ('V', 'wide', 'പണം അയച്ചതിന്റെ സ്ക്രീൻഷോട്ടും റിസീറ്റും സൂക്ഷിച്ചു വെക്കുക.')],
 'അഡ്വാൻസ് നൽകിയാൽ\nറിസീറ്റ് വാങ്ങുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗിന് പണം അയക്കുമ്പോൾ കൃത്യമായ റിസീറ്റ് ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. ഇത് നിങ്ങളുടെ ബുക്കിംഗ് ഉറപ്പാക്കാനുള്ള രേഖയാണ്. നിങ്ങൾ റിസീറ്റ് ചോദിക്കാറുണ്ടോ?',
 cap_en='Always ask for a receipt after paying the advance for a houseboat booking. It should state the advance paid and balance due. Do you keep receipts?',
 cap_mg='Advance koduthaal receipt chodichu vaangan marakkaruthu. Ithu booking urappikkaan sahayikkum. Ningal receipt vaangikkaarundo?')

duo('ckd158', 'online_booker', 'A', 'home', 'മഴ വന്നാൽ റീഫണ്ട് ഉണ്ടോ?\nക്യാൻസലേഷൻ റൂൾ ചോദിക്കണം', [('A', 'wide', 'അരുണേ, യാത്രയുടെ ദിവസം മഴ വന്നാൽ നമ്മുടെ പണം തിരിച്ചു കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, ഓരോ ബോട്ടിനും ഓരോ ക്യാൻസലേഷൻ നിയമങ്ങൾ ആയിരിക്കും ഉണ്ടാവുക.'), ('A', 'A', 'മോശം കാലാവസ്ഥ വന്നാൽ എന്ത് ചെയ്യണം എന്ന് മുൻകൂട്ടി എഴുതി വാങ്ങണം.'), ('V', 'wide', 'ബുക്കിംഗിന് മുൻപ് ഈ കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുന്നത് എപ്പോഴും നല്ലതാണ്.')],
 'ക്യാൻസലേഷൻ നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='മഴയോ മറ്റ് സാഹചര്യങ്ങളോ കാരണം യാത്ര മുടങ്ങിയാൽ റീഫണ്ട് എങ്ങനെ എന്ന് മുൻകൂട്ടി അറിഞ്ഞിരിക്കണം. ക്യാൻസലേഷൻ റൂൾസ് ബുക്കിംഗിന് മുൻപ് ചോദിക്കുക. ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Understand the cancellation and refund rules before booking your houseboat. Rules regarding weather conditions vary by boat. Do you check these rules?',
 cap_mg='Mazha vannal refund engane ennu munkootti chodichu manassilaakkuka. Cancellation rules ariyanam. Ningal ithu chodikkaarundo?')
