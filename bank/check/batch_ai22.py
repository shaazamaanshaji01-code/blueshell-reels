# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckt085', 'online_booker', 'B', 'jetty', '3 കാര്യം:\nചോദിക്കാൻ മറക്കരുത്!', [('A', 'wide', 'അജ്മലേ, ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, ഫോട്ടോ മാത്രം പോരേ?'), ('A', 'A', 'പോരാ, പുതിയ വീഡിയോയും ഉൾപ്പെടുന്ന കാര്യങ്ങളും വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'wide', 'റീഫണ്ട് നിയമങ്ങളും മുൻകൂട്ടി ചോദിക്കണം.')],
 'വ്യക്തമായി ചോദിക്കൂ\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ബോട്ട് ബുക്കിംഗിന് മുൻപ് കാര്യങ്ങൾ കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കണം. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Ask all details clearly before booking an Alappuzha boat. Get food, timings, and rules confirmed on WhatsApp. Do you have any questions?',
 cap_mg='Alappuzha boat bookingin munpe kaaryangal krithyamaayi chodhichu manassilaakkanam. Ella vivarangalum WhatsAppil ezhuthi vaangunnath nallathaanu. Ningalute samsayangal enthokkeyaanu?')

duo('ckd086', 'first_booking', 'B', 'home', 'ആദ്യ യാത്രയ്ക്ക്\nഇത് സൂക്ഷിക്കുക!', [('A', 'wide', 'അരുണേ, ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ പേടിയാണോ?'), ('V', 'V', 'സ്നേഹേ, എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'ബോട്ടിന്റെ പേരും പുതിയ വീഡിയോയും കാണാൻ ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ഉറപ്പുവരുത്തിയാൽ സമാധാനമായി പോകാം.')],
 'യാത്ര പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുന്നവർക്ക് ഈ വിവരങ്ങൾ ഉപകരിക്കും. ബോട്ടിന്റെ പേരും പുതിയ വീഡിയോയും ഉറപ്പാക്കാൻ മറക്കരുത്. ആദ്യമായി പോകുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Helpful tips for first-time boat bookers. Make sure to get recent boat videos and details on WhatsApp. Send this to a friend planning their first trip!',
 cap_mg='Aadhyamaayi boat book cheyyunnavarkku ee vivarangal upakarikkum. Boattinte perum puthiya videoyum urappaakkaan marakkaruth. Aadhyamaayi pokunna koottukaaranu ithu ayachu kodukkoo.')

duo('ckd087', 'burned_before', 'A', 'veranda', 'മുമ്പ് പറ്റിയ പണി\nഇനി വേണ്ട!', [('A', 'wide', 'ബാലാ, കഴിഞ്ഞ തവണ പറഞ്ഞ കാര്യങ്ങൾ ബോട്ടിൽ കിട്ടിയില്ല.'), ('V', 'V', 'ശാന്തേ, ഇനി എന്ത് ചെയ്യും?'), ('A', 'A', 'ഭക്ഷണവും സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കണം.'), ('V', 'wide', 'രേഖാമൂലം ഉണ്ടായാൽ പ്രശ്നം വരില്ല.')],
 'കാര്യങ്ങൾ എഴുതി വാങ്ങൂ\nസമാധാനമായി പോകൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ബോട്ട് ബുക്കിംഗിൽ പറഞ്ഞ കാര്യങ്ങൾ കിട്ടാതെ പോകാതിരിക്കാൻ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. സമയവും ഭക്ഷണക്രമവും മുൻകൂട്ടി ഉറപ്പാക്കുക. മുൻപ് ഇത്തരം അനുഭവം ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='To avoid miscommunication during boat bookings, get all inclusions in writing on WhatsApp. Confirm food options and timings early. Have you faced this before?',
 cap_mg='Boat bookingil paranja kaaryangal kittaathe pokaathirikkaan WhatsAppil ezhuthi vaanguka. Samayavum bhakshanakkramavum munkootti urappaakkuka. Munp itharam anubhavam undaayittundo?')

duo('ckd088', 'big_group_booking', 'A', 'balcony', 'ആളുകൾ കൂടിയാൽ\nനിയമം അറിയാമോ?', [('A', 'wide', 'വിവേക്, ഗ്രൂപ്പിൽ കൂടുതൽ ആളുകൾ വന്നാൽ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'അമ്മൂ, അധിക ആളുകൾക്ക് അനുവാദമുണ്ടോ?'), ('A', 'A', 'അധിക ആളുകളുടെ നിബന്ധന മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'മുറികളും ആളുകളുടെ എണ്ണവും വ്യക്തമാക്കുക.')],
 'ആളുകളുടെ എണ്ണം\nമുൻകൂട്ടി പറയൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പായി യാത്ര ചെയ്യുമ്പോൾ അധിക ആളുകളുടെ നിയമങ്ങൾ ചോദിക്കണം. കിടപ്പുമുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും ഉറപ്പാക്കുക. ഗ്രൂപ്പ് യാത്രകൾ പ്ലാൻ ചെയ്യാറുണ്ടോ?',
 cap_en='When traveling in a large group, check extra-person policies in advance. Confirm the maximum guest count and available bedrooms. Are you planning a group trip?',
 cap_mg='Valiya groupaayi yaathra cheyyumbol adhika aalukalute niyamangal chodhikkanam. Kidappumurikallute ennavum athithikalute paridhiyum urappaakkuka. Group yaathrakal plan cheyyaarundo?')

duo('ckd089', 'far_away_booker', 'A', 'office', 'നാട്ടില്ലാത്തവർ\nഇത് ശ്രദ്ധിക്കൂ!', [('A', 'wide', 'രാഹുലേ, ദൂരെ നിന്ന് ബുക്ക് ചെയ്യുമ്പോൾ ബോട്ട് എങ്ങനെ കാണും?'), ('V', 'V', 'നേഹേ, ഫോട്ടോ മാത്രം പോരേ?'), ('A', 'A', 'ബോട്ടിന്റെ നിലവിലെ വീഡിയോ അയച്ചു തരാൻ പറയണം.'), ('V', 'wide', 'കൃത്യമായ ബോർഡിംഗ് പോയിന്റും വാങ്ങണം.')],
 'ദൂരെ നിന്നാണെങ്കിലും\nസമാധാനമായി ബുക്ക് ചെയ്യാം', topics.CTAS['check'][0], theme='crm',
 cap_ml='നാട്ടിൽ ഇല്ലാതെ ദൂരെ നിന്ന് ബുക്ക് ചെയ്യുമ്പോൾ യഥാർത്ഥ വീഡിയോ കാണാൻ ആവശ്യപ്പെടുക. ബോർഡിംഗ് സ്ഥലവും വ്യക്തമായി മനസ്സിലാക്കുക. ദൂരെ നിന്നാണോ ബുക്കിംഗ് ചെയ്യാറുള്ളത്?',
 cap_en='When booking from afar, ask for current video footage of the boat. Always confirm the exact boarding point before traveling. Do you usually book from another city?',
 cap_mg='Naattil illaathe doore ninnu book cheyyumbol yathaartha video kaanaan aavasyappaduka. Boarding sthalavum krithyamaayi manassilaakkuka. Doore ninnaano booking cheyyaarullath?')

duo('ckd090', 'online_booker', 'A', 'canal', 'മഴ വന്നാൽ\nപണം കിട്ടുമോ?', [('A', 'wide', 'സുനിലേ, മോശം കാലാവസ്ഥ വന്നാൽ യാത്ര മാറ്റാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, പണം തിരികെ തരുമോ?'), ('A', 'A', 'ക്യാൻസലേഷൻ നിയമങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'wide', 'എല്ലാ നിബന്ധനകളും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'ക്യാൻസലേഷൻ നിബന്ധനകൾ\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='മോശം കാലാവസ്ഥ കാരണം യാത്ര തടസ്സപ്പെട്ടാൽ ഉള്ള ക്യാൻസലേഷൻ നയം മുൻകൂട്ടി ചോദിക്കുക. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ രേഖപ്പെടുത്തുക. കാലാവസ്ഥയെക്കുറിച്ച് ചിന്തിക്കാറുണ്ടോ?',
 cap_en='Ask about the cancellation policy in case bad weather disrupts your trip. Ensure all conditions are documented via WhatsApp message. Do you consider weather rules when booking?',
 cap_mg='Mosham kaalaavastha kaaranam yaathra thadassappettaal ulla cancellation nayam munkootti chodhikkuka. Ella kaaryangalum WhatsAppil rekhappaduthuka. Kaalaavasthayeppkurichu chinthikkaarundo?')

duo('ckd091', 'burned_before', 'A', 'houseboat', 'ബോർഡിംഗ് സ്ഥലത്ത്\nആരെ വിളിക്കും?', [('A', 'wide', 'ബൈജൂ, ബോർഡിംഗ് സ്ഥലത്ത് എത്തുമ്പോൾ ആരെ ബന്ധപ്പെടണം?'), ('V', 'V', 'ലക്ഷ്മീ, മുൻകൂട്ടി ചോദിക്കണോ?'), ('A', 'A', 'യാത്ര ദിവസത്തെ കോൺടാക്റ്റ് വ്യക്തിയുടെ നമ്പർ വാങ്ങണം.'), ('V', 'wide', 'കൃത്യമായ ലൊക്കേഷനും വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'കോൺടാക്റ്റ് നമ്പർ\nകയ്യിൽ കരുതൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='യാത്ര ദിവസം ബോർഡിംഗ് പോയിന്റിൽ എത്തുമ്പോൾ ബന്ധപ്പെടേണ്ട വ്യക്തിയുടെ വിവരങ്ങൾ വാങ്ങുക. കൃത്യമായ ലൊക്കേഷനും വാട്സാപ്പിൽ വാങ്ങാൻ മറക്കരുത്. ഇത്തരം വിവരങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en='Get the contact details of the person in charge at the boarding point on the day of travel. Always ask for the exact location on WhatsApp. Do you collect contact details beforehand?',
 cap_mg='Yaathra divasam boarding pointil ethumbol bandhappadenda vyakthiyute vivarangal vaanguka. Krithyamaayi locationum WhatsAppil vaangaan marakkaruth. Itharam vivarangal chodhikkaarundo?')

