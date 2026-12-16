# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd214', 'avoid_surprises', 'A', 'office', 'ഹൗസ്ബോട്ടിൽ എസി രാത്രി മാത്രം ആണോ?\nഇതൊന്ന് ചോദിച്ചു നോക്കൂ', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എസി എപ്പോഴൊക്കെ കിട്ടുമെന്ന് ഒന്ന് പറയുമോ?'), ('V', 'V', 'നേഹേ, പല ബോട്ടുകളിലും എസി രാത്രി മാത്രമാണ് പ്രവർത്തിക്കുന്നത്, പ്രത്യേകിച്ചും ജനറേറ്റർ ഉപയോഗിക്കുന്നവയിൽ.'), ('A', 'A', 'അപ്പോൾ ഉച്ചയ്ക്ക് ബോട്ടിനുള്ളിൽ ഇരിക്കുമ്പോൾ നല്ല ചൂട് അനുഭവപ്പെടില്ലേ?'), ('V', 'wide', 'ലിവിംഗ് ഏരിയ തുറന്നതായതുകൊണ്ട് ഉച്ചയ്ക്ക് ചൂട് ഉണ്ടായേക്കാം, അതുകൊണ്ട് എസി സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'കൃത്യമായി എത്ര മണി മുതൽ എത്ര മണി വരെ എസി കിട്ടുമെന്ന് മുൻകൂട്ടി ചോദിക്കുന്നത് സർപ്രൈസുകൾ ഒഴിവാക്കും.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ എസി സമയം കൂടി ചോദിച്ചിട്ട് അഡ്വാൻസ് അയക്കാം.')],
 'എസി സമയം കൃത്യമായി\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ എസി സമയം വളരെ പ്രധാനമാണ്. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിച്ചോ? കൂടുതൽ വിവരങ്ങൾക്കായി വീഡിയോ കാണുക.',
 cap_en='AC hours vary in Alleppey houseboats. Did you check the exact timings before booking? Watch for details.',
 cap_mg='Alleppey houseboat-il AC timing oru pradhana karyamanu. Booking-nu munpu ithu chodicho? Kooduthal details video-yil.')

duo('ckd218', 'burned_before', 'A', 'veranda', 'മഴ വന്നാൽ റഫണ്ട് കിട്ടുമോ?\nക്യാൻസലേഷൻ നിയമം അറിയണം', [('A', 'wide', 'ബാലാ, യാത്രയുടെ അന്ന് നല്ല മഴ വന്നാൽ നമുക്ക് പൈസ തിരിച്ചു കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിനും ക്യാൻസലേഷൻ നിയമങ്ങൾ വ്യത്യസ്തമായിരിക്കും, അത് മുൻപേ ചോദിക്കണം.'), ('A', 'A', 'മഴ കാരണം യാത്ര മുടങ്ങിയാൽ അഡ്വാൻസ് വെറുതെ പോകുമോ?'), ('V', 'wide', 'കാലാവസ്ഥ മോശമായാൽ റഫണ്ട് തരുമോ അതോ മറ്റൊരു ദിവസം യാത്ര തരുമോ എന്ന് ചോദിച്ചു വെക്കണം.'), ('V', 'V', 'ബുക്കിംഗ് സമയത്ത് തന്നെ വാട്സാപ്പിൽ ഈ വിവരങ്ങൾ എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്.'), ('A', 'wide', 'ഇക്കാര്യം ഞാൻ ഇതുവരെ ചിന്തിച്ചിരുന്നില്ല, ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'ക്യാൻസലേഷൻ റൂൾ\nമുൻപേ ചോദിക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='മഴയോ മറ്റ് കാരണങ്ങളോ കൊണ്ട് യാത്ര മുടങ്ങിയാൽ എന്ത് സംഭവിക്കും? ബുക്കിംഗിന് മുൻപ് ക്യാൻസലേഷൻ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം.',
 cap_en='What happens if it rains on your trip day? Check the cancellation and refund rules before paying the advance.',
 cap_mg='Mazha vannaal cancellation rule enthaanu? Advance kodukkunnu munpu ithu chodichu manassilaakkuka.')

duo('ckd219', 'far_away_booker', 'A', 'home', 'അഡ്വാൻസ് കൊടുത്താൽ റിസീറ്റ്?\nഇതൊന്ന് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, ദൂരെയുള്ള ഒരാൾക്ക് ഗൂഗിൾ പേ വഴി അഡ്വാൻസ് അയക്കുമ്പോൾ പേടിയാവുന്നു.'), ('V', 'V', 'സ്നേഹേ, അഡ്വാൻസ് അയക്കുന്നതിന് മുൻപ് ആർക്കാണ് അയക്കുന്നത് എന്ന് കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'പണം അയച്ചു കഴിഞ്ഞാൽ പിന്നെ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'പണം ലഭിച്ചുവെന്ന് കാണിക്കുന്ന ഒരു റിസീറ്റ് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്.'), ('V', 'V', 'ബോട്ടിന്റെ പേരും യാത്രയുടെ തീയതിയും റിസീറ്റിൽ ഉണ്ടെന്ന് ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'ശരിയാണ്, അയച്ചു കഴിഞ്ഞാൽ ഉടനെ തന്നെ റിസീറ്റ് ചോദിക്കാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='നാട്ടിൽ ഇല്ലാത്തവർ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അഡ്വാൻസ് അയക്കാൻ മടിക്കാറുണ്ട്. റിസീറ്റ് ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. ഇത് ഗൾഫിലുള്ളവർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Booking from abroad? Always ask for a receipt after paying the advance for your houseboat. Send this to a friend in the Gulf.',
 cap_mg='Nattil illathavar houseboat book cheyyumbol receipt chodichu vanganam. Send this to someone in Gulf.')

duo('ckt220', 'big_group_booking', 'B', 'veranda', '3 കാര്യം: കൂട്ടമായി\nയാത്ര പോകുമ്പോൾ', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ ഒരു വലിയ ഗ്രൂപ്പായി ആലപ്പുഴയ്ക്ക് പോകുന്നുണ്ട്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, ആദ്യം ബെഡ്റൂമുകളുടെ എണ്ണവും പരമാവധി എത്ര പേർക്ക് കയറാം എന്നും ചോദിക്കണം.'), ('A', 'A', 'കൂടുതൽ ആളുകൾ വന്നാൽ ബോട്ട് മാറ്റേണ്ടി വരുമോ?'), ('V', 'wide', 'അധിക ആളുകൾക്ക് അനുമതി ഉണ്ടോ എന്നും അതിന് എന്തെങ്കിലും നിബന്ധനകൾ ഉണ്ടോ എന്നും ചോദിക്കണം.'), ('V', 'V', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർക്കുള്ള ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാവരുടെയും സുരക്ഷയും സൗകര്യവും നോക്കി മാത്രം ബുക്ക് ചെയ്യാം.')],
 'ഗ്രൂപ്പ് യാത്രയ്ക്ക് മുൻപ്\nഇത് ചോദിക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='കൂട്ടുകാരുമായോ കുടുംബവുമായോ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ഈ 3 കാര്യങ്ങൾ ബുക്കിംഗിന് മുൻപ് ഉറപ്പുവരുത്തുക.',
 cap_en='Planning a group trip to Alleppey? Check these 3 things about guest limits and safety before you book your houseboat.',
 cap_mg='Group yathra Alleppey-ilekk plan cheyyunundo? Ee 3 karyangal booking-nu munpu chodikkaan marakkalle.')

