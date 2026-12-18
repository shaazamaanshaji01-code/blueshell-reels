# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd343', 'big_gang', 'B', 'houseboat', 'വലിയ ഗ്രൂപ്പിന് ഒരു ബോട്ട്\nമതിയോ എന്ന് എങ്ങനെ തീരുമാനിക്കും?', [('A', 'wide', 'ബൈജൂ, നമ്മുടെ വലിയ ഗ്രൂപ്പിന് ഒരു ഹൗസ്ബോട്ട് മതിയോ അതോ രണ്ട് വേണോ?'), ('V', 'V', 'ലക്ഷ്മീ, അത് ഓരോ ബോട്ടിന്റെയും കപ്പാസിറ്റി അനുസരിച്ചാണ് മാറുന്നത്.'), ('A', 'A', 'എത്ര പേർക്ക് ഒരു ബോട്ടിൽ സുഖമായി യാത്ര ചെയ്യാം?'), ('V', 'wide', 'ബോട്ടിലെ ബെഡ്റൂമുകളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്.'), ('V', 'V', 'നിങ്ങളുടെ കൃത്യമായ എണ്ണം പറഞ്ഞു എത്ര ബെഡ്റൂം കിട്ടുമെന്ന് വാട്സാപ്പിൽ കൺഫേം ചെയ്യണം.'), ('A', 'wide', 'എന്നാൽ ഉടനെ തന്നെ അവരോട് ചോദിച്ചു മെസ്സേജ് വാങ്ങാം.')],
 'ആളെണ്ണം പറഞ്ഞ്\nറൂമുകൾ ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ വലിയ ഗ്രൂപ്പുകൾക്ക് എത്ര റൂം വേണമെന്ന് എങ്ങനെ അറിയാം? ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിച്ചു ഉറപ്പാക്കൂ. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='How many rooms do you need for a large group in a houseboat? Confirm the guest limit in writing before booking. Any doubts?',
 cap_mg='Big groupinu ethra rooms venam ennu engane ariyam? Bookinginu munpu chodhichu urappakkoo. Doubts undo?')

duo('grd345', 'college_friends', 'B', 'classroom', 'ഗ്രൂപ്പ് സൈസ് മാറിയാൽ\nബുക്കിംഗിനെ ബാധിക്കുമോ?', [('A', 'wide', 'ആദർശേ, ട്രിപ്പിന് വരാമെന്ന് പറഞ്ഞവർ കുറഞ്ഞാൽ ബുക്ക് ചെയ്ത ബോട്ട് മാറ്റേണ്ടി വരുമോ?'), ('V', 'V', 'നിമ്മീ, തീർച്ചയായും, ആളെണ്ണം കുറഞ്ഞാലോ കൂടിയാലോ ബോട്ടിന്റെ കപ്പാസിറ്റി പ്രശ്നമാകും.'), ('A', 'A', 'അപ്പോൾ ലാസ്റ്റ് മിനിറ്റിൽ ആളെണ്ണം മാറിയാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ആളെണ്ണം മാറിയാലുള്ള പോളിസി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'മാറ്റങ്ങൾ വന്നാൽ ഏത് ബോട്ട് ലഭിക്കുമെന്ന് ലിഖിതമായി വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, മുൻകൂട്ടി ചോദിക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'ആളെണ്ണം മാറിയാൽ\nഎന്ത് സംഭവിക്കും?', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഗ്രൂപ്പ് സൈസ് മാറിയാൽ ബുക്കിംഗ് മാറുമോ? പ്ലാൻ ചെയ്യുന്നതിന് മുൻപ് ഈ കാര്യം ചോദിക്കൂ. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Will your houseboat booking change if the group size changes? Ask about the policy before confirming. Share your thoughts.',
 cap_mg='Group size mariyal houseboat booking marumo? Plan cheyyunnathinu munpu ee karyam chodhikkoo. Opinion parayu.')

duo('grd346', 'girls_trip', 'B', 'home', 'ഗേൾസ് ട്രിപ്പിന് ഒരു ബോട്ട്\nമതിയോ അതോ രണ്ട് വേണോ?', [('A', 'wide', 'അരുണേ, ഞങ്ങൾ പത്തു പെൺകുട്ടികളുണ്ട്, ഒരു ഹൗസ്ബോട്ടിൽ എല്ലാവർക്കും റൂം കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, പത്തു പേർക്ക് താമസിക്കാൻ സൗകര്യമുള്ള ബെഡ്റൂം എണ്ണം എല്ലാ ബോട്ടിലും ഉണ്ടാകില്ല.'), ('A', 'A', 'അപ്പോൾ രണ്ട് ബോട്ട് എടുക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'അത് ബോട്ടിലെ ബെഡ്റൂം എണ്ണത്തെ ആശ്രയിച്ചിരിക്കും, ചിലപ്പോൾ രണ്ട് ബോട്ട് വേണ്ടിവരും.'), ('V', 'V', 'ബെഡ്റൂം എണ്ണവും ഓരോ റൂമിലും എത്ര പേർക്ക് താമസിക്കാമെന്നും വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('A', 'wide', 'ശരി, റൂമുകളുടെ കൃത്യമായ വിവരം ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'റൂമുകളുടെ എണ്ണം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='പെൺകുട്ടികളുടെ ഗ്രൂപ്പ് യാത്രയിൽ ഹൗസ്ബോട്ട് റൂമുകൾ എങ്ങനെ ക്രമീകരിക്കാം? ബുക്കിംഗിന് മുൻപ് ചോദിക്കൂ. കൂടുതൽ അറിയാൻ ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Planning a girls' trip? Check the number of bedrooms in the houseboat before booking. Comment GROUP to know more.",
 cap_mg='Girls tripinu houseboat rooms engane kramikkarikkam? Bookinginu munpu chodhikkoo. Kooduthal ariyan GROUP ennu comment cheyyu.')

duo('grd347', 'bachelor_trip', 'B', 'veranda', 'ബാച്ചിലർ ട്രിപ്പിന് മ്യൂസിക്\nസിസ്റ്റം ഉള്ള ബോട്ട് കിട്ടുമോ?', [('A', 'wide', 'ബാലാ, നമ്മുടെ ഫ്രണ്ട്സ് ഗ്രൂപ്പിന് നല്ല മ്യൂസിക് സിസ്റ്റം ഉള്ള ബോട്ട് വേണം, അത് കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടിലും മ്യൂസിക് സിസ്റ്റം ഉണ്ടാകില്ല, ഉണ്ടെങ്കിലും അതിന്റെ ക്വാളിറ്റി വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'അപ്പോൾ സ്വന്തമായി സ്പീക്കർ കൊണ്ടുവരാൻ പറ്റുമോ?'), ('V', 'wide', 'അതും ബോട്ട് ഉടമയുടെ അനുവാദത്തോടെ മാത്രമേ സാധിക്കൂ, രാത്രി സമയത്ത് നിയന്ത്രണമുണ്ട്.'), ('V', 'V', 'മ്യൂസിക് സിസ്റ്റം ഉണ്ടോ എന്നും സമയം എത്ര വരെ എന്നും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'ശരി, യാത്ര പ്ലാൻ ചെയ്യുന്ന ഫ്രണ്ടിന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'യാത്ര പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ ബാച്ചിലർ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യം അറിഞ്ഞിരിക്കണം. യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a bachelor trip to Alleppey? Make sure to check the music rules. Send this to the friend planning your trip.',
 cap_mg='Alleppey houseboatil bachelor trip plan cheyyunnavar ithu ariyanam. Yathra plan cheyyunna koottukaranu ithu ayachu kodukkoo.')

duo('grt348', 'big_gang', 'A', 'jetty', '3 കാര്യം: ഗ്രൂപ്പ് ബുക്കിംഗിന്\nമുൻപ് ചോദിച്ചു ഉറപ്പിക്കേണ്ടത്', [('A', 'wide', 'അജ്മലേ, വലിയ ഗ്രൂപ്പായി ആലപ്പുഴയിൽ വരുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, ആദ്യം, കൃത്യമായ ആളെണ്ണത്തിന് അനുസരിച്ചുള്ള ബെഡ്റൂം ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ അടുത്തത് എന്താണ്?'), ('V', 'wide', 'രണ്ടാമത്, ഒരു ബോട്ടിൽ എല്ലാവരും കൊള്ളുമോ അതോ രണ്ട് ബോട്ട് വേണോ എന്ന് ഉറപ്പിക്കണം.'), ('V', 'V', 'മൂന്നാമത്, സംഗീതവും ഭക്ഷണക്രമവും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര എളുപ്പമാകും.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പ് യാത്രകൾക്കായി ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ മറക്കരുത്. കൂടുതൽ അറിയാൻ ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't forget these 3 things when booking a houseboat for a group trip. Comment GROUP for more info.",
 cap_mg='Group yathraykkai houseboat book cheyyumpol ee 3 karyangal marakkuruthu. Kooduthal ariyan GROUP ennu comment cheyyu.')

