# shikara: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd161', 'two_hours_only', 'A', 'canal', 'ഷിക്കാര എന്തിനാണ്? വലിയ ബോട്ടിന് \nപറ്റാത്ത വഴികൾ ഉണ്ടോ?', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ട് ഹൗസ് എടുത്താൽ എല്ലാ സ്ഥലവും കാണാൻ പറ്റില്ലേ?'), ('V', 'V', 'പ്രിയേ, ഇല്ല, ഉൾനാടൻ തോടുകളിലൂടെ വലിയ ബോട്ടുകൾക്ക് പോകാൻ കഴിയില്ല.'), ('A', 'A', 'അപ്പോൾ ചെറിയ ഷിക്കാര എടുത്താൽ ആ കാഴ്ചകൾ കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, കായലിന്റെ ഉൾഭാഗങ്ങൾ കാണാൻ ഷിക്കാരയാണ് നല്ലത്.')],
 'ചെറിയ തോടുകൾ കാണാൻ \nഷിക്കാര തിരഞ്ഞെടുക്കാം', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിലെ വലിയ ബോട്ട് ഹൗസുകൾക്ക് പോകാൻ കഴിയാത്ത മനോഹരമായ ചെറിയ തോടുകൾ കാണണോ? ഷിക്കാര യാത്രയെക്കുറിച്ച് കൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ. നിങ്ങൾ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en="Want to see the narrow canals of Alleppey where big houseboats can't reach? Learn why a shikara ride is a must-do. Are you planning a trip soon?",
 cap_mg='Alleppeyile valiya boat house-ukalkku pokaan kazhiyatha cheriya thodukal kaanano? Shikara yathraye kurichu kooduthal ariyan thazhe comment cheyyu. Ningal yathra plan cheyyunnundo?')

duo('skd162', 'day_trip', 'B', 'jetty', 'രാവിലെ ഷിക്കാരയും പിന്നെ രാത്രി \nബോട്ട് ഹൗസും വേണോ?', [('A', 'wide', 'അജ്മലേ, രാവിലെ ഒരു ഷിക്കാര പോയിട്ട് വൈകിട്ട് ബോട്ട് ഹൗസിൽ കയറണോ?'), ('V', 'V', 'ഫാത്തിമാ, അതാണ് ഏറ്റവും നല്ല രീതി, രണ്ട് തരം അനുഭവവും കിട്ടും.'), ('A', 'A', 'രണ്ടിനും വേറെ വേറെ സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണോ?'), ('V', 'wide', 'അതെ, സമയം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു ഉറപ്പിക്കുന്നത് നല്ലതാണ്.')],
 'രണ്ട് യാത്രകളും \nകൂട്ടി യോജിപ്പിക്കാം', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ആലപ്പുഴ ബോട്ട് ഹൗസ് യാത്രയ്ക്കൊപ്പം ഷിക്കാര കൂടി ഉൾപ്പെടുത്തിയാൽ കാഴ്ചകൾ ഇരട്ടിയാകും. സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. ഇത് ആർക്കെങ്കിലും ഉപകാരപ്പെടുമോ?',
 cap_en='Combining a morning shikara ride with an overnight houseboat stay gives you the best of both worlds in Alleppey. Always confirm timings in writing. Is this tip helpful?',
 cap_mg='Alleppey boat house yathraykkoppam shikara koodi ulppeduthiyaal kazhchakalku nallathaanu. Samayam krithyamayi chodikkan marakkallu. Ithu aarkkenkilum upakarappadumo?')

duo('skd163', 'budget_visitor', 'B', 'home', 'കുറഞ്ഞ സമയമേ ഉള്ളോ? \nഷിക്കാര മതിയോ എന്ന് നോക്കാം', [('A', 'wide', 'അരുണേ, നമുക്ക് ആകെ രണ്ട് മണിക്കൂറേ ഉള്ളൂ, ബോട്ട് ഹൗസ് നടക്കുമോ?'), ('V', 'V', 'സ്നേഹേ, അത്രയും കുറഞ്ഞ സമയത്തേക്ക് ഷിക്കാരയാണ് ഏറ്റവും അനുയോജ്യം.'), ('A', 'A', 'ഏതൊക്കെ സ്ഥലത്ത് പോകുമെന്ന് മുൻകൂട്ടി ചോദിക്കണോ?'), ('V', 'wide', 'അതെ, റൂട്ടും സമയവും നേരത്തെ മെസ്സേജ് അയച്ച് ചോദിക്കണം.')],
 'സമയം കുറവാണെങ്കിൽ \nഷിക്കാര മതിയാകും', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിൽ കുറഞ്ഞ സമയം കൊണ്ട് കായൽ കാണാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഷിക്കാര ഒരു മികച്ച ഓപ്ഷനാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് ഷിക്കാര എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='For those with limited time in Alleppey, a shikara ride is the perfect choice to experience the backwaters. Comment SHIKARA for more details. When is your next trip?',
 cap_mg='Alleppeyil kuranja samayam kondu kayal kaanan aagrahikkunnavarkku shikara nalla option aanu. Kooduthal vivarathinu SHIKARA ennu comment cheyyu. Ningalude adutha yathra eppozhaanu?')

duo('skd164', 'elders_short', 'B', 'veranda', 'മുതിർന്നവർക്ക് ഷിക്കാരയിൽ \nകയറാൻ എളുപ്പമാണോ?', [('A', 'wide', 'ബാലാ, വീട്ടിലെ വലിയവർക്ക് ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, ഷിക്കാരയിൽ കയറാൻ പൊതുവെ എളുപ്പമാണ്, എങ്കിലും ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ലഭ്യമാണോ എന്ന് നോക്കണോ?'), ('V', 'wide', 'അതെ, എല്ലാവർക്കും ചേരുന്ന സൈസ് ഉണ്ടെന്ന് ചോദിച്ചു ഉറപ്പാക്കണം.')],
 'മുതിർന്നവർക്കൊപ്പമുള്ള യാത്ര \nശ്രദ്ധയോടെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='മുതിർന്നവർക്കൊപ്പം ആലപ്പുഴയിൽ യാത്ര വരുമ്പോൾ അവരുടെ സുരക്ഷയ്ക്ക് പ്രാധാന്യം നൽകണം. ലൈഫ് ജാക്കറ്റുകളെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. കൂടുതൽ അറിയാൻ ഷിക്കാര എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Prioritize safety for elders when planning an Alleppey trip. Always ensure life jackets are available for everyone. Comment SHIKARA to know more.',
 cap_mg='Muthirnavarkkoppam Alleppey yathra varumpol avarude surakshykku pradhanyam nalkanam. Life jacket-ne kurichu chodikkan marakkallu. Kooduthal ariyan SHIKARA ennu comment cheyyu.')

duo('skd165', 'budget_visitor', 'B', 'office', 'ഷിക്കാര ബുക്കിംഗിന് മുൻപ് \nഈ കാര്യം ചോദിച്ചോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ സുഹൃത്ത് ഒരു ഷിക്കാര ബുക്ക് ചെയ്യാൻ നോക്കുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, ഏതൊക്കെ സ്ഥലത്ത് കൊണ്ടുപോകുമെന്ന് എഴുതി വാങ്ങാൻ പറയൂ.'), ('A', 'A', 'അത് വാട്സാപ്പിൽ ചോദിച്ചാൽ മതിയോ?'), ('V', 'wide', 'അതെ, റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.')],
 'യാത്ര പ്ലാൻ ചെയ്യുന്ന \nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. ഈ വീഡിയോ നിങ്ങളുടെ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential tips for anyone planning an Alleppey trip. Always confirm the route and timing in writing. Send this video to that friend who is planning a trip.',
 cap_mg='Alleppey yathra plan cheyyunnavar ee karyangal shradhikkanam. Route-um samayavum munkootti chodikkan marakkallu. Ee video ningalude aa suhruthinu ayachu kodukkoo.')

duo('skt166', 'day_trip', 'B', 'railway', '3 കാര്യം: ഷിക്കാര \nതിരഞ്ഞെടുക്കുമ്പോൾ അറിയേണ്ടത്', [('A', 'wide', 'ദിനേശേ, ഷിക്കാര എടുക്കുമ്പോൾ നമ്മൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ഷീബേ, ഒന്ന് റൂട്ട്, രണ്ട് സമയം, മൂന്ന് ലൈഫ് ജാക്കറ്റ് സൗകര്യം.'), ('A', 'A', 'ഇതെല്ലാം ബുക്കിംഗിന് മുൻപ് തന്നെ ചോദിക്കണോ?'), ('V', 'wide', 'അതെ, എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു ഉറപ്പിക്കുന്നത് നല്ലതാണ്.')],
 'വിവരങ്ങൾ എപ്പോഴും \nഎഴുതി ചോദിക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ആലപ്പുഴയിൽ ഷിക്കാര യാത്രയ്ക്ക് പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. യാത്രയ്ക്ക് മുൻപ് കൃത്യമായ വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കൂ. കൂടുതൽ ടിപ്സിനായി ഷിക്കാര എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things to check before booking a shikara ride in Alleppey. Always get the details confirmed in writing. Comment SHIKARA for more travel tips.',
 cap_mg='Alleppeyil shikara yathraykku pokumpol shradhikkenda 3 pradhana karyangal. Yathraykku munpu vivarangal chodikkanam. Kooduthal tipsinayi SHIKARA ennu comment cheyyu.')

