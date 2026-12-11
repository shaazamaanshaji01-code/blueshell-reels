# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckt046', 'first_booking', 'B', 'jetty', '3 കാര്യം:\nവാട്സാപ്പിൽ ചോദിക്കണം!\nഇത് അറിഞ്ഞിരിക്കുക.', [('A', 'wide', 'അജ്മലേ, എന്തൊക്കെ ഉൾപ്പെടുന്നു എന്ന് അറിയാമോ?'), ('V', 'V', 'ഫാത്തിമാ, എഴുതി വാങ്ങാൻ മടിയാണോ?'), ('A', 'A', 'വാട്സാപ്പിൽ എല്ലാം ചോദിച്ചു ഉറപ്പിക്കുക.'), ('V', 'wide', 'വ്യക്തത ഉണ്ടായാൽ ടെൻഷൻ ഒഴിവാക്കാം.')],
 'എഴുതി വാങ്ങ്\nസുരക്ഷിതമായി.', topics.CTAS['check'][0], theme='tip',
 cap_ml='ആദ്യമായി യാത്ര പോകുമ്പോൾ വാട്സാപ്പിൽ കാര്യങ്ങൾ എഴുതി വാങ്ങുക. ഭക്ഷണവും സമയവും കൃത്യമായി ചോദിക്കണം. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='When traveling for the first time, get details in writing on WhatsApp. Ask about food and timings clearly. Share this tip with friends.',
 cap_mg='Aadyamayi yathra pokumpol WhatsApp-il karyangal ezhuthi vanguka. Bhakshanamum samayavum kruthyamayi chodikkanam. Ee vivaram mattulravarilekkum ethikku.')

duo('ckd047', 'burned_before', 'B', 'canal', 'കഴിഞ്ഞ തവണ പണി കിട്ടിയോ?\nഇനി ആവർത്തിക്കരുത്.\nശ്രദ്ധിക്കൂ.', [('A', 'wide', 'സുനിലേ, അഡ്വാൻസ് കൊടുത്ത ശേഷം ടെൻഷൻ ആണോ?'), ('V', 'V', 'പ്രിയേ, എത്ര തുക നൽകണം?'), ('A', 'A', 'രസീത് ചോദിച്ചു വാങ്ങി സൂക്ഷിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി മാത്രം പണം നൽകുക.')],
 'രസീത് ചോദിക്കൂ\nവിശ്വസിച്ച്.', topics.CTAS['check'][0], theme='crm',
 cap_ml='മുൻപ് യാത്രകളിൽ ബുദ്ധിമുട്ട് നേരിട്ടിട്ടുണ്ടോ? അഡ്വാൻസ് തുക നൽകും മുൻപ് രസീത് ചോദിച്ചു വാങ്ങുക. സുരക്ഷിതമായി പണം നൽകുന്നതെങ്ങനെ എന്ന് അറിയാമോ?',
 cap_en='Have you faced issues in past trips? Ask for a receipt before paying the advance amount. Do you know how to pay safely?',
 cap_mg='Munpu yathrakalil buddhimuttu നേരിttitundo? Advance thuka nalkum munpu reseethu chodichu vanguka. Surakshithamayi panam nalkunnathengane ennu ariyamo?')

duo('ckd048', 'big_group_booking', 'A', 'homestay', 'കൂട്ടമായി പോകുമ്പോൾ\nആളുകൾ കൂടിയോ?\nഇത് അറിയണം.', [('A', 'wide', 'ജോമോനേ, അധിക ആളുകൾ വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ടീനേ, പരിധി എത്രയെന്ന് ചോദിച്ചോ?'), ('A', 'A', 'അധിക അംഗങ്ങളുടെ നിയമം ചോദിച്ചറിയൂ.'), ('V', 'wide', 'ആളുകൾ കൂടുന്നതിന് മുൻപ് സംസാരിക്കുക.')],
 'ആളുകളുടെ കണക്ക്\nകൃത്യമാക്കൂ.', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂടുതൽ ആളുകൾ ഒപ്പം വരുമ്പോൾ നിയമങ്ങൾ കൃത്യമായി ചോദിക്കുക. ബെഡ്റൂം വിവരങ്ങളും അതിഥികളുടെ പരിധിയും അറിയണം. നിങ്ങളുടെ കൂട്ടത്തിൽ ആരെങ്കിലും ഇങ്ങനെ ചെയ്യാറുണ്ടോ?',
 cap_en='When traveling with a large group, ask about rules clearly. Know the bedroom details and guest limits. Does anyone in your group do this?',
 cap_mg='Kooduthal alukal oppam varumbol niyamangal kruthyamayi chodikkuka. Bedroom vivarangalum athithikalude paridhiyum ariyanam. Ningalude koottathil aarengilum ingane cheyyarundo?')

duo('ckd049', 'far_away_booker', 'A', 'balcony', 'ദൂരെ നിന്നെയാണോ ബുക്കിംഗ്?\nഇത് മറക്കരുത്.\nശ്രദ്ധിക്കുക.', [('A', 'wide', 'വിവേക്, മോശം കാലാവസ്ഥ വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'അമ്മൂ, പണം തിരികെ കിട്ടുമോ?'), ('A', 'A', 'ക്യാൻസലേഷൻ നിയമങ്ങൾ വ്യക്തമായി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും മുൻകൂട്ടി അറിയുക.')],
 'ചട്ടം അറിയൂ\nസമാധാനത്തോടെ.', topics.CTAS['check'][0], theme='new',
 cap_ml='ദൂരെ സ്ഥലങ്ങളിൽ നിന്ന് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കുക. ക്യാൻസലേഷൻ, റീഫണ്ട് നിയമങ്ങൾ വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കണം. ഈ വിവരം ഉപകാരപ്പെടുമോ?',
 cap_en='Be careful when booking from far away places. Understand cancellation and refund rules clearly. Will this information be useful?',
 cap_mg='Doore sthalangalil ninnu book cheyyumpol sradhikkuka. Cancellation, refund niyamangal kruthyamayi chodichu manassilakkanam. Ee vivaram upakarappadumo?')

duo('ckd050', 'online_booker', 'A', 'office', 'ബോർഡിംഗ് എവിടെ?\nആരെ വിളിക്കും?\nകൃത്യമായി അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, സ്ഥലം മാറി പോകാറുണ്ടോ?'), ('V', 'V', 'നേഹേ, ബോർഡിംഗ് പോയിന്റ് എവിടെയാണ്?'), ('A', 'A', 'അന്ന് വിളിക്കേണ്ട നമ്പറും ചോദിക്കുക.'), ('V', 'wide', 'യാത്ര തുടങ്ങും മുൻപ് ഉറപ്പാക്കൂ.')],
 'സ്ഥലം ഉറപ്പിക്കൂ\nകൃത്യമായി.', topics.CTAS['check'][0], theme='faq',
 cap_ml='യാത്രയുടെ ദിവസം ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി ചോദിച്ചറിയുക. അന്ന് ബന്ധപ്പെടേണ്ട വ്യക്തിയുടെ വിവരവും കൈയ്യിൽ കരുതണം. ഈ കാര്യം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Know the boarding point clearly on the day of travel. Keep the contact person details ready. Do you usually check this?',
 cap_mg='Yathrayude divasam boarding point kruthyamayi chodichu ariyuka. Annu bandhapedenda vyakthiyude vivaramum kaiyil karutanam. Ee karyam sradhikkarundo?')

duo('ckd051', 'first_booking', 'A', 'veranda', 'സുരക്ഷാ കാര്യങ്ങൾ\nശ്രദ്ധിക്കാറുണ്ടോ?\nഇത് അറിഞ്ഞിരിക്കണം.', [('A', 'wide', 'ബാലാ, എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ?'), ('V', 'V', 'ശാന്തേ, കുട്ടികളുടെ സൈസ് കിട്ടുമോ?'), ('A', 'A', 'സുരക്ഷാ ഉപകരണങ്ങൾ ഉറപ്പുവരുത്തുക.'), ('V', 'wide', 'യാത്രയിൽ സുരക്ഷയാണ് പ്രധാനം.')],
 'സുരക്ഷ ഉറപ്പുകൂട്ടി\nയാത്ര ചെയ്യുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='ബോട്ട് യാത്രയിൽ കുട്ടികൾക്കായുള്ള ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. സുരക്ഷയ്ക്ക് പ്രാധാന്യം നൽകി യാത്ര ചെയ്യുക. ഈ റീൽ കേരളത്തിലേക്ക് യാത്ര പോകുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure life jackets including kids sizes are available on the boat. Prioritize safety during travel. Send this reel to your friend planning a Kerala trip.',
 cap_mg='Boat yathrayil kuttyukalkkayulla life jackets undennu urappakkuka. Surakshakku pradhanyam nalki yathra cheyyuka. Ee reel Keralathilekku yathra pokunna kootukaran anachu kodukku.')

