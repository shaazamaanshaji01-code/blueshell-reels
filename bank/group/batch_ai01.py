# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd001', 'big_gang', 'B', 'jetty', 'വലിയ ഗ്രൂപ്പ് പോകുമ്പോൾ\nഇത് ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'അജ്മലേ, ഞങ്ങൾ ഇരുപത് പേരുണ്ട്, ഒരു ബോട്ട് മതിയോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിന്റെ കപ്പാസിറ്റി അനുസരിച്ചാണ് അത് തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'ആളുകളുടെ എണ്ണം അനുസരിച്ച് രണ്ട് ബോട്ട് വേണമെങ്കിൽ അത് നേരത്തെ ചോദിക്കണം.'), ('V', 'wide', 'വ്യക്തമായ വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് സുരക്ഷിതം.')],
 'ഗ്രൂപ്പ് ട്രിപ്പിന് മുൻപ്\nവിവരങ്ങൾ ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പുമായി ആലപ്പുഴയ്ക്ക് പോകുമ്പോൾ ബോട്ടിന്റെ കപ്പാസിറ്റി മുൻകൂട്ടി ചോദിക്കണം. ചിലപ്പോൾ രണ്ട് ബോട്ടുകൾ വേണ്ടിവന്നേക്കാം. യാത്ര തിരിക്കും മുൻപ് കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കാറുണ്ടോ?',
 cap_en='When travelling with a large group to Alleppey, always check the boat capacity in advance. You might need two boats depending on group size. Do you confirm details on WhatsApp before booking?',
 cap_mg='Valiya group-umayi Alappuzha-ykku pokumbol boat-inte capacity munkootti chodhikkanam. Chilappol randu boat-ukal vendavannakkam. Yathra thirikkum munpu kaaryangal WhatsApp-il chodhichu manassilaakkaarundo?')

duo('grd003', 'bachelor_trip', 'A', 'balcony', 'ഗ്രൂപ്പിലെ ആളുകളുടെ\nഎണ്ണം മാറിയാൽ?', [('A', 'wide', 'വിവേക്, ലാസ്റ്റ് മിനിറ്റിൽ രണ്ടുപേർ കൂടി വന്നാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'അമ്മൂ, ആളുകളുടെ എണ്ണം മാറുമ്പോൾ കിടപ്പുമുറികളുടെ കണക്കും മാറും.'), ('A', 'A', 'അതുകൊണ്ട് എത്ര പേർക്ക് താമസിക്കാം എന്ന് കൃത്യമായി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങാൻ മറക്കരുത്.')],
 'ആളുകളുടെ എണ്ണം\nകൃത്യമായി അറിയിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഗ്രൂപ്പ് ട്രിപ്പുകളിൽ അവസാന നിമിഷം ആളുകളുടെ എണ്ണം മാറിയാൽ മുറികളുടെ ലഭ്യതയെ ബാധിക്കാം. യാത്രയ്ക്ക് മുൻപ് പരമാവധി എത്ര പേർക്ക് താമസിക്കാം എന്ന് എഴുതി വാങ്ങുക. നിങ്ങളുടെ ട്രിപ്പുകളിൽ ആളുകൾ കൂടാറുണ്ടോ?',
 cap_en='Changes in group size at the last minute can affect room availability. Always confirm the max guest limit on WhatsApp in advance. Has your trip count changed last minute?',
 cap_mg='Group trip-ukalil avasaana nimisham aalukalude ennam maariyaal murikalude labhyathaye baadhikkaam. Yathra-ykku munpu paramavadhi ethra perku thaamasikkaam enn ezhuthi vaanguka. Ningalude trip-ukalil aalukal koodaarundo?')

duo('grd004', 'office_friends', 'B', 'office', 'രാത്രി താമസത്തിന്\nഎത്ര റൂം വേണം?', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ഗ്രൂപ്പിന് രാത്രി തങ്ങാൻ എത്ര ബെഡ്\u200cറൂം വേണ്ടിവരും?'), ('V', 'V', 'നേഹേ, അത് ഓരോ ബോട്ടിന്റെയും ബെഡ്\u200cറൂം എണ്ണത്തെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'രാത്രി ട്രിപ്പാണെങ്കിൽ റൂമുകളുടെ എണ്ണവും എസി സമയവും ചോദിക്കണം.'), ('V', 'wide', 'കാര്യങ്ങൾ വാട്സാപ്പിൽ വ്യക്തമായി ചോദിച്ചു ഉറപ്പിക്കൂ.')],
 'റൂമുകളുടെ എണ്ണം\nനേരത്തെ അറിയൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='രാത്രി താമസിച്ചുള്ള ഹൗസ്ബോട്ട് യാത്രകളിൽ എത്ര ബെഡ്\u200cറൂമുകൾ ഉണ്ടെന്ന് മുൻകൂട്ടി മനസ്സിലാക്കണം. എസി പ്രവർത്തിക്കുന്ന സമയവും നേരത്തെ ചോദിക്കണം. ഓഫീസ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യാൻ ഇഷ്ടമാണോ?',
 cap_en='For overnight stays, always check the exact number of bedrooms and AC timings beforehand. Do you like planning office trips?',
 cap_mg='Raathri thaamasichulla houseboat yathrakalil ethra bedrooms undennu munkootti manassilaakkanam. AC pravarthikkunna samayavum nerathe chodhikkanam. Office trip-ukal plan cheyyaan ishtamaano?')

duo('grd005', 'girls_trip', 'B', 'veranda', 'ബോട്ടിലെ സമയം\nഎല്ലാവർക്കും ഒരുപോലെയാണോ?', [('A', 'wide', 'ബാലാ, എല്ലാ ഹൗസ്ബോട്ടിലും ചെക്ക് ഇൻ സമയം ഒന്നുതന്നെയാണോ?'), ('V', 'V', 'ശാന്തേ, അല്ല, ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ ബോട്ട് അനുസരിച്ച് മാറാം.'), ('A', 'A', 'റൂട്ടും റൈഡിങ് സമയവും എല്ലാം മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ യാത്ര സുഗമമാകും.')],
 'സമയവും റൂട്ടും\nഎഴുതി വാങ്ങൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടുകളുടെ ചെക്ക് ഇൻ സമയവും റൂട്ടും ബോട്ട് അനുസരിച്ച് വ്യത്യസ്തമായിരിക്കും. വാട്സാപ്പിൽ സന്ദേശമായി ഇത് വാങ്ങുന്നത് ഓർക്കുക. ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ സമയം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Check-in timings and cruising routes vary by boat. Always get these details confirmed in writing over WhatsApp. Do you double-check timings when planning a trip?',
 cap_mg='Houseboat-ukalude check-in samayavum route-um boat anusarichu vyathyasthamaayirikkum. WhatsApp-il sandheshamaayi ithu vaangunnathu orkkuka. Trip plan cheyyumbol samayam shraddhikkaarundo?')

duo('grd006', 'college_friends', 'B', 'classroom', 'കൂടെ വരുന്നവർ\nകൂടിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ആദർശേ, ഫ്രണ്ട്സ് കൂടുതൽ വന്നാൽ അതേ ബോട്ടിൽ കയറ്റാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, ബോട്ടിന്റെ പരമാവധി കപ്പാസിറ്റിക്ക് മുകളിൽ ആളുകളെ കയറ്റില്ല.'), ('A', 'A', 'കൂടുതൽ ആളുകൾ ഉണ്ടെങ്കിൽ രണ്ടാമതൊരു ബോട്ട് ആവശ്യമായി വന്നേക്കാം.'), ('V', 'wide', 'ഇത്തരം വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തമാക്കുക.')],
 'കൂട്ടുകാരുമൊത്തുള്ള ട്രിപ്പിന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='കൂടെ വരുന്ന ആളുകളുടെ എണ്ണം കൂടിയാൽ ബോട്ടിന്റെ പരിധി കടക്കാൻ കഴിയില്ല. രണ്ടാമതൊരു ബോട്ട് വേണ്ടിവരുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഹൗസ്ബോട്ട് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en="If your group grows, safety limits won't allow exceeding max capacity. Check early if a second boat is needed. Send this to a friend planning a houseboat trip.",
 cap_mg='Koode varunna aalukalude ennam koodiyaal boat-inte paridhi kadakkann kazhiyilla. Randaamathoru boat vendivarumo enn munkootti chodhikkanam. Houseboat trip plan cheyyunna koottukaaranu ithu ayachukodukkoo.')

duo('grt007', 'big_gang', 'A', 'canal', '3 കാര്യം: ഗ്രൂപ്പ്\nയാത്രകളിൽ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'സുനിലേ, വലിയ ഗ്രൂപ്പായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'പ്രിയേ, ഒന്ന്, ആളുകളുടെ എണ്ണം അനുസരിച്ച് ബോട്ടിന്റെ കപ്പാസിറ്റി ഉറപ്പാക്കുക.'), ('A', 'A', 'രണ്ട്, ബെഡ്\u200cറൂമുകളുടെ എണ്ണവും മ്യൂസിക് നിബന്ധനകളും ചോദിക്കുക.'), ('V', 'wide', 'മൂന്ന്, ഈ വിവരങ്ങളെല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'തീരുമാനങ്ങൾ എപ്പോഴും\nഎഴുതി വാങ്ങൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾ ഹൗസ്ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ കപ്പാസിറ്റി, റൂമുകൾ, പാട്ടിന്റെ നിയമങ്ങൾ എന്നിവ മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം. ഗ്രൂപ്പ് യാത്രകളിൽ ഇവ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='When choosing a houseboat for a large group, always confirm capacity, bedrooms, and music rules on WhatsApp first. Do you keep these points in mind for group trips?',
 cap_mg='Valiya group-ukal houseboat thiranjedukkumbol capacity, room-ukal, paattinte niyamangal enniva munkootti WhatsApp-il chodhichu vaanganam. Group yathrakalil iva shraddhikkaarundo?')

