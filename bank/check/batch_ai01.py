# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd001', 'first_booking', 'A', 'houseboat', 'വീഡിയോ ചോദിക്കാൻ\nനാണം തോന്നുന്നുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, പഴയ ഫോട്ടോ മാത്രം കണ്ടാണ് പലരും ബോട്ട് ബുക്ക് ചെയ്യുന്നത്.'), ('V', 'V', 'ലക്ഷ്മീ, അതിൽ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ ബോട്ടിന്റെ പുതിയ വീഡിയോ വാങ്ങണം.'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക.')],
 'നേരിട്ടുള്ള വീഡിയോ\nകണ്ട് ബോട്ട് ഉറപ്പിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്\u200cബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ബോട്ടിന്റെ ഏറ്റവും പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക. ഫോട്ടോകൾ പഴയതാകാൻ സാധ്യതയുണ്ട്. സംശയങ്ങൾ ഒഴിവാക്കാൻ ചെക്ക്\u200cലിസ്റ്റ് സഹായിക്കും.',
 cap_en='Always ask for a recent video of the houseboat before booking, not just old photos. Get our planning checklist to avoid surprises.',
 cap_mg='Houseboat book cheyyunnathinu munp boatinte recent video chodhichu vaangukaa. Photos pazhayathaakaam.')

duo('ckd003', 'burned_before', 'A', 'jetty', 'ബോട്ടിൽ എത്തുമ്പോൾ\nആളെ കാണുന്നില്ലേ?', [('A', 'wide', 'അജ്മലേ, അന്ന് ജെട്ടിയിൽ ചെന്നപ്പോൾ സഹായിക്കാൻ ആരും ഉണ്ടായിരുന്നില്ല.'), ('V', 'V', 'ഫാത്തിമാ, അത് വലിയ കഷ്ടം തന്നെയാണല്ലോ!'), ('A', 'A', 'കയറുന്ന സ്ഥലവും അവിടുത്തെ കോൺടാക്റ്റ് ആളുടെ നമ്പറും മുൻപേ വാങ്ങണം.'), ('V', 'wide', 'പോകുന്ന ദിവസം വിളിക്കാൻ ഒരാളുടെ നമ്പർ ഉറപ്പാക്കുക.')],
 'ബോർഡിംഗ് പോയിന്റും\nആളെയും ഉറപ്പാക്കുക', topics.CTAS['check'][0], theme='new',
 cap_ml='യാത്ര പുറപ്പെടുന്ന ദിവസം ബോർഡിംഗ് പോയിന്റിൽ നിങ്ങളെ സഹായിക്കാൻ ഉള്ള ആളുടെ പേരും ഫോൺ നമ്പറും മുൻകൂട്ടി വാങ്ങുക. കൂടുതൽ വിവരങ്ങൾക്ക് ചെക്ക്\u200cലിസ്റ്റ് ചോദിക്കൂ.',
 cap_en='Make sure you have the exact boarding location and contact person details for the day of travel. Get our backwater guide.',
 cap_mg='Yathra divasam boarding pointil sahayakathinu aalute phone number munkootti vaanguka.')

duo('ckd004', 'big_group_booking', 'B', 'canal', 'ആളുകൾ കൂടുതൽ ഉണ്ടോ?\nഇത് ശ്രദ്ധിക്കൂ!', [('A', 'wide', 'സുനിലേ, കൂടുതൽ ആളുകൾ വരുമ്പോൾ മുറികൾ തികയാതെ വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'പ്രിയേ, ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ അത് ചോദിക്കണമായിരുന്നില്ലേ?'), ('A', 'A', 'പരമാവധി ആളുകളുടെ എണ്ണവും അധിക ആളുകളുടെ നിയമവും മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'മുറികളുടെ എണ്ണവും ആളുകളുടെ പരിധിയും വ്യക്തമാക്കുക.')],
 'ആളുകളുടെ എണ്ണം\nമുൻകൂട്ടി ഉറപ്പിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പായി പോകുമ്പോൾ പരമാവധി ആളുകളുടെ എണ്ണവും എക്സ്ട്രാ പേഴ്സൺ നിയമങ്ങളും വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക. ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ ചെക്ക്\u200cലിസ്റ്റ് സഹായിക്കും.',
 cap_en='Check bedroom limits and extra person rules before booking for a large group. Request our planning checklist for details.',
 cap_mg='Valiya group aayi pokumbol max guest limit, extra person rules clear aayi chodhikkuka.')

duo('ckd005', 'far_away_booker', 'B', 'home', 'മഴ വന്നാൽ ബുക്കിംഗ്\nക്യാൻസൽ ആകുമോ?', [('A', 'wide', 'അരുണേ, മോശം കാലാവസ്ഥ കാരണം യാത്ര മാറ്റേണ്ടി വന്നാൽ എന്താകും?'), ('V', 'V', 'സ്നേഹേ, പണം തിരികെ കിട്ടുമോ എന്ന് സംശയമാണ്.'), ('A', 'A', 'ക്യാൻസലേഷൻ, റീഫണ്ട് നിയമങ്ങൾ ബുക്ക് ചെയ്യും മുൻപേ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'മഴയും കാലാവസ്ഥയും മുന്നിൽ കണ്ട് നിയമങ്ങൾ ചോദിക്കുക.')],
 'റീഫണ്ട് നിയമങ്ങൾ\nമുൻകൂട്ടി അറിയുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='മോശം കാലാവസ്ഥയോ മറ്റോ വന്നാൽ ക്യാൻസലേഷൻ, റീഫണ്ട് നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് മുൻകൂട്ടി ഉറപ്പാക്കുക. കൂടുതൽ ടിപ്പുകൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Always check cancellation and refund policies including weather conditions before making a booking. Get our guide.',
 cap_mg='Moshamaaya kaalaavastha vannaal cancellation, refund rules enthennmunkootti chochumanassilaakkuka.')

duo('ckd006', 'online_booker', 'B', 'balcony', 'അഡ്വാൻസ് അടയ്ക്കും മുൻപ്\nഇത് കാണുക!', [('A', 'wide', 'വിവേക്, അഡ്വാൻസ് പണം ആരുടെ അക്കൗണ്ടിലേക്കാണ് അയക്കേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, അത് കൃത്യമായി ചോദിക്കേണ്ട കാര്യമല്ലേ?'), ('A', 'A', 'ആർക്കാണ് പണം നൽകുന്നത് എന്ന് ഉറപ്പാക്കി രസീത് വാങ്ങി വെക്കണം.'), ('V', 'wide', 'പണം അടച്ചാൽ ഉടൻ രസീത് വാങ്ങാൻ മറക്കരുത്.')],
 'അഡ്വാൻസ് അടച്ചാൽ\nരസീത് ചോദിച്ചു വാങ്ങൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='അഡ്വാൻസ് പണം അയക്കുമ്പോൾ ആരുടെ അക്കൗണ്ടിലേക്കാണ് പോകുന്നതെന്ന് ഉറപ്പാക്കി രസീത് വാങ്ങുക. യാത്ര പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Confirm payment details and always collect a receipt when paying advance amounts. Send this to a friend planning a trip.',
 cap_mg='Advance panam ayakkumbol aatute account-ilekkaannu urappaakki receipt vaanguka. Ee reel aavashyamulla koottukaarkku ayachu kodukkoo.')

duo('ckt007', 'first_booking', 'A', 'houseboat', '3 കാര്യം:\nബുക്കിംഗിന് മുൻപ്!', [('A', 'wide', 'ബൈജൂ, ഹൗസ്\u200cബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ആദ്യം ചോദിക്കേണ്ടത്?'), ('V', 'V', 'ലക്ഷ്മീ, ചില പ്രധാന കാര്യങ്ങൾ വിട്ടുപോകാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'വീഡിയോ, എഴുതിത്തന്ന വിവരങ്ങൾ, ലൈഫ് ജാക്കറ്റുകൾ എന്നിവ ഉറപ്പാക്കുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ മറക്കാതെ ചോദിക്കണം.')],
 'സുരക്ഷിത യാത്രയ്ക്ക്\nഇവ ചോദിച്ചറിയൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ബോട്ടിന്റെ പുതിയ വീഡിയോ, വാട്സാപ്പ് വിവരങ്ങൾ, ലൈഫ് ജാക്കറ്റുകൾ എന്നിവ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. സംശയങ്ങൾക്ക് ചെക്ക്\u200cലിസ്റ്റ് ഡൗൺലോഡ് ചെയ്യൂ.',
 cap_en='Check recent video, written terms on WhatsApp, and life jackets before booking. Ask for our checklist.',
 cap_mg='Boatinte recent video, WhatsApp details, life jackets ellam undennu urappaakkuka.')

