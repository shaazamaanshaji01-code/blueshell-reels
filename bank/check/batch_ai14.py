# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd059', 'first_booking', 'B', 'jetty', 'ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ\nഎന്തൊക്കെ ചോദിക്കണം?', [('A', 'wide', 'അജ്മലേ, ആദ്യമായ് ബുക്ക് ചെയ്യുമ്പോൾ പല കാര്യങ്ങളും നമ്മൾ വിട്ടുപോകും.'), ('V', 'V', 'ഫാത്തിമാ, എന്തൊക്കെയാണ് പ്രധാനമായും ചോദിക്കേണ്ടത്?'), ('A', 'A', 'ഭക്ഷണം, എസി സമയം എന്നിവ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'കൃത്യമായ വിവരം ഉണ്ടെങ്കിൽ യാത്ര അടിപൊളിയാക്കാം.')],
 'എല്ലാം എഴുതി വാങ്ങൂ,\nസുരക്ഷിതമായി യാത്ര ചെയ്യൂ.', topics.CTAS['check'][0], theme='new',
 cap_ml='ആദ്യമായി ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. വാട്സാപ്പിൽ എല്ലാം എഴുതി വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ ആദ്യ യാത്ര എപ്പോഴാണ്?',
 cap_en='Important things to know for your first Alappuzha houseboat trip. Always get details in writing on WhatsApp. When is your first trip?',
 cap_mg='Adhyamaayi Alappuzha houseboat yathra pokunavar arinjirikkenda karyangal. Whatsappil ellam ezhuthi vangan marakkaruth. Ningalude adhya yathra eppozhanu?')

duo('ckd060', 'big_group_booking', 'B', 'balcony', 'കൂട്ടമായി യാത്ര പോകുമ്പോൾ\nആളുകൾ കൂടിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'വിവേക്, കൂടെ കൂടുതൽ ആളുകൾ വരുമ്പോൾ പിന്നീട് പ്രശ്നം ആകാം.'), ('V', 'V', 'അമ്മൂ, ഇത് എങ്ങനെ മുൻകൂട്ടി ഒഴിവാക്കാം?'), ('A', 'A', 'പരമാവധി അതിഥികളുടെ എണ്ണവും അധിക ആളുകളുടെ നിയമവും ചോദിക്കുക.'), ('V', 'wide', 'കൃത്യമായ കണക്ക് മുൻകൂട്ടി പറയുന്നത് നല്ലതാണ്.')],
 'എണ്ണവും നിയമവും\nകൃത്യമായി അറിയുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂട്ടമായി ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ ആളുകളുടെ എണ്ണത്തെക്കുറിച്ച് വ്യക്തത വരുത്തുക. കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ.',
 cap_en='Get clarity on guest limits when booking a houseboat for a large group. Tag your friends.',
 cap_mg='Koottamaayi houseboat yathra pokunooru aalukalude ennathekkurichu vyakthatha varuthukala. Koottukare tag cheyyu.')

duo('ckd061', 'far_away_booker', 'B', 'home', 'ദൂരെ നിന്നെയാണോ ബുക്കിംഗ്?\nഈ അബദ്ധം പറ്റരുത്.', [('A', 'wide', 'അരുണേ, സ്ഥലത്ത് എത്താതെയുള്ള ബുക്കിംഗിൽ പല തെറ്റുകളും വരാം.'), ('V', 'V', 'സ്നേഹേ, ദൂരെയുള്ളവർ എന്താണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'ബോർഡിംഗ് പോയിന്റും അന്നേദിവസം വിളിക്കേണ്ട നമ്പറും ചോദിച്ചറിയുക.'), ('V', 'wide', 'യാത്ര തുടങ്ങും മുൻപ് തന്നെ എല്ലാം ഉറപ്പിക്കുക.')],
 'സ്ഥലം ഏതെന്ന്\nകൃത്യമായി അറിയുക.', topics.CTAS['check'][0], theme='new',
 cap_ml='ദൂരെ നിന്ന് ആലപ്പുഴ യാത്ര ബുക്ക് ചെയ്യുന്നവർ ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='If booking an Alappuzha trip from afar, confirm the exact boarding point beforehand. Share this with others.',
 cap_mg='Doorayil ninnu Alappuzha yathra book cheyyunnavar boarding point krithyamayi chodichu manassilakkuka. Ee vivaram mattullavarilekku ethikkuka.')

duo('ckd062', 'online_booker', 'A', 'office', 'അഡ്വാൻസ് കൊടുത്ത ശേഷം\nപേടി തോന്നാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പണം നൽകിയ ശേഷം പലർക്കും ചെറിയ ടെൻഷൻ ഉണ്ടാകാറുണ്ട്.'), ('V', 'V', 'നേഹേ, ഈ പേടി മാറാൻ എന്താണ് വഴി?'), ('A', 'A', 'തുക നൽകേണ്ട രീതിയും കൃത്യമായ രസീതിഉം ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും രേഖയായി സൂക്ഷിക്കുക.')],
 'രസീത് ചോദിക്കാൻ\nമടിക്കരുത്.', topics.CTAS['check'][0], theme='faq',
 cap_ml='അഡ്വാൻസ് നൽകിയ ശേഷം രസീത് ചോദിച്ചു വാങ്ങുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know how to get a proper receipt after paying an advance? Send this to your friends.',
 cap_mg='Advance nalkiya sesham raseed chodichu vangunnathu enganeyennu അറിയാമോ? Ee vivarangal suhruthukalkku ayachu kodukku.')

duo('ckt063', 'first_booking', 'B', 'sunset', '3 കാര്യം: ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ്\nഇത് ചോദിക്കണം!', [('A', 'wide', 'ലിജോ, എന്തൊക്കെ കാര്യങ്ങളാണ് പ്രധാനമായും ചോദിക്കേണ്ടത്?'), ('V', 'V', 'രശ്മീ, ഇതിൽ എന്തൊക്കെയാണ് ഉൾപ്പെടുന്നത്?'), ('A', 'A', 'ഭക്ഷണവും എസി സമയവും ക്യാൻസലേഷൻ നിയമങ്ങളും വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'ചെറിയ ശ്രദ്ധ യാത്ര മികച്ചതാക്കും.')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ,\nസൂക്ഷ്മതയോടെ യാത്ര ചെയ്യൂ.', topics.CTAS['check'][0], theme='tip',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് ചോദിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ. ഈ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 important things to ask before booking a boat. Send this to friends planning a trip.',
 cap_mg='Boat book cheyyum munpu chodichenda pradhanappetta 3 karyangal. Ee trip plan cheyyunna koottukarkku ayachu kodukku.')

