# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd042', 'hr_planner', 'A', 'office', 'ടീം യാത്രയിൽ സമയം തെറ്റാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, റിപ്പോർട്ടിംഗ് ടൈം പലർക്കും മാറുന്നു.'), ('V', 'V', 'നേഹേ, കൃത്യമായ സമയം എങ്ങനെയറിയും?'), ('A', 'A', 'ബോട്ടുമായി സംസാരിച്ച് എഴുതി വാങ്ങുക.'), ('V', 'wide', 'ആദ്യം തന്നെ സമയം ഉറപ്പാക്കൂ.')],
 'സമയം കൃത്യമായാൽ\nയാത്ര സുഗമം', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം യാത്രകളിൽ സമയക്രമം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കും. നിങ്ങളുടെ അടുത്ത ട്രിപ്പിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Always confirm reporting times with your boat operator in advance. This prevents last-minute confusion for your team. Do you follow this tip?',
 cap_mg='Team yathrakalil samayakramam munkooti chodichu manassilakkuka. Ithu avasana nimishathe ashayakkuzhappam ozhivakkum.')

duo('cpt043', 'startup_team', 'B', 'balcony', '3 കാര്യം: സ്റ്റാർട്ടപ്പ് യാത്രയ്ക്ക്', [('A', 'wide', 'വിവേക്, ആളുകളുടെ എണ്ണം കൃത്യമാകണം.'), ('V', 'V', 'അമ്മൂ, ഭക്ഷണത്തിന്റെ ആവശ്യങ്ങൾ നോക്കണം.'), ('A', 'A', 'സിംഗിൾ കോൺടാക്റ്റ് നിർബന്ധമാണ്.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nവിജയകരമായ യാത്ര', topics.CTAS['corp'][0], theme='tip',
 cap_ml='സ്റ്റാർട്ടപ്പ് ടീം യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ആ ആളുകളുടെ എണ്ണം മുതൽ കോൺടാക്റ്റ് വരെ പ്രധാനമാണ്. ഇത് സഹപ്രവർത്തകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three points in mind when planning a startup team trip. From headcount to contact person, everything matters. Share this with your team.',
 cap_mg='Startup team yathra plan cheyyumbol ee moonu karyangal shradhikkuka. Aa aalukalude ennam muthal contact vare pradhanamanu.')

duo('cpd044', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റ് യാത്രയിൽ ആരെ വിളിക്കും?', [('A', 'wide', 'ജെയ്സൺ, ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ആരുണ്ട്?'), ('V', 'V', 'നീതൂ, ഒരൊറ്റ കോൺടാക്റ്റ് മതിയോ?'), ('A', 'A', 'കാര്യങ്ങൾ സംസാരിക്കാൻ ഒരാൾ വേണം.'), ('V', 'wide', 'ഒറ്റ കോൺടാക്റ്റ് ഏർപ്പാടാക്കൂ.')],
 'ഒരൊറ്റ കോൺടാക്റ്റ്\nഎല്ലാത്തിനും പരിഹാരം', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ക്ലയന്റുമൊത്തുള്ള യാത്രയിൽ ആശയവിനിമയത്തിനായി ഒരൊറ്റ കോൺടാക്റ്റ് മാത്രം വെക്കുക. ഇത് വിവരങ്ങൾ കൈമാറാൻ വളരെ എളുപ്പമാക്കും. നിങ്ങൾ ഇത് ചെയ്യാറുണ്ടോ?',
 cap_en='Keep a single contact person for client trips to avoid communication gaps. This makes coordination smooth. Do you practice this?',
 cap_mg='Clientumothulla yathrayil ashayavimintimaykkayi orotta contact mathram vekkuka. Ithu vivarangal kaimaran romba eluppamakum.')

duo('cpd045', 'offsite_day', 'A', 'veranda', 'ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുന്നുണ്ടോ?', [('A', 'wide', 'ബാലാ, എല്ലാം ഒരേ ദിവസമാണോ വേണ്ടത്?'), ('V', 'V', 'ശാന്തേ, അതോ രാത്രിയും തങ്ങുന്നുണ്ടോ?'), ('A', 'A', 'ആദ്യം ഇത് തീരുമാനിക്കണം.'), ('V', 'wide', 'വിശാംശങ്ങൾ എഴുതി വാങ്ങുക.')],
 'ദിവസം ഉറപ്പിച്ചാൽ\nബാക്കി എളുപ്പം', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഓഫ്സൈറ്റ് ഡേ ഒരുദിവസം മതിയോ അതോ രാത്രി താമസം വേണോ എന്ന് ആദ്യം തീരുമാനിക്കുക. അതിനുശേഷം ബോട്ട് ഓപ്പറേറ്ററുമായി സംസാരിക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Decide whether your offsite day is a day trip or overnight stay first. Then discuss details with the operator. Share this useful tip.',
 cap_mg='Offsite day oru divasam mathiyo atho rathriyil thamasam veno ennu adyam thirumanikkuka. Athinusehosham boat operatorumayi samsarikku.')

duo('cpd046', 'award_trip', 'A', 'houseboat', 'അവാർഡ് യാത്രയിൽ ഇൻവോイス വേണോ?', [('A', 'wide', 'ബൈജൂ, ബില്ലിംഗ് വിവരങ്ങൾ ചോദിക്കാറുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ആവശ്യങ്ങൾ ആദ്യം തന്നെ പറയണം.'), ('A', 'A', 'ഇൻവോイス ആവശ്യങ്ങൾ ഉറപ്പാക്കൂ.'), ('V', 'wide', 'എല്ലാം എഴുതി സൂക്ഷിക്കുക.')],
 'ബില്ലിംഗ് കൃത്യമായാൽ\nഇടപാടുകൾ സുതാര്യം', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് യാത്രകൾക്കായി ഇൻവോイス അല്ലെങ്കിൽ ബില്ലിംഗ് ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയുക. ഇത് സ്ഥാപനത്തിന്റെ കണക്കുകൾ സൂക്ഷിക്കാൻ സഹായിക്കും. ഈ വിവരം സുഹൃത്തുക്കളോട് പറയൂ.',
 cap_en='Always communicate your billing and invoice needs in advance for award trips. This keeps your accounts clear. Did you know this?',
 cap_mg='Award yathrakalkkayi invoice allengil billing avashyangal munkooti parayuka. Ithu sthapanathinte kanakukal sookshikkan sahayikkum.')

duo('cpd047', 'startup_team', 'A', 'park', 'സ്റ്റാർട്ടപ്പ് യാത്ര ബോർഡിംഗ് പോയിന്റ്', [('A', 'wide', 'അനന്തു, എവിടെയാണ് എല്ലാവരും ഒത്തുകൂടേണ്ടത്?'), ('V', 'V', 'ഗായത്രീ, കൃത്യമായ സ്ഥലം അറിയാമോ?'), ('A', 'A', 'ബോട്ടുമായി സംസാരിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'സ്ഥലം വാട്സാപ്പിൽ വാങ്ങൂ.')],
 'ബോർഡിംഗ് പോയിന്റ്\nകൃത്യമായി അറിയുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പ് ടീം യാത്രയ്ക്കായി കൃത്യമായ ബോർഡിംഗ് പോയിന്റ് ഏതെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഇത് എല്ലാവർക്കും സമയത്ത് എത്താൻ സഹായിക്കും. നിങ്ങളുടെ അടുത്ത ട്രിപ്പിൽ ഇത് ചെയ്യുമല്ലോ?',
 cap_en='Confirm the exact boarding point for your startup team trip in advance. This helps everyone arrive on time. Will you try this?',
 cap_mg='Startup team yathrakkayi krithyamaya boarding point ethennu munkooti chodichariyuka. Ithu ellavarkkum samayathu ethtan sahayikkum.')

duo('cpt048', 'startup_team', 'B', 'office', 'പുതിയ സംരംഭം തുടങ്ങുന്ന സുഹൃത്ത്', [('A', 'wide', 'രാഹുലേ, ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'നേഹേ, കാര്യങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങുക.'), ('V', 'wide', 'ഈ വിവരം അദ്ദേഹത്തിന് അയക്കൂ.')],
 'പുതിയ സംരംഭം തുടങ്ങുന്ന\nനിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='പുതിയ സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയക്കൂ. ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഇത് എളുപ്പമാക്കും. ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Send this to your friend starting a new venture. It makes planning team outings much easier. Share this reel with them.',
 cap_mg='Puthiya samrambham thudangunna ningalude suhruthinu ithu ayakku. Team outing plan cheyyumbol shradhikkendaya karyangal ithu eluppamakum.')

