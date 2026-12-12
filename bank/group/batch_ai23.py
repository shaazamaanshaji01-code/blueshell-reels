# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd112', 'college_friends', 'A', 'balcony', 'കൂട്ടുകാരുമായി യാത്ര പോകാൻ\nപ്ലാൻ ചെയ്യുകയാണോ?', [('A', 'wide', 'വിവേക്, കോളജ് കൂട്ടുകാർ ഒന്നിച്ച് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ പാട്ട് വെക്കാൻ പറ്റു\u200cമോ?'), ('V', 'V', 'അമ്മൂ, ഓരോ ബോട്ടിലും സംഗീത നിയമങ്ങൾ വ്യത്യസ്തമാണ്.'), ('A', 'A', 'മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ യാത്രയുടെ സന്തോഷം പോകും.')],
 'ട്രെൻഡ് സെറ്റ് ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ.', topics.CTAS['group'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ പാട്ട് വെക്കുന്നതിന് ഓരോ ബോട്ടിലും നിയമങ്ങൾ വ്യത്യസ്തമാണ്. യാത്രയ്ക്ക് മുൻപ് ബോട്ടുടമയോട് സംസാരിച്ച് വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങുക. ഈ വിവരങ്ങൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Music rules vary for each houseboat in Alleppey. Check with the operator on WhatsApp before booking. Share this with the friend planning your group trip.',
 cap_mg='Alappuzha houseboat yathrayil paattu vekkunnathinu niyamangal vyathyasthamaan. Yathraykku munpu WhatsAppil choadhikkaam. Ee vivaram trip plan cheyyunna koottukaaranu ayachoofoo.')

duo('grd113', 'office_friends', 'B', 'office', 'ഓഫീസ് ട്രിപ്പിൽ ആളുകൾ\nകൂടിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, യാത്രയ്ക്ക് തൊട്ടുമുമ്പ് ഓഫീസിലെ ആളുകളുടെ എണ്ണം കൂടിയാലോ?'), ('V', 'V', 'നേഹേ, അധിക ആളുകളെ കയറ്റാൻ ബോട്ടിന് പരിധിയുണ്ട്.'), ('A', 'A', 'ആളെണ്ണം മാറിയാൽ എന്ത് ചെയ്യണമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'നേരത്തെ അറിയിച്ചാൽ തടസ്സങ്ങൾ ഒഴിവാക്കാം.')],
 'മാറ്റങ്ങൾ മുൻകൂട്ടി\nഎഴുതി ചോദിക്കൂ.', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് യാത്രകളിൽ അവസാന നിമിഷം ആളെണ്ണം മാറിയാൽ ബോട്ടിന്റെ പരിധി തടസ്സമായേക്കാം. മാറ്റങ്ങൾ സംഭവിച്ചാൽ എന്ത് ചെയ്യണമെന്ന് നേരത്തെ വാട്സാപ്പിൽ ചോദിക്കണം. ഗ്രൂപ്പ് യാത്രകളെക്കുറിച്ചുള്ള സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='If guest counts change last minute for office trips, boat capacity limits may apply. Confirm policy details on WhatsApp early. Comment for more group trip tips.',
 cap_mg='Office tripukalil aalennam maariyaal boat limit dikkatyaakaam. WhatsAppil choadhichu urappaakkoo. Samshayangal comment cheyyoo.')

duo('grd114', 'big_gang', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിലെ ഭക്ഷണ മෙනു\nഎല്ലാവർക്കും ഒന്നുതന്നെയോ?', [('A', 'wide', 'ബൈജൂ, വലിയ ഗ്രൂപ്പ് പോകുമ്പോൾ ഭക്ഷണ മෙනു മുൻകൂട്ടി അറിയാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, മෙනുവും സമയവും ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'നിങ്ങളുടെ ഗ്രൂപ്പിനുള്ള മෙනു വാട്സാപ്പിൽ ചോദിച്ച് വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായി അറിഞ്ഞാൽ യാത്ര കൂടുതൽ ആസ്വദിക്കാം.')],
 'ഭക്ഷണ മෙනു\nചോദിച്ച് മനസ്സിലാക്കൂ.', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് നൽകുമ്പോഴുള്ള ഭക്ഷണ മෙනു ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. യാത്രയ്ക്ക് മുൻപ് മෙනു വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തത വരുത്തുക. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Food menus for large groups differ between boats. Get menu details in writing on WhatsApp before traveling. Got questions about food?',
 cap_mg='Valiya grouppukalkkulla food menu vyathyasthamaan. WhatsAppil choadhichu urappaakkoo. Samshayangal comment cheyyoo.')

