# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd218', 'first_timer_route', 'B', 'jetty', 'അഞ്ച് മണിക്കൂറിൽ ശരിക്കും\nഎന്തൊക്കെ കാണാൻ പറ്റും?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ട് ഡേ ക്രൂയിസ് അഞ്ച് മണിക്കൂർ കൊണ്ട് ആലപ്പുഴയിൽ എന്തൊക്കെ കാണാൻ പറ്റും?'), ('V', 'V', 'ഫാത്തിമാ, അത് ഓരോ ബോട്ടിന്റെയും സ്റ്റാർട്ടിങ് പോയിന്റും അന്നത്തെ റൂട്ടും അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'അപ്പോൾ എല്ലാ ബോട്ടും ഒരേ സ്ഥലത്തല്ലേ പോകുന്നത്?'), ('V', 'wide', 'അല്ല, വലിയ കായലാണോ അതോ ഇടുങ്ങിയ തോടുകളാണോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'ചില റൂട്ടുകളിൽ ഗ്രാമക്കാഴ്ചകൾ കൂടുതൽ ഉണ്ടാകും, ചിലത് വെമ്പനാട് കായലിലൂടെ മാത്രമാകും.'), ('A', 'wide', 'എങ്കിൽ പോകുന്ന സ്ഥലങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് ബുദ്ധി അല്ലേ?')],
 'റൂട്ട് നേരത്തെ ചോദിച്ചു\nഉറപ്പ് വരുത്തുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ റൂട്ട് പ്രധാനമാണ്. അഞ്ച് മണിക്കൂർ കൊണ്ട് എന്തൊക്കെ കാണാം എന്ന് അറിയാമോ? ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിക്കൂ.',
 cap_en='Curious about what you can see in a 5-hour Alappuzha houseboat day cruise? Routes vary by boat and day. Always ask for the route details beforehand.',
 cap_mg='Alleppey houseboat day cruise-il 5 manikkoor kondu enthokke kaanam? Route mumpu chodikkanam. Ningalude doubt comment cheyyoo.')

duo('rtd219', 'lake_vs_canal', 'B', 'canal', 'വെമ്പനാട് കായലാണോ അതോ\nഗ്രാമത്തിലെ തോടുകളാണോ നല്ലത്?', [('A', 'wide', 'സുനിലേ, ആലപ്പുഴയിൽ വലിയ കായലിലൂടെ പോകാനാണോ ചെറിയ തോടുകളിലൂടെ പോകാനാണോ കൂടുതൽ ഭംഗി?'), ('V', 'V', 'പ്രിയേ, രണ്ടിനും അതിന്റേതായ പ്രത്യേകതയുണ്ട്, വെമ്പനാട് കായൽ നല്ല വിസ്താരമുള്ള കാഴ്ചയാണ്.'), ('A', 'A', 'അപ്പോൾ ചെറിയ തോടുകളുടെ കാര്യമോ?'), ('V', 'wide', 'നാട്ടിൻപുറത്തെ ജീവിതവും കരയിലെ കാഴ്ചകളും അടുത്തറിയാൻ ചെറിയ തോടുകളാണ് നല്ലത്.'), ('V', 'V', 'ചില ബോട്ടുകൾക്ക് വീതിയുള്ള കായലിലൂടെ മാത്രമേ പോകാൻ കഴിയൂ എന്ന് ഓർക്കണം.'), ('A', 'wide', 'മനസ്സിലായി, ബോട്ടിന്റെ വലിപ്പം അനുസരിച്ച് റൂട്ട് മാറുമെന്ന് ചുരുക്കം.')],
 'നിങ്ങളുടെ താല്പര്യം നോക്കി\nറൂട്ട് തിരഞ്ഞെടുക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ വെമ്പനാട് കായൽ വേണോ അതോ ഗ്രാമക്കാഴ്ചകൾ വേണോ? രണ്ടും വ്യത്യസ്തമായ അനുഭവങ്ങളാണ്. നിങ്ങളുടെ ബോട്ടിന് പോകാൻ കഴിയുന്ന റൂട്ട് ചോദിക്കൂ.',
 cap_en='Vembanad lake or narrow canals? Which one should you choose for your Alleppey houseboat trip? Routes depend on the boat size and water levels.',
 cap_mg='Houseboat yathrayil Vembanad kayal aano thodukal aano nallath? Route thiranjedukkumbol ee karyangal shradhikkoo.')

duo('rtd220', 'village_life', 'B', 'veranda', 'കുട്ടനാട്ടിൽ കടലിനേക്കാൾ താഴെ\nപാടങ്ങൾ കാണാൻ പറ്റുമോ?', [('A', 'wide', 'ബാലാ, കുട്ടനാട്ടിലെ ആ താഴ്ന്ന പാടശേഖരങ്ങൾ കാണാൻ ഹൗസ്ബോട്ട് റൂട്ടിൽ സൗകര്യമുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, ഉണ്ട്, പക്ഷേ എല്ലാ റൂട്ടിലും ഈ പാടങ്ങൾ കാണാൻ കഴിയില്ല.'), ('A', 'A', 'അതെന്താ അങ്ങനെ?'), ('V', 'wide', 'സീസണും വെള്ളപ്പൊക്കവും അനുസരിച്ച് പലപ്പോഴും റൂട്ടുകളിൽ മാറ്റം വരാറുണ്ട്.'), ('V', 'V', 'കടൽനിരപ്പിന് താഴെയുള്ള കൃഷി കാണണമെങ്കിൽ ആ ഭാഗത്തേക്ക് പോകുന്ന ബോട്ടാണോ എന്ന് ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, കാണാൻ ആഗ്രഹമുള്ള കാര്യങ്ങൾ ലിസ്റ്റ് ചെയ്ത് അയച്ചു കൊടുക്കാം.')],
 'പാടശേഖരങ്ങൾ കാണാൻ\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='കുട്ടനാട്ടിലെ പാടശേഖരങ്ങൾ കാണാൻ പ്രത്യേക റൂട്ടുകൾ ആവശ്യമാണ്. ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ കാര്യം പ്രത്യേകം പറയണം. കൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Want to see the famous Kuttanad paddy fields below sea level? Not all houseboat routes cover these areas. Confirm your route before booking.',
 cap_mg='Kuttanad paadangal kaanan ella houseboat-um pokilla. Route mumpu chodikkanam. Doubt undengil comment cheyyoo.')

duo('rtd221', 'first_timer_route', 'A', 'houseboat', 'രാത്രി ബോട്ട് എവിടെയാണ്\nനിർത്തുന്നത് എന്ന് ചോദിച്ചോ?', [('A', 'wide', 'ബൈജൂ, ഓവർനൈറ്റ് സ്റ്റേ എടുക്കുമ്പോൾ രാത്രി ബോട്ട് എവിടെയാണ് നിർത്തിയിടുന്നത്?'), ('V', 'V', 'ലക്ഷ്മീ, സാധാരണയായി കായലിന്റെ അരികിലോ അല്ലെങ്കിൽ നിശ്ചിത സ്റ്റേ പോയിന്റുകളിലോ ആണ് ബോട്ട് നിർത്തുക.'), ('A', 'A', 'എല്ലാ ബോട്ടും ഒരേ സ്ഥലത്താണോ നിർത്തുന്നത്?'), ('V', 'wide', 'അല്ല, ഓരോ ഓപ്പറേറ്റർക്കും വ്യത്യസ്തമായ പാർക്കിംഗ് ഏരിയകൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ജനവാസമില്ലാത്ത സ്ഥലമാണോ അതോ കരയോട് ചേർന്നാണോ എന്ന് നേരത്തെ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, സമാധാനമായി ഉറങ്ങാൻ പറ്റിയ സ്ഥലമാണോ എന്ന് ഉറപ്പാക്കണം.')],
 'പാർക്കിംഗ് സ്ഥലം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ രാത്രി താമസം പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ബോട്ട് എവിടെയാണ് രാത്രി പാർക്ക് ചെയ്യുന്നത് എന്ന് ചോദിക്കാൻ മറക്കരുത്. സുരക്ഷിതമായ യാത്ര ഉറപ്പാക്കൂ.',
 cap_en='Planning an overnight stay on a houseboat? Always ask where the boat will be anchored at night. Parking locations vary by boat.',
 cap_mg='Houseboat-il raathri stay undengil evideyaanu nirthuka ennu chodikkanam. Safe aaya sthalamaano ennu urappu varuthoo.')

duo('rtd222', 'short_time', 'A', 'railway', 'സമയക്കുറവുണ്ടോ? എങ്കിൽ ഈ\nറൂട്ട് പ്ലാൻ ചെയ്യാം', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ ഇറങ്ങി കുറച്ചു സമയം മാത്രമേ ഉള്ളൂ, എങ്കിലും ഹൗസ്ബോട്ട് കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ഷീബേ, തീർച്ചയായും, കുറഞ്ഞ സമയത്തേക്ക് പറ്റിയ റൂട്ടുകൾ ആലപ്പുഴയിൽ ലഭ്യമാണ്.'), ('A', 'A', 'ഏറ്റവും അടുത്തുള്ള ജെട്ടിയിൽ നിന്ന് പോയാൽ മതിയോ?'), ('V', 'wide', 'സമയ ലാഭത്തിന് റെയിൽവേ സ്റ്റേഷന് അടുത്തുള്ള ജെട്ടികൾ തിരഞ്ഞെടുക്കുന്നതാണ് നല്ലത്.'), ('V', 'V', 'ഷിക്കാര ബോട്ടുകൾ ആണെങ്കിൽ ചെറിയ തോടുകളിലൂടെ വേഗത്തിൽ പോയി വരാം.'), ('A', 'wide', 'അത് നല്ല ഐഡിയ ആണ്, എങ്കിൽ ഷിക്കാര റൂട്ട് തന്നെ നോക്കാം.')],
 'ഗൾഫിലുള്ള നിങ്ങളുടെ\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ കുറഞ്ഞ സമയം കൊണ്ട് കായൽ കാണാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഈ ടിപ്സ് ഉപകരിക്കും. ഇത് നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Short on time in Alleppey? You can still enjoy the backwaters with the right route. Send this to someone planning a quick visit.',
 cap_mg='Samayam kuravaanengil ee route nokkoo. Alappuzha varunnavarkku ithu upakarikkum. Share this with your friend.')
