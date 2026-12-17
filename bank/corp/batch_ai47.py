# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd196', 'startup_team', 'A', 'veranda', 'ഓഫീസ് ട്രിപ്പിന് ഇൻവോയിസ് വേണോ? \nമുൻപേ പറയണം', [('A', 'wide', 'ബാലാ, സ്റ്റാർട്ടപ്പ് ടീമിനൊപ്പം ആലപ്പുഴയിൽ ഒരു ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'ശാന്തേ, നല്ല കാര്യമാണ്, പക്ഷേ ബുക്കിംഗിന് മുൻപ് ഇൻവോയിസ് കാര്യം സംസാരിക്കണം.'), ('A', 'A', 'അത് നിർബന്ധമാണോ? നേരിട്ട് ചെന്ന് ചോദിച്ചാൽ പോരെ?'), ('V', 'wide', 'പോരാ, ജിഎസ്ടി ഉള്ള ഇൻവോയിസ് എല്ലാ ബോട്ടിലും ഉടനെ ലഭിക്കണമെന്നില്ല.'), ('V', 'V', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് തന്നെ ഈ ആവശ്യം അറിയിച്ച് ഉറപ്പ് വരുത്തണം.'), ('A', 'wide', 'അക്കൗണ്ട്സ് സെക്ഷനിൽ ഇത് ആവശ്യമാണ്, ഞാൻ മുൻകൂട്ടി ചോദിക്കാം.')],
 'ഇൻവോയിസ് കാര്യം\nനേരത്തെ അറിയിക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ഓഫീസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഇൻവോയിസ് ആവശ്യമുണ്ടോ? ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗിന് മുൻപ് തന്നെ ജിഎസ്ടി ബില്ലിനെ കുറിച്ച് ചോദിക്കണം. അവസാന നിമിഷം ബുദ്ധിമുട്ട് ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ഓഫീസിൽ ഇത് നിർബന്ധമാണോ?',
 cap_en="Do you need a GST invoice for your office trip in Alleppey? Make sure to inform the houseboat operator before booking. Don't wait until the last minute to ask for bills. Is an invoice mandatory for your office trips?",
 cap_mg='Office trip-nu invoice venamengil munpe parayanam. Alleppey houseboat booking samayathu thanne GST bill karyam chodikkuka. Last minute-il budhimuttu undakathirikkan ithu sahayikkum. Ningalku invoice nirbandhamano?')

duo('cpd198', 'award_trip', 'A', 'hotellobby', 'അവാർഡ് വിന്നേഴ്സിനുള്ള യാത്രയാണോ? \nഇത് ചോദിക്കൂ', [('A', 'wide', 'ജെയ്സൺ, കമ്പനിയിലെ മികച്ച പെർഫോമൻസ് നടത്തിയവർക്ക് ഒരു ബോട്ട് യാത്ര നൽകുന്നുണ്ട്.'), ('V', 'V', 'നീതൂ, അവർക്ക് പ്രത്യേക പരിഗണന നൽകാൻ ബോട്ടിലെ സൗകര്യങ്ങൾ ചോദിച്ചറിയണം.'), ('A', 'A', 'സിംഗിൾ കോൺടാക്റ്റ് ആയി ഒരാളെ മാത്രം നിശ്ചയിക്കുന്നത് നല്ലതാണോ?'), ('V', 'wide', 'അതെ, ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ വിവരങ്ങൾ ചോദിക്കാൻ ഒരാൾ മതി.'), ('V', 'V', 'ഭക്ഷണത്തിന്റെ മെനുവും റൂട്ടും നേരത്തെ വാട്സാപ്പിൽ വാങ്ങി വെക്കണം.'), ('A', 'wide', 'ശരിയാണ്, അവാർഡ് വിന്നേഴ്സിന് ഇതൊരു നല്ല അനുഭവമായിരിക്കും.')],
 'വിവരങ്ങൾക്ക് ഒരാളെ\nചുമതലപ്പെടുത്തൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് വിന്നേഴ്സിനായി ഒരു യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഒരാളെ മാത്രം കമ്മ്യൂണിക്കേഷൻ ഏൽപ്പിക്കുന്നത് കൺഫ്യൂഷൻ കുറയ്ക്കും. മെനുവും റൂട്ടും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക. അവാർഡ് വിന്നേഴ്സിന് നൽകാൻ ഇതിലും നല്ല യാത്ര വേറെയുണ്ടോ?',
 cap_en='Planning an award trip for your best employees? Assign a single point of contact for all communications with the houseboat. Get the menu and route details in advance. Is there a better reward than a relaxing backwater trip?',
 cap_mg='Award winners-nu vendi trip plan cheyyumpol ee karyangal sradhikkuka. Oru single contact person-ne nishchayikkuka. Menu-vum route-um munpe chodichu mansilakkuka. Ningalude best employees-nu ithu nalla oru gift aayirikkum.')

duo('cpd199', 'hr_planner', 'A', 'office', 'ഹൗസ്ബോട്ട് ബുക്കിംഗിൽ കോൺടാക്റ്റ് \nഒരാൾ മതി', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ട്രിപ്പിന് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ പലരും പല കാര്യങ്ങളാണ് ചോദിക്കുന്നത്.'), ('V', 'V', 'നേഹേ, അത് വലിയ ആശയക്കുഴപ്പമുണ്ടാക്കും, കമ്മ്യൂണിക്കേഷൻ ഒരാൾ വഴി മാത്രം മതി.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് ഗുണം? എല്ലാവർക്കും സംശയങ്ങൾ ഉണ്ടാവില്ലേ?'), ('V', 'wide', 'എല്ലാവരും ചോദിച്ചാൽ വിവരങ്ങൾ മാറാൻ സാധ്യതയുണ്ട്, വാട്സാപ്പ് ഗ്രൂപ്പ് ഒഴിവാക്കാം.'), ('V', 'V', 'ഒരാൾ ചോദിച്ച് അത് ടീമിനെ അറിയിക്കുന്നതാണ് ഏറ്റവും നല്ല രീതി.'), ('A', 'wide', 'ശരിയാണ്, ഇനി മുതൽ കമ്മ്യൂണിക്കേഷന് ഒരാളെ മാത്രം ചുമതലപ്പെടുത്താം.')],
 'ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ\nഇത് ചെയ്യൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗ് സമയത്ത് ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ ഒരു സിംഗിൾ കോൺടാക്റ്റ് പേഴ്സണെ വെക്കുക. വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിക്കാനും ഒരാൾ മതി. നിങ്ങളുടെ ടീം ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ആൾക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Avoid confusion during houseboat bookings by having a single point of contact. One person should handle all communications via WhatsApp. Send this video to the person planning your team trip.',
 cap_mg='Houseboat booking samayathu confusion ozhivakkan oru single contact person-ne vekkuka. WhatsApp-il vivarangal chodikkannum oral mathi. Ningalude team trip plan cheyyunna aalku ee video ayachu kodukkoo.')

duo('cpd200', 'startup_team', 'B', 'balcony', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് \nഈ യാത്ര നൽകാം', [('A', 'wide', 'വിവേക്, എന്റെ സുഹൃത്ത് പുതിയൊരു സ്റ്റാർട്ടപ്പ് തുടങ്ങുകയാണ്, ഒരു യാത്ര പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'അമ്മൂ, ആലപ്പുഴയിലെ ഹൗസ്ബോട്ട് യാത്ര ടീം ബോണ്ടിംഗിന് വളരെ നല്ലതാണ്.'), ('A', 'A', 'അവിടെ അവർക്ക് സെഷനുകൾ നടത്താൻ സാധിക്കുമോ?'), ('V', 'wide', 'സാധിക്കും, പക്ഷേ ആവശ്യമായ സൗകര്യങ്ങൾ ഉണ്ടോ എന്ന് നേരത്തെ ചോദിക്കണം.'), ('V', 'V', 'ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് സമയവും കൃത്യമായി വാട്സാപ്പിൽ വാങ്ങണം.'), ('A', 'wide', 'പുതിയ സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് ഇതൊരു വലിയ ആശ്വാസമായിരിക്കും.')],
 'പുതിയ സംരംഭത്തിന്\nആശംസകൾ', topics.CTAS['corp'][0], theme='new',
 cap_ml='പുതിയൊരു സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് നൽകാൻ പറ്റിയ സർപ്രൈസ് യാത്ര. ടീം ബോണ്ടിംഗിന് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര സഹായിക്കും. വിവരങ്ങൾ നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുക. സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='The perfect surprise trip for a friend starting a new venture. A houseboat trip in Alleppey is great for team bonding. Plan everything in advance via WhatsApp. Send this to a friend who is starting a shop or business.',
 cap_mg='Puthiya oru samrambham thudangunna suhruthinu nalkaan pattiya yatra. Team bonding-nu Alleppey houseboat sahayikkum. Vivarangal munpe chodichu urappikkuka. Business thudangunna suhruthinu ithu ayachu kodukkoo.')

