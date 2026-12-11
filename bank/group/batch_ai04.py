# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd020', 'bachelor_trip', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാൻ പറ്റുമോ?', [('A', 'wide', 'ബൈജൂ, മച്ചാനെ, ബോട്ടിന്റെ മുകളിൽ വെച്ച് വലിയ ശബ്ദത്തിൽ പാട്ട് വെക്കാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ ബോട്ടിനും സമയം അനുസരിച്ച് പാട്ടിന്റെ നിയമങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'രാത്രിയിലെ നിയന്ത്രണങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'wide', 'ബുക്കിംഗിന് മുൻപ് ഇതെല്ലാം വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക.')],
 'പാട്ടിന്റെ നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടുകളിൽ പാട്ട് വെക്കുന്നതിന് പ്രത്യേക നിയമങ്ങളും സമയ നിയന്ത്രണങ്ങളും ഉണ്ടാകാം. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇതെല്ലാം ചോദിച്ച് മനസ്സിലാക്കുക. ഈ റീൽ നിങ്ങളുടെ ബാച്ചിലർ ഗ്രൂപ്പിലേക്ക് അയക്കൂ.',
 cap_en='Music rules and timing restrictions vary by boat. Check these details before finalizing your booking. Send this to your bachelor gang.',
 cap_mg='Houseboat-il paattu vekkunnathinu niyamangal undaakam. Booking-nu munpu ithokke chodichu manassilaakkuka. Ee reel ningalude bachelor group-ilekk ayakkoollo.')

duo('grd023', 'girls_trip', 'B', 'balcony', 'ഒരു ഹൗസ്ബോട്ടിൽ എത്ര പേർക്ക് കയറാം?', [('A', 'wide', 'വിവേക്, ഞങ്ങൾ ഗേൾസ് ട്രിപ്പാണ്, ഒരൊറ്റ ബോട്ടിൽ എത്ര പേർക്ക് കയറാൻ പറ്റും?'), ('V', 'V', 'അമ്മൂ, പകൽ യാത്രയ്ക്കും രാത്രി താമസത്തിനും ആളെണ്ണം വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും പരമാവധി ശേഷി എത്രയാണെന്ന് ചോദിക്കണം.'), ('V', 'wide', 'വിവരങ്ങൾ വ്യക്തമായി വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'ബോട്ടിന്റെ ശേഷി\nവ്യക്തമായി ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='പകൽ സമയത്തെ യാത്രയ്ക്കും രാത്രി താമസത്തിനും ബോട്ടുകൾക്ക് അനുവദിച്ചിട്ടുള്ള ആളുകളുടെ എണ്ണം വ്യത്യസ്തമാണ്. ഇത് മുൻകൂട്ടി ചോദിച്ച് അറിയുക. ഗേൾസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Guest limits for day cruises and overnight stays are different. Check the maximum capacity with the operator. Planning a girls trip?',
 cap_mg='Pakal yathraykkum raathri thaamasathinum aalukalude ennam vyathyasamaanu. Ith munkootti chodichu ariyuka. Girls trip plan cheyyunundo?')

duo('grd024', 'office_friends', 'A', 'veranda', 'ഗ്രൂപ്പ് യാത്രകളിൽ സമയം ഒരുപോലെയാണോ?', [('A', 'wide', 'ബാലാ, എല്ലാ ഹൗസ്ബോട്ടിലും ചെക്ക് ഇൻ സമയവും റൂട്ടും ഒരുപോലെയാണോ?'), ('V', 'V', 'ശാന്തേ, അല്ല, ചെക്കിൻ സമയവും റൂട്ടുകളും ബോട്ടുകൾക്ക് അനുസരിച്ച് മാറും.'), ('A', 'A', 'എത്ര സമയം യാത്ര ഉണ്ടാകുമെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്ട്സ്ആപ്പ് വഴി ഉറപ്പുവരുത്തുക.')],
 'സമയം വ്യക്തമായി\nചോദിച്ച് വാങ്ങൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടുകളുടെ യാത്ര സമയവും ചെക്കിൻ സമയവും റൂട്ടുകളും വ്യത്യാസപ്പെടാം. എല്ലാം മുൻകൂട്ടി വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങുന്നത് ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കും. ഈ റീൽ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന സഹപ്രവർത്തകന് അയക്കൂ.',
 cap_en='Cruising hours, check-in times, and routes vary by boat. Get all details confirmed on WhatsApp. Send this to a colleague planning a trip.',
 cap_mg='Houseboat-ukalude samayavum check-in samayavum maaraam. Ellam munkootti WhatsApp-il ezhuthi vanguka. Ee reel trip plan cheyyunna colleague-nu ayakkoollo.')

duo('grt025', 'big_gang', 'A', 'veranda', '3 കാര്യം: ഗ്രൂപ്പ് ബുക്കിംഗിൽ അറിയാൻ', [('A', 'wide', 'ബാലാ, വലിയ ഗ്രൂപ്പ് പോകുമ്പോൾ പ്രധാനമായി എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, ആദ്യം ബോട്ടിന്റെ ശേഷിയും ബെഡ്റൂം എണ്ണവും ചോദിക്കുക.'), ('A', 'A', 'പാട്ടിന്റെ നിയമങ്ങളും സമയം മാറ്റത്തിന്റെ വിവരങ്ങളും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്ട്സ്ആപ്പിൽ സന്ദേശമായി വാങ്ങി സൂക്ഷിക്കുക.')],
 'ഗ്രൂപ്പ് പ്ലാനിംഗ്\nകൃത്യമായി ചെയ്യാം', topics.CTAS['group'][0], theme='tip',
 cap_ml='വലിയ ഗ്രൂപ്പുകളുമായി ഹൗസ്ബോട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ടിന്റെ ശേഷി, റൂമുകൾ, സമയം എന്നിവ ചോദിക്കാൻ മറക്കരുത്. സന്ദേശങ്ങൾ വാട്ട്സ്ആപ്പിൽ സൂക്ഷിക്കുക. നിങ്ങളുടെ വലിയ ഗ്രൂപ്പ് ട്രിപ്പ് എന്ന് പ്ലാൻ ചെയ്യുന്നു?',
 cap_en='When planning a group trip, check capacity, room count, and timing rules. Always keep WhatsApp confirmations. When is your big group trip?',
 cap_mg='Valiya group trip plan cheyyumbol boat capacity, room ennam, timing ennivachodikkaan marakkaruth. WhatsApp messages sookshikkuka. Ningalude big group trip eppozhaanu?')

