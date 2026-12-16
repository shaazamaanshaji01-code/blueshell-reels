# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd185', 'client_hosting', 'A', 'jetty', 'ക്ലയന്റിനൊപ്പം യാത്ര പോകുമ്പോൾ\nഈ ഒരാൾ മാത്രം മതി', [('A', 'wide', 'അജ്മലേ, നമ്മുടെ ക്ലയന്റിനെ ആലപ്പുഴയിൽ ഒരു ബോട്ട് ട്രിപ്പിന് കൊണ്ടുപോകുന്നുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ നിങ്ങളുടെ ടീമിൽ നിന്ന് ഒരാളെ മാത്രം കോൺടാക്റ്റ് പേഴ്സൺ ആക്കുക.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രത്യേകിച്ച് ഗുണം ഉണ്ടാകുന്നത്?'), ('V', 'wide', 'ഭക്ഷണത്തിന്റെ കാര്യമായാലും റൂട്ടിന്റെ കാര്യമായാലും നിർദ്ദേശങ്ങൾ ഒരാൾ മാത്രം നൽകുന്നതാണ് നല്ലത്.'), ('V', 'V', 'പലരും പലത് പറഞ്ഞാൽ ക്ലയന്റിന്റെ മുന്നിൽ അത് മോശമായി തോന്നും.'), ('A', 'wide', 'ശരിയാണ്, കാര്യങ്ങൾ ഏകോപിപ്പിക്കാൻ ഒരാളെ മാത്രം ഞാൻ ചുമതലപ്പെടുത്താം.')],
 'സിംഗിൾ കോൺടാക്റ്റ്\nആശയക്കുഴപ്പം ഒഴിവാക്കും', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റുകൾക്കൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ടീമിൽ ഒരാളെ മാത്രം കാര്യങ്ങൾ ഏകോപിപ്പിക്കാൻ ഏൽപ്പിക്കുന്നത് ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Hosting a client on an Alleppey houseboat? Assign one person from your team as the point of contact to avoid confusion. Comment CORPORATE for professional tips.',
 cap_mg='Client-oppam Alleppey houseboat-il yathra plan cheyyukayano? Team-il orale mathram karyangal ekopippikkan elpikkunnath nallathaanu. Kooduthal ariyan CORPORATE ennu comment cheyyoo.')

duo('cpd186', 'offsite_day', 'A', 'houseboat', 'ഹൗസ്ബോട്ടിൽ മീറ്റിംഗ് സെഷനുകൾ\nഉണ്ടെങ്കിൽ ഇത് ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, ടീം ഓഫ്സൈറ്റിന്റെ ഭാഗമായി ബോട്ടിൽ വെച്ച് ചെറിയൊരു സെഷൻ നടത്താൻ പ്ലാൻ ഉണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, എങ്കിൽ ബോട്ടിനുള്ളിൽ അതിനുള്ള സൗകര്യം ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ഹൗസ്ബോട്ടിലും ഇതിനുള്ള സ്ഥലം ഉണ്ടാകില്ലേ?'), ('V', 'wide', 'ഇല്ല, ആളുകളുടെ എണ്ണത്തിന് അനുസരിച്ചുള്ള ഹാൾ ഏരിയയും പ്ലഗ് പോയിന്റുകളും ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യാസമായിരിക്കും എന്നതും ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ അവർക്ക് വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ചോദിക്കാം.')],
 'സെഷൻ സൗകര്യങ്ങൾ\nനേരത്തെ ഉറപ്പാക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ഓഫീസ് മീറ്റിംഗുകൾ ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ നടത്താൻ പ്ലാൻ ഉണ്ടോ? പ്ലഗ് പോയിന്റുകൾ, ഹാൾ സൗകര്യം, എസി സമയം എന്നിവ മുൻകൂട്ടി ചോദിക്കണം. കൂടുതൽ അറിയാൻ കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a meeting session on an Alleppey houseboat? Check for hall space, plug points, and AC timings before booking. Comment CORPORATE for more info.',
 cap_mg='Office meeting Alleppey houseboat-il nadathan plan undo? Plug points, hall saukaryam, AC samayam enniva munkootti chodikkanam. Kooduthal ariyan CORPORATE ennu comment cheyyoo.')

duo('cpd188', 'startup_team', 'A', 'home', 'സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ യാത്ര ഉപകരിക്കും', [('A', 'wide', 'അരുണേ, എന്റെ സുഹൃത്ത് പുതിയൊരു സ്റ്റാർട്ടപ്പ് തുടങ്ങുകയാണ്, ഒരു ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യട്ടെ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ആലപ്പുഴയിലെ ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'എല്ലാ ഹൗസ്ബോട്ടുകളും ഒരേ സ്ഥലത്ത് നിന്നല്ലേ തുടങ്ങുന്നത്?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടും ഓരോ ജെട്ടിയിൽ നിന്നാണ് യാത്ര തുടങ്ങുന്നത്.'), ('V', 'V', 'ലൊക്കേഷൻ മാപ്പ് ലിങ്ക് വാട്സാപ്പിൽ മുൻകൂട്ടി ചോദിച്ചു വാങ്ങാൻ പറയണം.'), ('A', 'wide', 'ഈ വിവരം ഞാൻ ഇപ്പോൾ തന്നെ അവന് അയച്ചു കൊടുക്കാം.')],
 'സംരംഭം തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ടീമിനെ ഒന്നിപ്പിക്കാൻ ഒരു ആലപ്പുഴ യാത്ര സഹായിക്കും. ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി ചോദിക്കാൻ മറക്കരുത്. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='A team trip to Alleppey is perfect for a friend starting a new business. Remind them to check the exact boarding point. Send this to that friend.',
 cap_mg='Puthiya business thudangunna suhruthinu team-ne onnippikkan Alleppey yathra sahayikkum. Boarding point chodikkan marakkarthu. Ee video avarkku ayachu kodukkoo.')
