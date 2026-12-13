# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd134', 'two_hours_only', 'A', 'canal', 'ഷിക്കാര എന്തിനാണ്? വലിയ ബോട്ടുകൾ\nപോകാത്ത ചെറിയ കാനലുകൾ\nകാണാൻ വേണ്ടി.', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ടുകൾക്ക് കാനലുകളിൽ പോകാൻ പറ്റില്ല.'), ('V', 'V', 'പ്രിയേ, പിന്നെ എങ്ങനെയാണ് ചെറിയ വഴികൾ കാണുന്നത്?'), ('A', 'A', 'അതിനാണ് ചെറിയ ഷിക്കാര ബോട്ടുകൾ ഉപയോഗിക്കുന്നത്.'), ('V', 'wide', 'സമയം കുറവാണെങ്കിൽ ഇത് മികച്ചൊരു വഴിയാണ്.')],
 'ചെറിയ വഴികൾ കാണാൻ\nഷിക്കാര തന്നെ വേണം', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='വലിയ ബോട്ടുകൾക്ക് പ്രവേശനമില്ലാത്ത ചെറിയ കാനലുകളിലൂടെ യാത്ര ചെയ്യാൻ ഷിക്കാര ബോട്ടുകളാണ് നല്ലത്. സമയം കുറവുള്ളവർക്ക് ഇത് വളരെ ഉപകാരപ്പെടും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കുമല്ലോ?',
 cap_en='Shikara boats are best for traveling through small canals where large boats cannot go. This is very useful for those with limited time. Send this to your friends.',
 cap_mg='Valiya boat-ukalukku pokan pattaatha cheriya canal-ukalil yaatra cheyyan shikara boat-ukal aanu nallathu. Samayam kuravullavarkku ithu romba upakarappedum. Intha vivaram kootukarkku anchu kodukkumallo?')

duo('skt135', 'budget_visitor', 'B', 'houseboat', '3 കാര്യം: ഷിക്കാര യാത്രക്ക്\nമുൻപ് ചോദിക്കേണ്ട ചോദ്യങ്ങൾ.', [('A', 'wide', 'ബൈജൂ, യാത്ര ചെയ്യുന്ന സമയം എത്രയാണെന്ന് നോക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, ഏത് റൂട്ടിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിക്കൂ.'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും ഉണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക.')],
 'ചോദ്യങ്ങൾ മുൻകൂട്ടി\nചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ഷിക്കാര യാത്രയ്ക്ക് മുൻപ് സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് എന്നിവയെക്കുറിച്ച് ചോദിച്ചു മനസ്സിലാക്കണം. ഈ വിവരങ്ങൾ എഴുതി വാങ്ങാൻ മറക്കരുത്.',
 cap_en='Before the shikara trip, ask about time, route, and life jackets. Do not forget to get these details in writing.',
 cap_mg='Shikara yaatrayukku munpu samayam, route, life jacket ennivayeppatri chodichariyanam. Intha vivarangal ezhuthi vaangan marakkathu.')

duo('skd136', 'sunset_seeker', 'B', 'sunset', 'ഏത് സമയത്താണ് ഷിക്കാരയിൽ\nകയറാൻ ഏറ്റവും അനുയോജ്യം?', [('A', 'wide', 'ലിജോ, രാവിലെയാണോ അതോ വൈകുന്നേരമാണോ നല്ലത്?'), ('V', 'V', 'രശ്മീ, സൂര്യാസ്തമയം കാണാൻ എപ്പോഴാണ് പോകേണ്ടത്?'), ('A', 'A', 'സമയം ഓരോ ദിവസവും മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ഓപ്പറേറ്ററോട് കൃത്യമായ സമയം ചോദിച്ചുറപ്പിക്കുക.')],
 'ശരിയായ സമയം\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='രാവിലെയോ വൈകുന്നേരമോ ഏത് സമയത്താണ് കായലിൽ പോകേണ്ടത് എന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കണം. കാലാവസ്ഥയ്ക്ക് അനുസരിച്ച് സമയം മാറാം.',
 cap_en='You should ask the operator whether morning or evening is the best time to visit the backwaters. Time may change based on weather.',
 cap_mg='Raavileyo veykunneiyaro ethu samayathaanu kayalil pokendathu ennu operator-odum chodikkanam. Kaalavasthakku anusarichu samayam maarum.')

duo('skd137', 'elders_short', 'B', 'veranda', 'മുതിർന്നവർ കൂടെ ഉണ്ടെങ്കിൽ\nയാത്രയിൽ ശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'ബാലാ, പ്രായമായവർക്ക് ബോർഡിങ് ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, സുരക്ഷിതമായി എങ്ങനെ കയറാൻ പറ്റും?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് എവിടെയെന്ന് മുൻകൂട്ടി ചോദിക്കൂ.'), ('V', 'wide', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് നോക്കുക.')],
 'മുതിർന്നവരുടെ സുരക്ഷ\nഏറ്റവും പ്രധാനമാണ്', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='മുതിർന്നവർ ഒപ്പം ഉണ്ടെങ്കിൽ ബോർഡിങ് പോയിന്റും സുരക്ഷാ കാര്യങ്ങളും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. ഇത് യാത്ര എളുപ്പമാക്കും.',
 cap_en='If elders are with you, understand the boarding point and safety measures in advance. This will make the trip easy.',
 cap_mg='Muthirnavar oppam undengil boarding point-um suraksha karyangalum munkootti chodichariyanam. Ithu yaatra eluppamaakkum.')

duo('skd139', 'day_trip', 'B', 'houseboat', 'ഷിക്കാര യാത്രയിൽ എന്തൊക്കെ\nകാര്യങ്ങൾ ചോദിക്കണം?', [('A', 'wide', 'ബൈജൂ, എത്ര മണിക്കൂർ യാത്ര ഉണ്ടാകും?'), ('V', 'V', 'ലക്ഷ്മീ, ഏതൊക്കെ കാനലുകളിലൂടെയാണ് പോവുക?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും എഴുതി ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങി വെക്കുക.')],
 'എഴുതി ചോദിക്കുന്നത്\nഎപ്പോഴും നല്ലതാണ്', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ഷിക്കാര യാത്രയ്ക്ക് മുൻപ് സമയവും റൂട്ടും മറ്റു വിവരങ്ങളും എഴുതി ചോദിച്ചു വാങ്ങി വെക്കുക. ഇത് അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കും.',
 cap_en='Before the shikara trip, ask and get the time, route, and other details in writing. This will avoid last-minute confusion.',
 cap_mg='Shikara yaatrayukku munpu samayavum route-um matru vivarangalum ezhuthi chodichu vaangi veykka. Ithu avasaan nimishathu aashayakuzhappam ozhivaakkum.')

