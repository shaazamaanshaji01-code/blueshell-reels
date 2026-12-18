# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd247', 'client_hosting', 'B', 'houseboat', 'ക്ലയന്റിനൊപ്പം യാത്ര പോകുമ്പോൾ\nഈ ഒരു കാര്യം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബൈജൂ, ബിസിനസ് ക്ലയന്റ്സ് വരുന്നുണ്ട്, അവർക്കായി ഹൗസ്ബോട്ട് യാത്ര ഒരുക്കുമ്പോൾ എന്ത് ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, ഭക്ഷണത്തിന്റെ കാര്യമാണ് ആദ്യം ശ്രദ്ധിക്കേണ്ടത്, അവരുടെ താല്പര്യം മുൻപേ ചോദിക്കണം.'), ('A', 'A', 'അവർക്ക് പ്രത്യേക മെനു വേണമെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'എല്ലാ ബോട്ടിലും ഒരേ മെനു ആയിരിക്കില്ല, നിങ്ങളുടെ താല്പര്യം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'വെജിറ്റേറിയൻ ആണോ നോൺ വെജിറ്റേറിയൻ ആണോ എന്നത് നേരത്തെ അറിയിക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'അത് ശരിയാണ്, മെനു നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ഭക്ഷണ ക്രമീകരണം\nനേരത്തെ അറിയിക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് ക്ലയന്റിനായി ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ പ്രത്യേക ശ്രദ്ധ വേണം. മെനു നേരത്തെ ചോദിച്ചു ഉറപ്പാക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Hosting a client on an Alleppey houseboat? Food preferences are crucial. Always confirm the menu in writing before the trip. Comment CORPORATE for more info.',
 cap_mg='Clientuayi Alleppey houseboat trip plan cheyyumpol food menu munkootti chodichu manassilaakkanam. Special requirements undenkil nerathe parayuka. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

duo('cpd248', 'offsite_day', 'B', 'jetty', 'ബോർഡിംഗ് പോയിന്റ് എവിടെയാണ്?\nനേരത്തെ ലൊക്കേഷൻ വാങ്ങണം', [('A', 'wide', 'അജ്മലേ, ടീം ഔട്ടിംഗിന് വരുമ്പോൾ എല്ലാവരും ഒരേ സ്ഥലത്ത് എത്തണ്ടേ? ബോർഡിംഗ് എവിടെയാണ്?'), ('V', 'V', 'ഫാത്തിമാ, ആലപ്പുഴയിൽ പലയിടത്തായി ബോർഡിംഗ് പോയിന്റുകൾ ഉണ്ട്, അത് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടും ഒരേ സ്ഥലത്ത് നിന്നല്ലേ പുറപ്പെടുന്നത്?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിനും നിശ്ചിത സ്റ്റാൻഡുകൾ ഉണ്ടാകും, അത് മാറാറുമുണ്ട്.'), ('V', 'V', 'കൃത്യമായ ലൊക്കേഷൻ വാട്സാപ്പിൽ വാങ്ങി ടീമിന് അയച്ചു കൊടുക്കുന്നതാണ് ബുദ്ധി.'), ('A', 'wide', 'എങ്കിൽ ലൊക്കേഷൻ മുൻകൂട്ടി വാങ്ങി എല്ലാവർക്കും അയക്കാം.')],
 'ലൊക്കേഷൻ കൃത്യമായി\nചോദിച്ചു വാങ്ങൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ടീം അംഗങ്ങൾ കൃത്യസമയത്ത് എത്താൻ ബോർഡിംഗ് പോയിന്റ് ലൊക്കേഷൻ നേരത്തെ ചോദിച്ചു വാങ്ങണം. ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Avoid confusion during your team outing in Alleppey. Always get the exact boarding point location in writing before the trip date. Comment CORPORATE for details.',
 cap_mg='Team outinginu varumpol boarding point location munkootti chodichu vanganam. Ellaavarkkum location mumbey ayachu kodukkuka. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

duo('cpd249', 'award_trip', 'B', 'balcony', 'അവാർഡ് വിന്നേഴ്സിന് വേണ്ടിയുള്ള യാത്ര\nസിംഗിൾ കോൺടാക്റ്റ് നിർബന്ധം', [('A', 'wide', 'വിവേക്, കമ്പനിയിലെ അവാർഡ് വിന്നേഴ്സിനായി ഒരു യാത്ര പ്ലാൻ ചെയ്യുന്നു, എവിടെ തുടങ്ങണം?'), ('V', 'V', 'അമ്മൂ, ആദ്യം വിവരങ്ങൾ ചോദിക്കാൻ ടീമിൽ നിന്ന് ഒരാളെ മാത്രം ചുമതലപ്പെടുത്തുക.'), ('A', 'A', 'എല്ലാവരും കാര്യങ്ങൾ ചോദിക്കുന്നതിൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('V', 'wide', 'പലരും പല കാര്യങ്ങൾ ചോദിക്കുമ്പോൾ ആശയക്കുഴപ്പമുണ്ടാകാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഒരാൾ മാത്രം സംസാരിച്ചാൽ കൃത്യമായ വിവരങ്ങൾ ഗ്രൂപ്പിലേക്ക് എത്തിക്കാൻ എളുപ്പമാകും.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, ഒരാളെ മാത്രം കമ്മ്യൂണിക്കേഷന് ഏൽപ്പിക്കാം.')],
 'ആശയവിനിമയത്തിന്\nഒരാളെ ഏൽപ്പിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഓഫീസിലെ അവാർഡ് വിന്നേഴ്സിനായി ആലപ്പുഴയിൽ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാൾ മാത്രം വിവരങ്ങൾ ചോദിക്കാൻ ശ്രദ്ധിക്കുക. ഇത് ആശയക്കുഴപ്പം ഒഴിവാക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning an award trip in Alleppey? Assign a single point of contact to communicate with the boat operator for a smooth experience. Comment CORPORATE for more info.',
 cap_mg='Award winnersinu vendi Alleppey trip plan cheyyumpol oral mathram karyangal chodikkaan shradhikkuka. Confusion ozhivakkan ithu sahayikkum. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

duo('cpd250', 'startup_team', 'A', 'office', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ ഒരു വീഡിയോ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, എന്റെ ഫ്രണ്ട് ഒരു പുതിയ സ്റ്റാർട്ടപ്പ് തുടങ്ങി, ടീമിനായി ഒരു യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, എങ്കിൽ ആലപ്പുഴയിലെ ഹൗസ്ബോട്ട് യാത്ര അവർക്ക് നല്ലൊരു ഓപ്ഷൻ ആയിരിക്കും.'), ('A', 'A', 'ബുക്കിംഗ് ചെയ്യുമ്പോൾ അവർ എന്താണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ആളുകളുടെ എണ്ണവും സൗകര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കി വാട്സാപ്പിൽ കൺഫർമേഷൻ വാങ്ങണം.'), ('V', 'V', 'ഓരോ ബോട്ടിന്റെയും റൂട്ടും സമയവും വ്യത്യാസമായിരിക്കും എന്ന കാര്യം മറക്കരുത്.'), ('A', 'wide', 'ശരിയാണ്, ഞാൻ ഈ വീഡിയോ അവന് ഇപ്പോൾ തന്നെ അയക്കാം.')],
 'പുതിയ സംരംഭകർക്ക്\nഈ ടിപ്സ് ഉപകരിക്കും', topics.CTAS['corp'][0], theme='crm',
 cap_ml='പുതിയ സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്ത് ടീമിനായി ഒരു യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ആലപ്പുഴയിലെ ഹൗസ്ബോട്ട് യാത്രയെക്കുറിച്ച് ഈ കാര്യങ്ങൾ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is your friend starting a new venture and planning a team trip? Send them this video about planning a houseboat trip in Alleppey.',
 cap_mg='Puthiya business thudangunna suhruthinu team outing plan cheyyan ee video ayachu kodukkuka.')

duo('cpt251', 'hr_planner', 'A', 'office', '3 കാര്യം: ടീം ഔട്ടിംഗ്\nസൂപ്പറാക്കാൻ ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ടീമിനൊപ്പം ആലപ്പുഴയിൽ ഒരു യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ആദ്യത്തേത്, മൊത്തം എത്ര പേർ ഉണ്ടെന്ന് കൃത്യമായി പറയുക, ഗസ്റ്റ് ലിമിറ്റ് ഓരോ ബോട്ടിനും മാറാം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'റിപ്പോർട്ടിംഗ് ടൈം പാലിക്കുക, ലേറ്റ് ആയാൽ ക്രൂയിസിംഗ് സമയം കുറയാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'മൂന്നാമതായി, ഇൻവോയ്സ് ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ അത് ബുക്കിംഗ് സമയത്ത് തന്നെ പറയണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര കൂടുതൽ എളുപ്പമാകും അല്ലേ?')],
 'ഈ 3 കാര്യങ്ങൾ\nമറക്കാതെ ചോദിക്കൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ആലപ്പുഴയിൽ ഒരു ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുകയാണോ? ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര കൂടുതൽ മനോഹരമാക്കാം. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a team outing in Alleppey? Keep these 3 tips in mind for a hassle-free houseboat experience. Comment CORPORATE for more details.',
 cap_mg='Alleppey team outing plan cheyyumpol ee 3 karyangal shradhikkuka. Yathra nalla reethiyil nadathan ithu sahayikkum. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

