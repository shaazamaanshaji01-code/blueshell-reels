# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd269', 'first_booking', 'A', 'office', 'ബോട്ട് വീഡിയോ കണ്ടിട്ട് മാത്രം\nബുക്കിംഗ് ഉറപ്പിക്കൂ', [('A', 'wide', 'രാഹുലേ, ഈ ഫോട്ടോയിലുള്ള അതേ ബോട്ട് തന്നെ കിട്ടുമെന്ന് എന്താണ് ഉറപ്പ്?'), ('V', 'V', 'നേഹേ, ഫോട്ടോ മാത്രം കണ്ടാൽ പോരാ, ബോട്ടിന്റെ പേരും പുതിയ വീഡിയോയും ചോദിക്കണം.'), ('A', 'A', 'പഴയ വീഡിയോ ആണെങ്കിലോ? എനിക്ക് ഇപ്പോഴത്തെ അവസ്ഥ അറിയണം.'), ('V', 'wide', 'ബോട്ടിന്റെ അകവും ബാത്റൂമും വ്യക്തമാകുന്ന പുതിയ വീഡിയോ തരാൻ പറയൂ.'), ('V', 'V', 'വീഡിയോ കണ്ട ശേഷം മാത്രം അഡ്വാൻസ് പണം അയച്ചാൽ മതി.'), ('A', 'wide', 'ശരിയാണ്, കാണുന്ന പോലെയല്ലെങ്കിൽ അപ്പോൾ തന്നെ പറയാമല്ലോ.')],
 'പുതിയ വീഡിയോ കണ്ട്\nമാത്രം ബുക്ക് ചെയ്യൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോകൾ മാത്രം വിശ്വസിക്കരുത്. ബോട്ടിന്റെ പേരും ഇപ്പോഴത്തെ വീഡിയോയും ചോദിച്ചു വാങ്ങൂ. വൃത്തിയും സൗകര്യങ്ങളും ഉറപ്പാക്കിയ ശേഷം മാത്രം പണം നൽകൂ.',
 cap_en="Don't rely only on photos for houseboat booking. Ask for a recent video of the boat and the bathroom. Have you ever faced issues with boat quality?",
 cap_mg='Boat photo pole thanne aano? Recent video chodikkuka. Photo kandu maathram advance kodukkallu.')

duo('ckd270', 'far_away_booker', 'B', 'balcony', 'മഴ പെയ്താൽ ബുക്കിംഗ് മാറുമോ?\nറീഫണ്ട് നിയമം ചോദിക്കണം', [('A', 'wide', 'വിവേക്, യാത്ര ദിവസം മഴ വന്നാൽ ബുക്കിംഗ് ക്യാൻസൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, ഓരോ ബോട്ടിനും ഓരോ റീഫണ്ട് നിയമങ്ങളായിരിക്കും ഉണ്ടാവുക.'), ('A', 'A', 'മഴ വന്നാൽ പണം തിരികെ കിട്ടില്ലേ? അത് മുൻപേ പറയണ്ടേ?'), ('V', 'wide', 'കാലാവസ്ഥ മോശമായാൽ റീഫണ്ട് കിട്ടുമോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'എഴുതി വാങ്ങിയാൽ പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാം.'), ('A', 'wide', 'അത് നല്ലതാണ്, പണം അയക്കുന്നതിന് മുൻപ് തന്നെ ചോദിക്കാം.')],
 'റീഫണ്ട് നിയമം\nവാട്സാപ്പിൽ വാങ്ങൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='മഴയോ മറ്റ് തടസ്സങ്ങളോ വന്നാൽ ബുക്കിംഗ് തുക തിരികെ കിട്ടുമോ എന്ന് നേരത്തെ അറിയണം. ക്യാൻസലേഷൻ നിയമങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ യാത്ര സുരക്ഷിതമാക്കൂ.',
 cap_en='Check the cancellation and refund rules before booking your houseboat. Always get these details in writing on WhatsApp. What is your biggest worry about rainy day trips?',
 cap_mg='Mazha vannaal cancellation rule enthaanu? Booking-nu munpu WhatsApp-il ithu chodിച്ചു വാങ്ങണം.')

duo('ckd271', 'burned_before', 'A', 'office', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ കിട്ടും?\nലിസ്റ്റ് വാട്സാപ്പിൽ വാങ്ങൂ', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ടിൽ ഭക്ഷണം ഉൾപ്പെടുമോ? വേറെ എന്തെങ്കിലും നൽകേണ്ടി വരുമോ?'), ('V', 'V', 'നേഹേ, ഭക്ഷണം, എസി സമയം, ക്രൂയിസ് സമയം എന്നിവ കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'എല്ലാം പാക്കേജിൽ ഉണ്ടെന്ന് പറഞ്ഞാൽ മതിയോ?'), ('V', 'wide', 'പോരാ, എന്തൊക്കെ അധികമായി വരുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'അല്ലെങ്കിൽ ബോർഡിംഗിന് ശേഷം സർപ്രൈസുകൾ ഉണ്ടായേക്കാം.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ ഞാൻ മെസ്സേജ് അയച്ചു ചോദിക്കാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണം, എസി, ക്രൂയിസ് സമയം എന്നിവയെക്കുറിച്ച് വ്യക്തത വേണം. എല്ലാം വാട്സാപ്പിൽ ലിസ്റ്റ് ആയി ചോദിച്ചു വാങ്ങൂ. സർപ്രൈസുകൾ ഒഴിവാക്കി യാത്ര ആസ്വദിക്കൂ.',
 cap_en='Get all inclusion details like meals and cruise hours in writing on WhatsApp. Avoid last-minute surprises by asking clear questions. What all do you expect in a houseboat trip?',
 cap_mg="What's included ennathu WhatsApp-il vaangi vekkuka. Meals, AC hours, cruise hours okke munpe chodikkoo.")

duo('ckd272', 'big_group_booking', 'A', 'weddinghall', 'കൂടുതൽ ആളുകൾ ഉണ്ടോ?\nഈ കാര്യങ്ങൾ ചോദിക്കണം', [('A', 'wide', 'ശരത്, ഞങ്ങളുടെ ഗ്രൂപ്പിൽ കുറച്ച് ആളുകൾ അധികമുണ്ട്, കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'കാവ്യേ, ഓരോ ബോട്ടിനും അനുവദനീയമായ ആളുകളുടെ എണ്ണം വ്യത്യസ്തമാണ്.'), ('A', 'A', 'അധിക ആളുകൾക്ക് എക്സ്ട്രാ പേയ്മെന്റ് ഉണ്ടാവില്ലേ?'), ('V', 'wide', 'ഉണ്ടാകും, അധികം വരുന്നവർക്ക് ബെഡ് കിട്ടുമോ എന്നും ചോദിക്കണം.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും ബുക്കിംഗ് സമയത്ത് തന്നെ വാട്സാപ്പിൽ ഉറപ്പിക്കണം.'), ('A', 'wide', 'അതെ, അവസാനം ആരും ബുദ്ധിമുട്ടാൻ പാടില്ലല്ലോ.')],
 'ഈ വീഡിയോ അയക്കൂ\nയാത്ര പ്ലാൻ ചെയ്യുന്നവർക്ക്', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂട്ടമായി ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ ആളുകളുടെ എണ്ണം കൃത്യമായി പറയണം. അധികം വരുന്നവർക്കുള്ള സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ. ഈ വീഡിയോ യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Confirm the guest count and extra person rules before booking a houseboat. Get details about extra beds in writing. Send this to someone planning a group trip!',
 cap_mg='Group trip pokunnavar guest limit chodikkaam. Extra person rule munpe ariyanam. Ithu group trip plan cheyyunna koottukaarkku ayച്ചു kodukkoo.')

duo('ckt273', 'night_halt_first_timer', 'A', 'veranda', '3 കാര്യം: ഹൗസ്ബോട്ട്\nബുക്കിംഗിന് മുൻപ് അറിയാൻ', [('A', 'wide', 'ബാലാ, ആദ്യമായി ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുകയാണ്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, ഒന്ന്, ബോട്ടിന്റെ പേരും പുതിയ വീഡിയോയും ചോദിച്ചു വാങ്ങുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഭക്ഷണവും എസി സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'മൂന്ന്, അഡ്വാൻസ് നൽകിയാൽ ഉടൻ റിസീറ്റ് ചോദിക്കണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ചെയ്താൽ യാത്ര സമാധാനമായിരിക്കുമല്ലോ.')],
 'ഈ 3 കാര്യങ്ങൾ\nമറക്കാതെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗ് എളുപ്പമാക്കാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. വീഡിയോ, ഇൻക്ലൂഷൻസ്, റിസീറ്റ് എന്നിവ ഉറപ്പാക്കുക. നിങ്ങളുടെ ആദ്യ യാത്ര മനോഹരമാകട്ടെ.',
 cap_en='Follow these 3 tips for a smooth houseboat booking in Alleppey. Ask for a video, check inclusions, and get a receipt. Ready for your backwater trip?',
 cap_mg='3 kaaryam: Boat booking-nu munpu. Video, inclusions, receipt okke urappaakkuka. Alleppey trip-nu orungalle?')

