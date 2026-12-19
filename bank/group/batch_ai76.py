# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd371', 'college_friends', 'A', 'classroom', 'ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാൻ\nഅനുവാദം ഉണ്ടോ?', [('A', 'wide', 'ആദർശേ, ഫ്രണ്ട്\u200cസിനൊപ്പം ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ രാത്രി പാട്ട് വെച്ച് ആഘോഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, മ്യൂസിക് വെക്കാം, പക്ഷെ രാത്രി സമയങ്ങളിൽ കൃത്യമായ നിയന്ത്രണങ്ങൾ ഉണ്ട്.'), ('A', 'A', 'അതെന്താ രാത്രി പാടില്ല എന്ന് പറയുന്നത്?'), ('V', 'wide', 'കായൽ തീരത്തെ താമസക്കാർക്കും മറ്റു ബോട്ടുകൾക്കും ബുദ്ധിമുട്ട് ഉണ്ടാകാതിരിക്കാനാണ് അത്.'), ('V', 'V', 'രാത്രി എത്ര മണി വരെ മ്യൂസിക് അനുവദിക്കുമെന്ന് ബുക്കിങ് സമയത്ത് തന്നെ ചോദിക്കണം.'), ('A', 'wide', 'അത് നന്നായി, നിയമങ്ങൾ അറിഞ്ഞു പ്ലാൻ ചെയ്താൽ പ്രശ്നം ഉണ്ടാവില്ലല്ലോ.')],
 'മ്യൂസിക് നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ പാട്ട് വെക്കാൻ ആഗ്രഹമുണ്ടോ? രാത്രിയിലെ മ്യൂസിക് നിയന്ത്രണങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചറിയണം. കൂടുതൽ വിവരങ്ങൾക്ക് ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Want to play music on a houseboat? Learn about the night-time music rules before you plan your trip. Comment GROUP for more details.',
 cap_mg='Houseboat yathrayil pattu vekkan agrahamundo? Rathriyile music rulesine kurichu munkootti chodikkanam. Kooduthal vivarangalkku GROUP ennu comment cheyyu.')

duo('grd372', 'big_gang', 'B', 'jetty', 'ആളെണ്ണം മാറിയാൽ ബുക്കിങ്\nക്യാൻസൽ ആകുമോ?', [('A', 'wide', 'അജ്മലേ, ബുക്ക് ചെയ്ത ശേഷം ലാസ്റ്റ് മിനിറ്റിൽ ഗ്രൂപ്പിൽ ആളുകൾ കൂടിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഫാത്തിമാ, അത് വലിയൊരു പ്രശ്നമാണ്. ബോട്ടിന്റെ കപ്പാസിറ്റി കഴിഞ്ഞാൽ അവർക്ക് കയറ്റാൻ പറ്റില്ല.'), ('A', 'A', 'അപ്പോൾ കൂടുതൽ ആളുകൾ വന്നാൽ വേറെ ബോട്ട് കിട്ടുമോ?'), ('V', 'wide', 'ആ സമയത്ത് വേറെ ബോട്ട് കിട്ടാൻ പ്രയാസമായിരിക്കും. അതുകൊണ്ട് എണ്ണം നേരത്തെ പറയണം.'), ('V', 'V', 'എണ്ണം കൂടിയാലോ കുറഞ്ഞാലോ എന്ത് ചെയ്യണമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, കൺഫേം ആയ എണ്ണം അവരെ അറിയിക്കുന്നതാണ് ബുദ്ധി.')],
 'അവസാന നിമിഷത്തെ\nമാറ്റങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗിന് ശേഷം ആളുകളുടെ എണ്ണത്തിൽ മാറ്റം വന്നാൽ എന്ത് സംഭവിക്കും? ആലപ്പുഴ യാത്രയിൽ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഈ വീഡിയോ സേവ് ചെയ്യൂ.',
 cap_en='What happens if your group size changes after booking a houseboat? Be aware of the guest limit policies in Alleppey. Save this video.',
 cap_mg='Houseboat bookinginu shesham aalukalude ennathil mattam vannal enthu sambhavikkum? Alleppey yathrayil ee karyangal sradhikku. Ee video save cheyyu.')

duo('grd373', 'girls_trip', 'A', 'balcony', 'ഗേൾസ് ട്രിപ്പിന് എത്ര\nറൂമുള്ള ബോട്ട് വേണം?', [('A', 'wide', 'വിവേക്, ഞങ്ങൾ കുറച്ചു പെൺകുട്ടികൾ മാത്രം യാത്ര പോകുമ്പോൾ റൂമുകൾ എങ്ങനെ നോക്കണം?'), ('V', 'V', 'അമ്മൂ, നിങ്ങൾ എത്ര പേരുണ്ടെന്നതിനെ ആശ്രയിച്ചിരിക്കും റൂമുകളുടെ എണ്ണം.'), ('A', 'A', 'ഒരു റൂമിൽ എത്ര പേർക്ക് താമസിക്കാൻ പറ്റും?'), ('V', 'wide', 'സാധാരണ ഒരു റൂമിൽ രണ്ട് പേർക്കാണ് അനുവാദം. എക്സ്ട്രാ ബെഡ് വേണമെങ്കിൽ ചോദിക്കണം.'), ('V', 'V', 'ഓരോ ബോട്ടിലും റൂം കപ്പാസിറ്റി മാറും. അതുകൊണ്ട് കൃത്യമായി ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'അപ്പോൾ ഞങ്ങളുടെ എണ്ണത്തിന് അനുസരിച്ചുള്ള ബെഡ് സൗകര്യം ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'റൂം സൗകര്യങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഗേൾസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർ ഹൗസ്ബോട്ടിലെ റൂം സൗകര്യങ്ങളെക്കുറിച്ച് കൃത്യമായി അറിഞ്ഞിരിക്കണം. കൂടുതൽ അറിയാൻ ഗ്രൂപ്പ് എന്ന് മെസ്സേജ് അയക്കൂ.',
 cap_en="Planning a girls' trip to Alleppey? Make sure to check the room capacity and extra bed options in houseboats. Message GROUP to know more.",
 cap_mg='Girls trip plan cheyyunnavar houseboatile room saukaryangale kurichu krithyamayi arinjirikkanam. Kooduthal ariyan GROUP ennu message ayaykku.')

duo('grd374', 'office_friends', 'B', 'office', 'ഈ വീഡിയോ നിന്റെ\nഓഫീസ് ഗ്രൂപ്പിലേക്ക് അയച്ചോ', [('A', 'wide', 'രാഹുലേ, ഓഫീസിൽ നിന്ന് ഒരു ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നുണ്ട്. എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യം എത്ര പേരുണ്ടെന്ന് നോക്കി ബോട്ടിന്റെ കപ്പാസിറ്റി ചോദിക്കണം.'), ('A', 'A', 'ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ എന്തെങ്കിലും മാറ്റം വരുത്താൻ പറ്റുമോ?'), ('V', 'wide', 'മെനു നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം. മാറ്റങ്ങൾ ഉണ്ടെങ്കിൽ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയവും റൂം എണ്ണവും കൃത്യമായി ചോദിക്കാൻ മറക്കരുത്.'), ('A', 'wide', 'ഇതൊക്കെ അറിഞ്ഞാൽ പ്ലാനിംഗ് എളുപ്പമായി. ഞാൻ ഇത് ഗ്രൂപ്പിൽ ഇടാം.')],
 'ഓഫീസ് ട്രിപ്പ്\nപ്ലാൻ ചെയ്യുന്നവർക്ക്', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഓഫീസ് ഫ്രണ്ട്\u200cസിനൊപ്പം ഒരു ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ബുക്കിംഗിന് മുൻപ് ഈ കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. ഈ വീഡിയോ നിന്റെ ടീമിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Planning an office trip to Alleppey? Don't forget to ask these essential questions before booking your houseboat. Send this to your office group.",
 cap_mg='Office friendsinoppam oru Alleppey yathra plan cheyyundo? Bookinginu munpu ee karyangal chodikkan marakkaruthu. Ee video ninte teaminu ayachu kodukku.')
