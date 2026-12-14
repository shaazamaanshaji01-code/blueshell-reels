# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd166', 'first_booking', 'A', 'houseboat', 'എസി രാത്രി മുഴുവൻ കിട്ടുമോ?\nബുക്കിംഗിന് മുൻപ് ചോദിക്കണം', [('A', 'wide', 'ബൈജൂ, ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എസി എപ്പോഴൊക്കെ പ്രവർത്തിക്കും എന്ന് വ്യക്തത വേണം.'), ('V', 'V', 'ലക്ഷ്മീ, രാത്രി മാത്രമാണോ അതോ പകലും എസി പ്രവർത്തിക്കുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിലും സമയക്രമം വ്യത്യാസമാണ്. വാട്സാപ്പിൽ വ്യക്തമായി ചോദിച്ചു മനസിലാക്കുക.'), ('V', 'wide', 'സമയവും സൗകര്യവും മുൻകൂട്ടി എഴുതി വാങ്ങി യാത്ര ഉറപ്പാക്കുക.')],
 'സമയം മുൻകൂട്ടി\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എസിയുടെ സമയക്രമം കൃത്യമായി ചോദിക്കണം. ആലപ്പുഴ യാത്രയിൽ ഓരോ ബോട്ടിലും എസി സമയം വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Ask about AC timings before booking an Alleppey houseboat. Timings vary by boat. What questions do you ask before booking?',
 cap_mg='Houseboat book cheyyunnathinu munpu AC timings urappakkenam. Alleppey yaathrayil oro boat-ilum ithu maaraam. Njangalodu chodikkan ullath enthaan?')

duo('ckd167', 'online_booker', 'A', 'balcony', 'ബുക്ക് ചെയ്യുന്ന ബോട്ട്\nനേരിൽ കാണാൻ എന്താണ് വഴി?', [('A', 'wide', 'വിവേക്, പഴയ ഫോട്ടോകൾ കണ്ട് മാത്രം ബോട്ട് തിരഞ്ഞെടുക്കരുത്.'), ('V', 'V', 'അമ്മൂ, അതിന് പകരം എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ബോട്ടിന്റെ പേരും ഇന്നത്തെ പുതിയ വീഡിയോയും അയക്കാൻ ആവശ്യപ്പെടുക.'), ('V', 'wide', 'നേരിട്ട് കാണുന്ന ഉറപ്പോടെ യാത്ര ആസ്വദിക്കാം.')],
 'പുതിയ വീഡിയോ\nവാങ്ങാൻ മറക്കരുത്', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗിൽ ഫോട്ടോകൾ മാത്രം കാണരുത്. ബോട്ടിന്റെ പേരും പുതിയ വീഡിയോയും ചോദിച്ചു വാങ്ങണം. നിങ്ങൾക്ക് ഇതുപോലത്തെ അനുഭവം ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en="Don't rely only on photos for Alleppey houseboat bookings. Always ask for recent videos and the boat name. Have you experienced this?",
 cap_mg='Alleppey houseboat booking-il veruthe photo maathram kaanan aruthu. Recent video chodikkaru undo?')

duo('ckd168', 'burned_before', 'B', 'home', 'അഡ്വാൻസ് അയക്കുന്നതിന് മുൻപ്\nഇത് ഓർക്കുക!', [('A', 'wide', 'അരുണേ, ബോട്ടിലേക്ക് മുൻകൂറായി പണം അയക്കുമ്പോൾ ശ്രദ്ധക്കുറവ് പാടില്ല.'), ('V', 'V', 'സ്നേഹേ, എങ്ങോട്ടാണ് പണം അയക്കേണ്ടത് എന്ന് ചോദിച്ചാൽ പോരെ?'), ('A', 'A', 'ആർക്കാണ് പണം നൽകുന്നത് എന്നതിനൊപ്പം കൃത്യമായ റിസീറ്റും ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ തെളിവ് ഉണ്ടെങ്കിൽ യാത്ര പൂർണ്ണമായി സമാധാനപരമാകും.')],
 'റിസീറ്റ് വാങ്ങി\nസുരക്ഷിതരാകൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ആലപ്പുഴ ബോട്ട് ഹൗസ് ബുക്ക് ചെയ്യുമ്പോൾ അഡ്വാൻസ് തുകയ്ക്ക് കൃത്യമായ റിസീറ്റ് വാങ്ങണം. സുരക്ഷിതമായ യാത്ര ഉറപ്പാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Always get a receipt after paying an advance for your Alleppey houseboat booking. This ensures peace of mind. What do you think?',
 cap_mg='Alleppey boat house advance nalkiyaal receipt chochchu vaanganam. Ningal receipt vaangaarundo?')

duo('ckd169', 'far_away_booker', 'B', 'office', 'ബോട്ടിങ് സമയം കുറഞ്ഞുപോയാൽ\nആര് ഉത്തരവാദിത്തം പറയും?', [('A', 'wide', 'രാഹുലേ, ചിലപ്പോൾ ക്രൂയിസിങ് സമയം പ്രതീക്ഷിച്ചതിലും കുറഞ്ഞു പോയേക്കാം.'), ('V', 'V', 'നേഹേ, അങ്ങനെയുള്ള തർക്കങ്ങൾ എങ്ങനെ ഒഴിവാക്കാം?'), ('A', 'A', 'കയറുന്ന സമയവും ഇറങ്ങുന്ന സമയവും വാട്സാപ്പിൽ മുൻകൂട്ടി വാങ്ങി വെക്കുക.'), ('V', 'wide', 'കൃത്യത ഉണ്ടെങ്കിൽ യാത്ര തടസ്സമില്ലാതെ നടക്കും.')],
 'സമയങ്ങൾ വാട്സാപ്പിൽ\nവാങ്ങി വെക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ബോട്ട് യാത്രയിൽ ചെക്ക് ഇൻ സമയവും ചെക്ക് ഔട്ട് സമയവും വാട്സാപ്പിൽ വാങ്ങണം. കൃത്യമായ സമയക്രമം തർക്കങ്ങൾ ഒഴിവാക്കും. നിങ്ങൾ മുൻകൂട്ടി സമയം വാങ്ങാറുണ്ടോ?',
 cap_en='Ensure cruising times for your Alleppey houseboat trip are documented on WhatsApp. Avoid any confusion later. Do you ask for timings in advance?',
 cap_mg='Alleppey boat house yaathrayil timings vaatsappil vaangi vekkuka. Ningal munpe timings chochchu vaangaarundo?')

duo('ckd170', 'first_booking', 'A', 'canal', 'യാത്രയിൽ എന്തൊക്കെ കിട്ടുമെന്ന്\nനേരത്തെ അറിയണ്ടേ?', [('A', 'wide', 'സുനിലേ, ഭക്ഷണം, എസി സമയം, യാത്ര സമയം എന്നിവയൊക്കെ മുൻകൂട്ടി ഉറപ്പാക്കണം.'), ('V', 'V', 'പ്രിയേ, വെറുതെ വാക്കാൽ പറഞ്ഞാൽ മതിയോ?'), ('A', 'A', 'അല്ല, ഇതെല്ലാം വാട്സാപ്പിൽ സന്ദേശമായി തന്നെ വാങ്ങി വെക്കണം.'), ('V', 'wide', 'വ്യക്തമായ വിവരങ്ങൾ ഉണ്ടെങ്കിൽ യാതൊരു ആശങ്കയും ഉണ്ടാകില്ല.')],
 'കാര്യങ്ങൾ വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണവും സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. വാക്കാലുള്ള വാഗ്ദാനങ്ങൾ മാത്രം വിശ്വസിക്കരുത്. നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='Get details about meals and hours in writing on WhatsApp for your Alleppey houseboat stay. Avoid simple verbal promises. What is your experience?',
 cap_mg='Alleppey houseboat trip-il ella kaaryangalum WhatsApp-il ezhuthi vaanguka. Ningal ithu cheyyaarundo?')

