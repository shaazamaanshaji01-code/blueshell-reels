# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd332', 'college_friends', 'B', 'balcony', 'ഒരു ബോട്ടിൽ പരമാവധി എത്ര പേർക്ക്\nകയറാം?', [('A', 'wide', 'വിവേക്, ഞങ്ങളുടെ കോളജ് ഗ്രൂപ്പിലെ എല്ലാവർക്കും ഒരൊറ്റ ബോട്ടിൽ യാത്ര ചെയ്യാനാകുമോ?'), ('V', 'V', 'അമ്മൂ, ഓരോ ബോട്ടിന്റെയും ശേഷിയും ഗസ്റ്റ് പരിധിയും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'ആളെണ്ണം കൂടിയാൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'അങ്ങനെയെങ്കിൽ രണ്ട് ബോട്ട് വേണമോ എന്ന് മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'V', 'കയറാവുന്ന ആളുകളുടെ എണ്ണം വാട്ട്സാപ്പിൽ കൃത്യമായി വാങ്ങിവെക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ അത് ചോദിച്ച് എഴുതി വാങ്ങാം.')],
 'ഗസ്റ്റ് പരിധി മുൻകൂട്ടി\nഎഴുതി വാങ്ങാം', topics.CTAS['group'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ എത്ര പേർക്ക് കയറാമെന്ന സംശയമുണ്ടോ? ഓരോ ബോട്ടിന്റെയും ആളുകളുടെ പരിധി വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ ഗ്രൂപ്പ് സൈസ് എത്രയാണ്?',
 cap_en='Wondering how many people can join a houseboat trip in Alleppey? Guest limits vary by boat. How big is your group?',
 cap_mg='Houseboat-il ethra perku kayaraam ennulla samsayam undo? Oroniudeyum guest limit vyathyasam aayirikkum. Ningalude group size ethrayaanu?')

duo('grd333', 'office_friends', 'A', 'veranda', 'ഹൗസ്ബോട്ടിൽ രാത്രി പാട്ട് വെക്കാൻ\nനിയമമുണ്ടോ?', [('A', 'wide', 'ബാലാ, ഓഫീസ് ട്രിപ്പിൽ ഹൗസ്ബോട്ടിൽ രാത്രി പാട്ട് വെക്കാൻ അനുവദിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, രാത്രിയിലെ സംഗീതത്തിനും ശബ്ദത്തിനും ബോട്ടുകളിൽ കൃത്യമായ നിയമങ്ങളുണ്ട്.'), ('A', 'A', 'നിയമങ്ങൾ എല്ലാവർക്കും ഒരുപോലെയാണോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും സ്ഥലത്തിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമായിരിക്കാം.'), ('V', 'V', 'മ്യൂസിക് റൂൾസ് എന്താണെന്ന് ബുക്കിങ്ങിന് മുൻപ് വാട്ട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'എന്നാൽ അതുകൂടി ചോദിച്ച് കൺഫേം ചെയ്യാം.')],
 'മ്യൂസിക് റൂൾസ് കൃത്യമായി\nചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ രാത്രി പാട്ട് വെക്കാൻ സാധിക്കുമോ? സ്ഥലത്തിനും ബോട്ടിനും അനുസരിച്ച് റൂളുകൾ മാറാം. നിങ്ങളുടെ അനുഭവങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Can you play music at night on an Alleppey houseboat? Night sound rules depend on the location and boat. What has been your experience?',
 cap_mg='Houseboat yaathrayil raathri paattu vekkaan saadhikkumo? Boat-inum sthalathinum anusarichu rules maaraam. Ningalude anubhavangal enthokkeyaanu?')

duo('grd335', 'girls_trip', 'A', 'hotellobby', 'വലിയ ഗ്രൂപ്പ് പോകുമ്പോൾ റൂമുകൾ\nഎങ്ങനെ ക്രമീകരിക്കും?', [('A', 'wide', 'ജെയ്സൺ, ഗേൾസ് ഗ്രൂപ്പ് യാത്രയിൽ റൂമുകൾ എങ്ങനെ ക്രമീകരിക്കണം?'), ('V', 'V', 'നീതൂ, ഓവർനൈറ്റ് യാത്രയ്ക്ക് എത്ര ബെഡ്\u200cറൂമുകൾ ഉണ്ടെന്ന് ആദ്യം പരിശോധിക്കണം.'), ('A', 'A', 'എല്ലാവർക്കും റൂം തികയുമോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'ഓരോ ബെഡ്\u200cറൂമിന്റെയും ശേഷി ബോട്ട് ഓപ്പറേറ്ററോട് നേരിട്ട് ചോദിക്കണം.'), ('V', 'V', 'റൂമുകളുടെ വിവരങ്ങൾ വാട്ട്സാപ്പിൽ വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'എന്നാൽ ബോട്ട് ഓപ്പറേറ്ററോട് ഞാൻ ഇത് ചോദിക്കാം.')],
 'ബെഡ്\u200cറൂം ശേഷി വ്യക്തമായി\nവാട്ട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ ബെഡ്\u200cറൂമുകൾ എങ്ങനെ തിരഞ്ഞെടുക്കും? ഓവർനൈറ്റ് യാത്രയ്ക്കുള്ള റൂം വിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക. നിങ്ങളുടെ അടുത്ത ട്രിപ്പ് എപ്പോഴാണ്?',
 cap_en='How to plan bedrooms for a group trip on an Alleppey houseboat? Check bedroom availability and setup early. When is your next trip?',
 cap_mg='Group trip-il bedrooms engane thiranjedukkum? Overnight yaathraykkeulla room vivarangal munkootti chodikkuka. Ningalude adutha trip eppozhaanu?')

duo('grd336', 'bachelor_trip', 'B', 'houseboat', 'ബാച്ചിലർ ഗ്രൂപ്പിന് ബോട്ട് റൂൾസ്\nഎങ്ങനെ അറിയാം?', [('A', 'wide', 'ബൈജൂ, ബാച്ചിലർ ട്രിപ്പിൽ ബോട്ടിന്റെ റൂൾസ് എങ്ങനെയാണ് അറിയുക?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ ബോട്ടിനും ഓരോ ദിവസവും വ്യത്യസ്ത റൂളുകൾ ആയിരിക്കാം.'), ('A', 'A', 'അത് എവിടെ നിന്ന് അറിയാൻ സാധിക്കും?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ബോട്ട് ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കണം.'), ('V', 'V', 'വാട്ട്സാപ്പിൽ റൂൾസ് എഴുതി വാങ്ങുന്നത് യാത്ര സുഗമമാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ ഞാനത് വാട്ട്സാപ്പിൽ വാങ്ങി വെക്കാം.')],
 'റൂളുകൾ വാട്ട്സാപ്പിൽ\nഎഴുതി വാങ്ങിവെക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ബാച്ചിലർ ട്രിപ്പിന് പോകുമ്പോൾ ബോട്ടിന്റെ നിബന്ധനകൾ എങ്ങനെ മനസ്സിലാക്കാം? ബുക്കിങ്ങിന് മുൻപ് വാട്ട്സാപ്പിൽ നിബന്ധനകൾ വാങ്ങുക. ഇതുവരെ നേരിട്ട സംശയങ്ങൾ എന്താണ്?',
 cap_en='Planning a bachelor trip to Alleppey backwaters? Learn how to confirm boat terms over WhatsApp. What queries do you have?',
 cap_mg='Bachelor trip-inu pogumbol boat rules engane manassilaakkaam? Booking-nu munpu WhatsApp-il ezhuthi vaanguka. Ningalkku enthenkilum samsayam undo?')

duo('grt337', 'college_friends', 'B', 'canal', '3 കാര്യം: ഗ്രൂപ്പ് ബുക്കിങ്ങിൽ\nഅറിയേണ്ടത്', [('A', 'wide', 'സുനിലേ, കോളേജ് ഫ്രണ്ട്സുമായി പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'പ്രിയേ, ഒന്നാമതായി ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാമെന്ന് ചോദിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രാത്രിയിലെ മ്യൂസിക് റൂൾസ് എന്തൊക്കെയാണെന്ന് വ്യക്തമായി മനസ്സിലാക്കുക.'), ('V', 'V', 'മൂന്നാമതായി ആളെണ്ണം മാറിയാൽ ഉള്ള വ്യവസ്ഥകൾ വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഞാൻ വാട്ട്സാപ്പിൽ ചോദിക്കാം.')],
 'ഗ്രൂപ്പ് യാത്രയിലെ വിവരങ്ങൾ\nഎഴുതി വാങ്ങി സുരക്ഷിതമാക്കൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പായി ഹൗസ്ബോട്ട് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഈ കാര്യങ്ങൾ വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങി യാത്ര പ്ലാൻ ചെയ്യൂ. നിങ്ങളുടെ ട്രിപ്പ് ഡേറ്റ് എപ്പോഴാണ്?',
 cap_en='3 essential tips for booking a group houseboat trip in Alleppey backwaters. Get all terms in writing on WhatsApp. What date are you planning?',
 cap_mg='Group-aayi houseboat trip plan cheyyumbol sradhikkenda 3 karyangal. Ee karyangal WhatsApp-il ezhuthi vaangi plan cheyyoo. Ningalude trip date eppozhaanu?')

