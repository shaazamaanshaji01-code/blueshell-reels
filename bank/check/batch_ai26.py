# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd103', 'online_booker', 'B', 'houseboat', 'കുട്ടികളുടെ ലൈഫ് ജാക്കറ്റ്\nഉണ്ടെന്ന് ഉറപ്പാക്കിയോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് കാണില്ലേ?'), ('V', 'V', 'ലക്ഷ്മീ, മുതിർന്നവർക്ക് കാണും, പക്ഷെ കുട്ടികളുടെ സൈസ് വേണം.'), ('A', 'A', 'ചെറിയ കുട്ടികൾക്ക് പറ്റുന്ന ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് സുരക്ഷ ഉറപ്പാക്കൂ.')],
 'സുരക്ഷയാണ് ആദ്യം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ കുട്ടികളുടെ സുരക്ഷ വളരെ പ്രധാനമാണ്. കുട്ടികൾക്കുള്ള ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കുക. യാത്ര തുടങ്ങുന്നതിന് മുൻപ് സുരക്ഷ ഉറപ്പാക്കുന്നത് നല്ലതാണ്. സുരക്ഷിതമായി യാത്ര ചെയ്യാൻ നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കാമോ?',
 cap_en='Safety is important during a houseboat trip. Always ask if proper life jackets for kids are available before booking. Ensuring safety early makes the journey worry-free. Do you check safety gear before booking?',
 cap_mg='Houseboat yathrayil kuttikalude suraksha valare pradhanamanu. Kuttikalkulla life jacket undo enn mumpooti chodich urappaakkuka. Yathra thudangunnathin mump suraksha urappaakkunnathennum nallathanu. Clear information veno?')

duo('ckd104', 'burned_before', 'A', 'jetty', 'റദ്ദാക്കിയാൽ പണം\nതിരികെ കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, മോശം കാലാവസ്ഥ വന്നാൽ യാത്ര റദ്ദാക്കേണ്ടി വരില്ലേ?'), ('V', 'V', 'ഫാത്തിമാ, അതെ, അപ്പോൾ പണം തിരികെ തരുമോ?'), ('A', 'A', 'കാൻസലേഷൻ റീഫണ്ട് നിയമങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'wide', 'വ്യക്തമായ വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങൂ.')],
 'നിയമങ്ങൾ വ്യക്തമാക്കൂ\nടെൻഷൻ ഒഴിവാക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='യാത്ര റദ്ദാക്കേണ്ടി വന്നാൽ റീഫണ്ട് നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് മുൻകൂട്ടി അറിഞ്ഞിരിക്കണം. കാലാവസ്ഥ വ്യതിയാനം വരികയാണെങ്കിൽ ഉള്ള കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്. നിങ്ങളുടെ ബുക്കിംഗ് സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Always clarify cancellation and refund rules before confirming a boat trip. Getting clear policies on WhatsApp protects you in case of unexpected weather. What details do you usually confirm?',
 cap_mg='Yathra raddakkandi vannal refund niyamangal enthokkeyanenn mumpooti arinjirikkanam. Kalavastha prashnamayalulla karyangal WhatsAppil ezhuthi vangukayaanu nallath. Ningalude doubt clarify cheyyan tayarano?')

duo('ckd105', 'big_group_booking', 'A', 'balcony', 'അധികം ആളുകൾ വന്നാൽ\nമുൻകൂട്ടി പറയേണ്ടതുണ്ടോ?', [('A', 'wide', 'വിവേക്, ബുക്കിംഗിൽ പറഞ്ഞതിൽ കൂടുതൽ ആളുകൾ വന്നാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'അമ്മൂ, പരമാവധി ആളുകളുടെ പരിധിയും എക്സ്ട്രാ പേഴ്സൺ റൂളും ഉണ്ട്.'), ('A', 'A', 'അധികം ആളുകൾ ഉണ്ടെങ്കിൽ അത് മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കണം.'), ('V', 'wide', 'വ്യക്തത ഉണ്ടായാൽ യാത്ര സന്തോഷമാകും.')],
 'നിയന്ത്രണങ്ങൾ അറിയൂ\nയാത്ര സുരക്ഷിതമാക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='കൂട്ടമായി യാത്ര പോകുമ്പോൾ പരമാവധി ആളുകളുടെ എണ്ണവും എക്സ്ട്രാ പേഴ്സൺ നിയമങ്ങളും വ്യക്തമായി അറിഞ്ഞിരിക്കണം. മുൻകൂട്ടി ചോദിച്ചാൽ അവസാന നിമിഷത്തെ പ്രയാസങ്ങൾ ഒഴിവാക്കാം. ഗ്രൂപ്പ് ബുക്കിംഗിനെ കുറിച്ച് ചോദിക്കൂ.',
 cap_en='When travelling as a group, check maximum guest limits and extra-person rules beforehand. Clarifying guest numbers in advance avoids last-minute hassles. Do you confirm guest limits early?',
 cap_mg='Group yathra pokumbol paramavadhi aalukalude ennavum extra person niyamangalum clear aayi arinjirikkanam. Mumpooti chodichal prashangal ozhivakkam. Group booking doubt undo?')

duo('ckd106', 'far_away_booker', 'A', 'home', 'ആലപ്പുഴ യാത്ര പ്ലാൻ\nചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയക്കൂ!', [('A', 'wide', 'അരുണേ, ബോട്ടിൽ എപ്പോഴാണ് ചെക്ക് ഇൻ ചെക്ക് ഔട്ട് സമയം?'), ('V', 'V', 'സ്നേഹേ, സമയവും ക്രൂയിസിംഗ് സമയവും ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'ഭക്ഷണവും എസി സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ പറയൂ.'), ('V', 'wide', 'വ്യക്തമായ വിവരങ്ങൾ ഉള്ള ബുക്കിംഗ് ആണ് നല്ലത്.')],
 'കൂട്ടുകാരന് ഇത് അയക്കൂ\nയാത്ര കളറാക്കട്ടെ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട്, എസി സമയം എന്നിവ വ്യത്യസ്തമാണ്. ഇവ വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ഓർക്കുക. ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check-in, check-out, and AC hours vary between boats. Always get inclusion details in writing via WhatsApp. Send this to a friend planning an Alleppey trip.',
 cap_mg='Houseboatil check-in, check-out, AC samayam ellam maari varam. Iva WhatsAppil ezhuthi vangukayaanu nallath. Alappuzha yathra plan cheyyunna koottukaaranu ithu ayachu kodukkoo.')

duo('ckd107', 'first_booking', 'B', 'railway', 'ബോർഡിംഗ് പോയിന്റ്\nകൃത്യമായി ചോദിച്ചോ?', [('A', 'wide', 'ദിനേശേ, യാത്രയുടെ അന്ന് ബോട്ട് എവിടെയാണെന്ന് എങ്ങനെയറിയും?'), ('V', 'V', 'ഷീബേ, കൃത്യമായ ബോർഡിംഗ് സ്ഥലവും കോൺടാക്റ്റ് വ്യക്തിയുടെ നമ്പറും വാങ്ങണം.'), ('A', 'A', 'അന്ന് വിളിക്കാൻ ഒരാളുടെ പേരും ഫോൺ നമ്പറും വാട്സാപ്പിൽ വാങ്ങൂ.'), ('V', 'wide', 'അവസാന നിമിഷത്തെ ഓട്ടം ഒഴിവാക്കാം.')],
 'വഴി തെറ്റാതിരിക്കാൻ\nനമ്പർ വാങ്ങൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='യാത്ര ദിവസത്തെ ബോർഡിംഗ് പോയിന്റും വിളിക്കേണ്ട വ്യക്തിയുടെ ഫോൺ നമ്പറും മുൻകൂട്ടി വാങ്ങണം. ഇത് വഴി അവസാന നിമിഷത്തെ തെറ്റിദ്ധാരണകൾ ഒഴിവാക്കാം. ബോർഡിംഗ് ലൊക്കേഷനെ കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en="Always confirm the exact boarding point and a contact person's details before your trip. Having a clear contact person ensures a smooth start to your journey. Do you get boarding contacts in advance?",
 cap_mg='Yathra divasathe boarding pointum vilikkenda aalude phone numberum mumpooti vanguka. Ith vazhi avasana nimishathe prashangal ozhivakkam. Boarding details doubt undo?')

duo('ckd108', 'online_booker', 'A', 'canal', 'അഡ്വാൻസ് അടയ്ക്കുമ്പോൾ\nഅറിയേണ്ട കാര്യം!', [('A', 'wide', 'സുനിലേ, അഡ്വാൻസ് തുക എങ്ങനെയെന്ന് ഉറപ്പില്ല.'), ('V', 'V', 'പ്രിയേ, ആർക്കാണ് കൊടുക്കേണ്ടത് എന്ന് കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'അഡ്വാൻസ് നൽകിയ ശേഷം രസീത് വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.'), ('V', 'wide', 'തെളിവ് കൈയിൽ ഉണ്ടെങ്കിൽ പേടി വേണ്ട.')],
 'അഡ്വാൻസ് അടച്ചാൽ\nരസീത് വാങ്ങൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='അഡ്വാൻസ് നൽകുന്നതിന് മുൻപ് ആർക്കാണ് പണം കൈമാറേണ്ടതെന്ന് ഉറപ്പാക്കുക. പണം നൽകിയ ശേഷം ഉറപ്പായും രസീത് വാട്സാപ്പിൽ വാങ്ങണം. ബുക്കിംഗ് കാര്യങ്ങളിൽ സംശയമുണ്ടോ?',
 cap_en='Before paying an advance, verify who you are paying to and always demand a receipt. Having written confirmation on WhatsApp keeps your booking secure. Need booking assistance?',
 cap_mg='Advance nalkunnathin mump aarkkaanu panam nalkendathenn urappakkuka. Panam nalkiya shesham receipt WhatsAppil vanguka. Booking doubts undo?')

duo('ckt109', 'first_booking', 'A', 'sunset', '3 കാര്യം:\nബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കൂ!', [('A', 'wide', 'ലിജോ, ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്താണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'രശ്മീ, ഒന്ന്, ബോട്ടിന്റെ നിലവിലെ വീഡിയോ ചോദിക്കണം.'), ('A', 'A', 'രണ്ട്, ഭക്ഷണവും എസി സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'മൂന്ന്, കൃത്യമായ അഡ്വാൻസ് രസീതും വാങ്ങണം.')],
 'കൃത്യമായി ചോദിക്കൂ\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് യഥാർത്ഥ വീഡിയോ, ഭക്ഷണ-എസി സമയങ്ങൾ, അഡ്വാൻസ് രസീത് എന്നിവ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. കാര്യങ്ങൾ വ്യക്തമായാൽ യാത്ര ആസ്വദിക്കാം. സഹായത്തിന് CHECKLIST എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Before booking, ask for a recent boat video, WhatsApp confirmation of AC and meal times, and a proper advance receipt. Clear planning guarantees a pleasant trip. Comment CHECKLIST for details.',
 cap_mg='Boat book cheyyunnathin mump recent video, food-AC hours, advance receipt ennivayellam WhatsAppil vanguka. Karyangal clear ayal yathra rasakaramakam. CHECKLIST enn comment cheyyu.')

