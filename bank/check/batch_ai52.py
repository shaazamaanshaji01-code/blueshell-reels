# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd227', 'avoid_surprises', 'A', 'office', 'രാത്രിയിൽ ഹൗസ്ബോട്ട് ഓടുമോ?\nസത്യം ഇതാണ്!', [('A', 'wide', 'രാഹുലേ, ആലപ്പുഴയിൽ രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട് വെള്ളത്തിലൂടെ ഓടുമെന്നാണോ?'), ('V', 'V', 'നേഹേ, അല്ല, വൈകുന്നേരം ആകുമ്പോൾ ബോട്ട് ഒരിടത്ത് പാർക്ക് ചെയ്യണം എന്നാണ് നിയമം.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? രാത്രി കായൽ കാണാൻ പറ്റില്ലേ?'), ('V', 'wide', 'മീൻപിടുത്തക്കാർ രാത്രിയിൽ കായലിൽ വല വിരിക്കാറുണ്ട്, അതുകൊണ്ട് ബോട്ട് ഓടിക്കാൻ പാടില്ല.'), ('V', 'V', 'ഏകദേശം എത്ര മണിക്ക് യാത്ര തുടങ്ങുമെന്നും എവിടെ നിർത്തുമെന്നും മുൻപേ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, വൈകുന്നേരം ബോട്ട് നിർത്തിയാൽ പിന്നെ എന്ത് ചെയ്യുമെന്ന് കൂടി ചോദിക്കാം.')],
 'യാത്ര സമയം മുൻപേ\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ രാത്രി ബോട്ട് ഓടുമോ? വൈകുന്നേരം ബോട്ട് പാർക്ക് ചെയ്യുന്നതിനെക്കുറിച്ച് മുൻപേ ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Do houseboats cruise at night in Alleppey? Understand the timing rules before booking your trip. What are your doubts about the cruise?',
 cap_mg='Alleppey houseboat rathri odumo? Timing rules mumbbe chodichu manassilaakkoo. Ningalude doubts comment cheyyoo.')

duo('ckd230', 'burned_before', 'B', 'jetty', 'മഴ വന്നാൽ\nബുക്കിംഗ് തുക പോകുമോ?', [('A', 'wide', 'അജ്മലേ, യാത്ര ദിവസം മഴ പെയ്താൽ ബുക്കിംഗ് ക്യാൻസൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിനും ഓരോ ക്യാൻസലേഷൻ നിയമങ്ങൾ ആയിരിക്കും ഉണ്ടാവുക.'), ('A', 'A', 'പണം തിരികെ കിട്ടുമോ എന്ന് എങ്ങനെ അറിയാൻ പറ്റും?'), ('V', 'wide', 'അഡ്വാൻസ് നൽകുന്നതിന് മുൻപ് ക്യാൻസലേഷൻ റൂൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'മഴ കാരണം യാത്ര മുടങ്ങിയാൽ എന്ത് ചെയ്യുമെന്ന് നേരത്തെ ധാരണ വേണം.'), ('A', 'wide', 'ശരിയാണ്, ആ നിയമങ്ങൾ കൂടി അറിഞ്ഞിട്ട് അഡ്വാൻസ് അയക്കാം.')],
 'ക്യാൻസലേഷൻ റൂൾ\nമുൻപേ ചോദിക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ മഴ പെയ്താൽ ക്യാൻസലേഷൻ എങ്ങനെയായിരിക്കും? അഡ്വാൻസ് നൽകുന്നതിന് മുൻപ് നിയമങ്ങൾ ചോദിക്കുക. ഈ വിവരം കൂട്ടുകാർക്കും ഷെയർ ചെയ്യൂ.',
 cap_en='What happens if it rains on your houseboat trip day? Ask about the cancellation policy before paying the advance. Share this with friends.',
 cap_mg='Houseboat yathrayil mazha peythaal cancellation engine aayirikkum? Advance nalkunnathinu mumbbe rules chodikkuka. Share this with friends.')

duo('ckd231', 'big_group_booking', 'B', 'veranda', 'ഗ്രൂപ്പ് യാത്ര പോകുമ്പോൾ\nഇത് മറക്കരുത്!', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ പത്തു പേരുണ്ട്, ഒരു വലിയ ബോട്ട് ബുക്ക് ചെയ്യണം.'), ('V', 'V', 'ശാന്തേ, ബോട്ട് ഫുൾ ആയിട്ട് നിങ്ങൾക്ക് മാത്രമാണോ എന്ന് ആദ്യം ഉറപ്പിക്കണം.'), ('A', 'A', 'അതെന്താ? വേറെ ആളുകളും കൂടെ ഉണ്ടാകുമോ?'), ('V', 'wide', 'ചിലപ്പോൾ ഷെയർഡ് ബോട്ട് ആയിരിക്കും, അത് ബുക്കിംഗിന് മുൻപ് ചോദിക്കണം.'), ('V', 'V', 'എത്ര ബെഡ്റൂം ഉണ്ടെന്നും മാക്സിമം എത്ര പേർക്ക് കയറാമെന്നും എഴുതി വാങ്ങണം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, പ്രൈവറ്റ് ബോട്ട് തന്നെ ആണെന്ന് ഉറപ്പിക്കാം.')],
 'പ്രൈവറ്റ് ബോട്ട് ആണോ\nഎന്ന് ഉറപ്പിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അത് പ്രൈവറ്റ് ബോട്ട് തന്നെയാണെന്ന് ഉറപ്പുവരുത്തുക. ബെഡ്റൂമുകളുടെ എണ്ണം ചോദിക്കണം. നിങ്ങളുടെ ഗ്രൂപ്പിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning a group houseboat trip, ensure it is a private boat. Confirm the number of bedrooms in writing. Send this to your group.',
 cap_mg='Friends-umayi houseboat yathra plan cheyyumpol private boat aanennu urappu varuthuka. Bedrooms count chodikkanam. Send this to your group.')

duo('ckd232', 'online_booker', 'A', 'home', 'അഡ്വാൻസ് അയച്ചാൽ\nറിസീറ്റ് വേണോ?', [('A', 'wide', 'അരുണേ, ഞാൻ ഓൺലൈൻ വഴി അഡ്വാൻസ് അയച്ചു, ഇനി ബോർഡിംഗ് ദിവസം ചെന്നാൽ മതിയല്ലോ?'), ('V', 'V', 'സ്നേഹേ, പോരാ, പണം അയച്ചാൽ ഉടൻ തന്നെ അതിന്റെ റിസീറ്റ് ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'വാട്സാപ്പിലെ മെസ്സേജ് മാത്രം പോരെ തെളിവായിട്ട്?'), ('V', 'wide', 'കൃത്യമായ ഒരു റിസീറ്റ് കയ്യിലുണ്ടാകുന്നത് എപ്പോഴും സുരക്ഷിതമാണ്.'), ('V', 'V', 'ആർക്കാണ് പണം അയച്ചത് എന്നതും ബോട്ടിന്റെ പേരും അതിൽ ഉണ്ടെന്ന് നോക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഞാൻ ഇപ്പോൾ തന്നെ റിസീറ്റ് അയക്കാൻ പറയാം.')],
 'അഡ്വാൻസ് റിസീറ്റ്\nചോദിച്ചു വാങ്ങൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗിനായി അഡ്വാൻസ് നൽകുമ്പോൾ റിസീറ്റ് വാങ്ങാൻ മറക്കരുത്. ഇത് യാത്ര സുരക്ഷിതമാക്കാൻ സഹായിക്കും. ഈ വീഡിയോ ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't forget to get a receipt after paying the advance for your houseboat booking. It ensures a safe trip. Send this to someone.",
 cap_mg='Houseboat booking-nu advance nalkumpol receipt vaangan marakkaruthu. Ith yathra safe aakkan sahayikkum. Send this to someone.')
