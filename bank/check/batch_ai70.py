# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd318', 'first_booking', 'B', 'home', 'ഹൗസ്ബോട്ട് രാത്രിയിൽ മുഴുവൻ ഓടുമോ?\nഇതാണ് യഥാർത്ഥ നിയമം', [('A', 'wide', 'അരുണേ, രാത്രി മുഴുവൻ കായലിലൂടെ ഹൗസ്ബോട്ട് ഓടിക്കണം എന്നാണ് എന്റെ ആഗ്രഹം.'), ('V', 'V', 'സ്നേഹേ, അത് നടക്കില്ല, വൈകുന്നേരം ആകുമ്പോൾ ബോട്ട് ഒരിടത്ത് പാർക്ക് ചെയ്യണം.'), ('A', 'A', 'അതെന്താ? രാത്രി യാത്ര ചെയ്യുന്നതല്ലേ കൂടുതൽ രസം?'), ('V', 'wide', 'മീൻപിടുത്തക്കാർ കായലിൽ വല വിരിക്കുന്നതുകൊണ്ട് രാത്രി യാത്ര പാടില്ലെന്നാണ് നിയമം.'), ('V', 'V', 'ബോട്ട് എവിടെയാണ് പാർക്ക് ചെയ്യുന്നതെന്ന് ഓപ്പറേറ്ററോട് മുൻപേ ചോദിക്കണം.'), ('A', 'wide', 'അപ്പൊ ക്രൂയിസ് സമയം എത്രയാണെന്ന് ഞാൻ ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'രാത്രി യാത്ര ഉണ്ടാകില്ല\nസമയം ചോദിക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='അലപ്പുഴയിലെ ഹൗസ്ബോട്ടുകൾ രാത്രിയിൽ കായലിൽ പാർക്ക് ചെയ്യുകയാണ് പതിവ്. ക്രൂയിസ് സമയം എത്രയാണെന്ന് മുൻപേ ചോദിച്ചു മനസ്സിലാക്കൂ. ഈ വിവരം അറിയാമായിരുന്നോ?',
 cap_en='Houseboats in Alleppey stay anchored at night due to fishing rules. Ask for the exact cruising start and end times before you book. Did you know this?',
 cap_mg='Alleppey boat house rathri odilla. Cruise samayam mumbbe chodichu manassilaakkuka. Ithu ningalkku puthiya arivaano?')

duo('ckd320', 'burned_before', 'A', 'balcony', 'മഴ പെയ്താൽ പണം പോകുമോ?\nബുക്കിംഗ് നിയമം അറിയുക', [('A', 'wide', 'വിവേക്, യാത്ര ദിവസം കനത്ത മഴ പെയ്താൽ ബുക്കിംഗ് ക്യാൻസൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, ഓരോ ബോട്ടിനും വ്യത്യസ്തമായ ക്യാൻസലേഷൻ നിയമങ്ങളാണുള്ളത്.'), ('A', 'A', 'മഴ വന്നാൽ പണം തിരികെ കിട്ടില്ലേ? അത് വലിയ നഷ്ടമല്ലേ?'), ('V', 'wide', 'അതുകൊണ്ട് അഡ്വാൻസ് നൽകുന്നതിന് മുൻപ് റീഫണ്ട് നിയമം ചോദിക്കണം.'), ('V', 'V', 'മോശം കാലാവസ്ഥ വന്നാൽ എന്ത് ചെയ്യുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.'), ('A', 'wide', 'ശരിയാണ്, ഇത്തരം കാര്യങ്ങൾ നേരത്തെ അറിഞ്ഞു വെക്കുന്നത് നല്ലതാണ്.')],
 'റീഫണ്ട് നിയമം\nമുൻപേ ചോദിക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ മഴയും കാലാവസ്ഥയും പരിഗണിക്കണം. ക്യാൻസലേഷൻ നിയമങ്ങൾ ബുക്കിംഗിന് മുൻപ് തന്നെ ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങളുടെ അനുഭവം എന്താണ്?',
 cap_en='Weather can affect your houseboat trip. Check the cancellation and refund rules in writing before paying the advance. Have you faced this issue?',
 cap_mg='Mazha vannaal boat booking cancel cheyyaamo? Refund rules mumbbe chodichu manassilaakkuka. Ningalkku ingane sambhavichittundo?')

duo('ckd321', 'big_group_booking', 'B', 'weddinghall', 'നിങ്ങളുടെ മാത്രം ബോട്ട് ആണോ?\nഇങ്ങനെ ചോദിച്ചു ഉറപ്പിക്കൂ', [('A', 'wide', 'ശരത്, ഞങ്ങൾ ഒരു ഗ്രൂപ്പ് ആയിട്ടാണ് പോകുന്നത്. ബോട്ട് ഞങ്ങൾക്ക് മാത്രമായി കിട്ടുമോ?'), ('V', 'V', 'കാവ്യേ, അത് പ്രൈവറ്റ് ബോട്ട് ആണോ അതോ ഷെയർഡ് ബോട്ട് ആണോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ഷെയർഡ് ബോട്ട് എന്ന് പറഞ്ഞാൽ വേറെ ആളുകളും കൂടെ ഉണ്ടാകുമോ?'), ('V', 'wide', 'അതെ, അതുകൊണ്ട് ബോട്ട് മുഴുവനായി നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമാണോ എന്ന് ഉറപ്പിക്കണം.'), ('V', 'V', 'ബെഡ്റൂമുകളുടെ എണ്ണവും പരമാവധി ആളുകളുടെ എണ്ണവും വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ ആ കാര്യങ്ങൾ ചോദിച്ചു മെസേജ് അയക്കാം.')],
 'പ്രൈവറ്റ് ബോട്ട്\nഎന്ന് ഉറപ്പിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ ബോട്ട് പ്രൈവറ്റ് ആണെന്ന് ഉറപ്പിക്കേണ്ടത് പ്രധാനമാണ്. ബെഡ്റൂമുകളുടെ എണ്ണവും ലിമിറ്റും മുൻപേ ചോദിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ചെക്ക് ലിസ്റ്റ് നോക്കൂ.',
 cap_en='Traveling in a group? Confirm if the houseboat is private or shared before booking. Always get the guest limit in writing. Send this to your gang!',
 cap_mg='Group yathrayil boat private aano ennu urappikkuka. Shared boat aano ennu mumbbe chodikkaam. Ithu ningal chodikkaarundo?')

duo('ckd322', 'far_away_booker', 'A', 'railway', 'അഡ്വാൻസ് കൊടുത്താൽ രസീത് വേണോ?\nബുക്കിംഗിൽ പറ്റിക്കപ്പെടാതിരിക്കാൻ', [('A', 'wide', 'ദിനേശേ, ഞാൻ ദൂരെ നിന്നാണ് ബുക്ക് ചെയ്യുന്നത്. അഡ്വാൻസ് അയച്ചാൽ എങ്ങനെ വിശ്വസിക്കും?'), ('V', 'V', 'ഷീബേ, പണം അയച്ചാലുടൻ അതിന്റെ ഔദ്യോഗിക രസീത് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'ആർക്കാണ് പണം അയക്കേണ്ടത്? ആരുടെ പേരിൽ അയക്കണം?'), ('V', 'wide', 'ആർക്കാണ് പണം അയക്കുന്നതെന്നും ആരെയാണ് വിളിക്കേണ്ടതെന്നും മുൻപേ ചോദിക്കണം.'), ('V', 'V', 'യാത്ര ദിവസത്തെ ബോർഡിംഗ് പോയിന്റും ലൊക്കേഷനും വാട്സാപ്പിൽ വാങ്ങൂ.'), ('A', 'wide', 'ശരി, പണം അയക്കുന്നതിന് മുൻപ് ഈ വിവരങ്ങൾ എല്ലാം ചോദിക്കാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ദൂരെ ഇരുന്ന് ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുന്നവർ രസീതും ലൊക്കേഷനും ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. സുരക്ഷിതമായ യാത്രയ്ക്ക് ഇത് അത്യാവശ്യമാണ്. ഗൾഫിലുള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Booking from afar? Always ask for a payment receipt and the exact boarding location on WhatsApp. Send this to your brother in the Gulf!',
 cap_mg='Doore ninnu boat book cheyyumpol payment receipt chodikkaan marakkalle. Boarding point mumbbe chodikkuka. Gulf-ilulla suhruthinu ithu ayakkuka.')

duo('ckd323', 'night_halt_first_timer', 'A', 'jetty', 'ബോട്ട് പാർക്ക് ചെയ്താൽ എന്ത് ചെയ്യും?\nവൈകുന്നേരം ബോറടിക്കാതെ ഇരിക്കാൻ', [('A', 'wide', 'അജ്മലേ, വൈകുന്നേരം ഹൗസ്ബോട്ട് പാർക്ക് ചെയ്താൽ പിന്നെ പുറത്തിറങ്ങാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ട് നിർത്തി കഴിഞ്ഞാൽ പിന്നെ കായലിൽ വലിയ കാര്യങ്ങൾ ഒന്നും ചെയ്യാനില്ല.'), ('A', 'A', 'അപ്പൊ രാത്രി ഫുൾ ബോറടിക്കില്ലേ? വേറെ എന്തെങ്കിലും പരിപാടികൾ ഉണ്ടോ?'), ('V', 'wide', 'ഗ്രാമങ്ങളിലൂടെയുള്ള നടത്തമോ ചെറിയ ബോട്ട് യാത്രയോ ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'മ്യൂസിക് അല്ലെങ്കിൽ ഗെയിംസ് പോലെ എന്തൊക്കെ സൗകര്യങ്ങൾ ഉണ്ടെന്ന് മുൻപേ അറിയണം.'), ('A', 'wide', 'എങ്കിൽ വൈകുന്നേരത്തെ പ്ലാൻ കൂടി ഞാൻ ഓപ്പറേറ്ററോട് ചോദിക്കട്ടെ.')],
 'വൈകുന്നേരത്തെ പ്ലാൻ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് വൈകുന്നേരം പാർക്ക് ചെയ്ത ശേഷം ബോറടിക്കാതിരിക്കാൻ ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കാം. വില്ലേജ് വാക്ക് പോലുള്ള സൗകര്യങ്ങൾ ഉണ്ടോ എന്ന് ചോദിക്കൂ. നിങ്ങളുടെ പ്ലാൻ എന്താണ്?',
 cap_en='Plan your evening after the houseboat anchors. Ask if village walks or small boat rides can be arranged. What do you do on a boat at night?',
 cap_mg='Boat rathri nirthi kazhinjaal village walk undo ennu mumbbe chodikkuka. Evening entertainment enthu undennu chodikkaam. Ithu upakaarappetto?')

