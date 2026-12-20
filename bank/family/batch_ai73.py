# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd302', 'kids_small', 'A', 'kitchen', 'കുട്ടികൾക്ക് ഹൗസ്ബോട്ടിലെ ഭക്ഷണം\nഎരിവുള്ളതായിരിക്കുമോ?', [('A', 'wide', 'രാജേഷേ, ഹൗസ്ബോട്ടിൽ കുട്ടികൾക്ക് കൊടുക്കാൻ പറ്റിയ ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും, അത് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'എരിവ് കുറഞ്ഞ ഭക്ഷണം അവർ ഉണ്ടാക്കി തരുമോ?'), ('V', 'wide', 'കുട്ടികൾക്ക് എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിക്കണം.'), ('V', 'V', 'അവർക്ക് പ്രത്യേകമായി എന്തെങ്കിലും വേണമെങ്കിൽ അത് നേരത്തെ അറിയിക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ശരിയാണ്, മെനു നേരത്തെ കൺഫോം ചെയ്യുന്നത് തന്നെയാ ബുദ്ധി.')],
 'കുട്ടികളുടെ മെനു\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ? ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും. കുട്ടികൾക്ക് വേണ്ട പ്രത്യേക കാര്യങ്ങൾ നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങൾ കുട്ടികളുമായി യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en="Will the food be spicy for kids on an Alleppey houseboat? Menus vary by boat, so it's best to ask in advance. Ensure you get the kids' meal preferences confirmed on WhatsApp. Are you planning a family trip?",
 cap_mg='Kuttikalkku houseboat-il spicy food aano kittuka? Oro boat-ilum menu vyathyastham aayirikkum. Kuttikalude food karyam nerathe chodikkanam. Ningal kuttikalumayi yathra plan cheyyunnundo?')

duo('fmd305', 'first_family_trip', 'A', 'balcony', 'ഫാമിലിക്ക് ഡേ ക്രൂയിസാണോ\nതാമസിക്കുന്നതാണോ നല്ലത്?', [('A', 'wide', 'വിവേക്, കുടുംബത്തോടൊപ്പം പോകുമ്പോൾ ഡേ ക്രൂയിസ് മതിയോ അതോ രാത്രി താമസിക്കണോ?'), ('V', 'V', 'അമ്മൂ, നിങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ച് ഇത് തീരുമാനിക്കാം.'), ('A', 'A', 'രണ്ടിന്റെയും വ്യത്യാസം ഒന്ന് പറഞ്ഞു തരാമോ?'), ('V', 'wide', 'ഡേ ക്രൂയിസിൽ വൈകുന്നേരം വരെ യാത്ര ഉണ്ടാകും, താമസത്തിൽ രാത്രി ബോട്ടിൽ നിൽക്കാം.'), ('V', 'V', 'എസി വർക്ക് ചെയ്യുന്ന സമയവും ഭക്ഷണവും ഓരോ ബോട്ടിലും മാറിക്കൊണ്ടിരിക്കും.'), ('A', 'wide', 'എങ്കിൽ ബോട്ട് ഓപ്പറേറ്ററോട് എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'സമയവും സൗകര്യവും\nനോക്കി തീരുമാനിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ ഫാമിലിക്ക് ഡേ ക്രൂയിസ് മതിയോ അതോ നൈറ്റ് സ്റ്റേ വേണോ? ഓരോന്നിന്റെയും സമയവും എസി ലഭ്യതയും ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങൾക്ക് ഏതാണ് കൂടുതൽ താല്പര്യം?',
 cap_en='Day cruise or overnight stay for a family trip in an Alleppey houseboat? Check the cruising hours and AC timings for both options before deciding. Which one do you prefer?',
 cap_mg='Family-kk Alleppey houseboat-il day cruise mathiyo atho night stay veno? Oro-nninteyum samayavum AC saukaryavum chodichu manassilaakkuka. Ningalkku ethanu thalparyam?')

duo('fmd307', 'kids_small', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിന്റെ മുകളിലത്തെ നിലയിൽ\nകുട്ടികൾ സേഫ് ആണോ?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിന്റെ അപ്പർ ഡെക്കിൽ കുട്ടികളെ കൊണ്ടുപോകാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, കുട്ടികൾ ഡെക്കിൽ നിൽക്കുമ്പോൾ എപ്പോഴും ഒരാൾ കൂടെ വേണം.'), ('A', 'A', 'അവിടെ കമ്പികളും സുരക്ഷാ വേലികളും ഉണ്ടാവില്ലേ?'), ('V', 'wide', 'ഉണ്ടാകും, എങ്കിലും കുട്ടികൾ വശങ്ങളിലേക്ക് നീങ്ങുന്നത് പ്രത്യേകം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'കുട്ടികൾക്ക് ചേരുന്ന ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, കുട്ടികളുടെ കാര്യത്തിൽ എപ്പോഴും ഒരു കണ്ണ് വേണം.')],
 'കുട്ടികളെ ഡെക്കിൽ\nതനിയെ വിടരുത്', topics.CTAS['family'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിന്റെ അപ്പർ ഡെക്കിൽ കുട്ടികളെ വിടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ലൈഫ് ജാക്കറ്റും മുതിർന്നവരുടെ മേൽനോട്ടവും നിർബന്ധമാണ്. ഫാമിലി ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Safety tips for children on the upper deck of a houseboat. Life jackets and adult supervision are essential. Send this to someone planning a family trip.',
 cap_mg='Houseboat-inte upper deck-il kuttikale vidumbol sredhikkyuka. Life jacket-um muthirnnavarude melnoottavum nirbandham aanu. Family trip plan cheyyunnavarkku ithu ayachu kodukkyu.')

duo('fmt308', 'joint_family', 'A', 'home', '3 കാര്യം:\nഫാമിലി ബോട്ട് യാത്രയിൽ!', [('A', 'wide', 'അരുണേ, വലിയൊരു ഫാമിലി ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം എല്ലാവർക്കും ഇരിക്കാൻ സൗകര്യമുള്ള ബെഡ്റൂമുകളുടെ എണ്ണം ചോദിക്കണം.'), ('A', 'A', 'ഭക്ഷണത്തിന്റെ കാര്യത്തിലും മുൻകൂട്ടി പറയേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ, മെനുവും കുട്ടികൾക്കുള്ള പ്രത്യേക ഭക്ഷണവും വാട്സാപ്പിൽ ഉറപ്പിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ കൃത്യമായി ചോദിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര കൂടുതൽ ഉഷാറാക്കാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ബെഡ്റൂമുകൾ, ഭക്ഷണം, സമയം എന്നിവ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങൾ എപ്പോഴാണ് യാത്ര പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='3 important things to check before a family houseboat trip in Alleppey. Confirm bedrooms, food menu, and timings in advance. When are you planning your next trip?',
 cap_mg='Family-yumayi Alleppey houseboat yathra pokumbol sredhikkyenda 3 karyangal. Bedrooms, food, samayam enniva nerathe chodichu manassilaakkuka. Ningal eppozhaanu yathra plan cheyyunnathu?')

