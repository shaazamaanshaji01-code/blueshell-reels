# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd147', 'hr_planner', 'B', 'office', 'ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ\nബെറ്റർ? 15 സെക്കൻഡിൽ അറിയാം', [('A', 'wide', 'രാഹുലേ, രാത്രി താമസം വേണോ അതോ വൈകുന്നേരം മടങ്ങണോ എന്ന് ടീമിനോട് ചോദിക്കണം.'), ('V', 'V', 'നേഹേ, രണ്ടും തമ്മിൽ വലിയ മാറ്റമുണ്ടോ? ഏതാണ് പ്ലാൻ ചെയ്യാൻ എളുപ്പം?'), ('A', 'A', 'ആളുകളുടെ എണ്ണം നോക്കി വേണം തീരുമാനിക്കാൻ; രാത്രി താമസത്തിന് ബെഡ്റൂം ലിമിറ്റ് ഉണ്ടാകും.'), ('V', 'wide', 'ഡേ ക്രൂയിസ് ആണെങ്കിൽ കൂടുതൽ പേരെ ഉൾക്കൊള്ളാൻ എളുപ്പമാണ്.')],
 'ടീം സൈസ് നോക്കി\nതീരുമാനമെടുക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഡേ ക്രൂയിസ് വേണോ ഓവർനൈറ്റ് വേണോ എന്ന് തീരുമാനിക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ടീം അംഗങ്ങളുടെ എണ്ണമാണ് ഏറ്റവും പ്രധാനം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Choosing between a day cruise and an overnight stay for your Alleppey houseboat team outing? Consider your team size first as bedroom limits vary. Message us for more tips.',
 cap_mg='Alleppey houseboat team outing-nu day cruise aano overnight aano nallath? Team size nokki ithu theerumanikkaam. Kooduthal ariyan message cheyyoo.')

duo('cpd149', 'client_hosting', 'A', 'jetty', 'ക്ലയന്റിനെ കൊണ്ടുവരുമ്പോൾ ബോർഡിംഗ്\nപോയിന്റ് കൃത്യമായി ചോദിക്കണം', [('A', 'wide', 'അജ്മലേ, ബോട്ട് എവിടെ നിന്നാണ് പുറപ്പെടുന്നത് എന്ന് ലൊക്കേഷൻ മുൻപേ വാങ്ങണം.'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ ബോട്ടും ഒരേ സ്ഥലത്ത് നിന്നല്ലേ തുടങ്ങുന്നത്?'), ('A', 'A', 'അല്ല, ഓരോ ബോട്ടിനും മാറ്റമുണ്ടാകും; ഇത് ക്ലയന്റിനെ ബുദ്ധിമുട്ടിക്കാതെ നോക്കണം.'), ('V', 'wide', 'റിപ്പോർട്ടിംഗ് സമയം കൃത്യമായി അറിഞ്ഞാൽ യാത്ര സുഗമമാകും.')],
 'ലൊക്കേഷൻ മുൻപേ\nവാങ്ങി വെക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ പലയിടങ്ങളിൽ നിന്നായി ബോട്ടുകൾ യാത്ര തുടങ്ങാറുണ്ട്. ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ ബോർഡിംഗ് പോയിന്റ് മുൻപേ ചോദിച്ചു മനസ്സിലാക്കുക. കൂടുതൽ ടിപ്സിനായി ഫോളോ ചെയ്യൂ.',
 cap_en='Boarding points for houseboats can vary. Ensure you get the exact location and reporting time before hosting a client. Follow us for more corporate trip tips.',
 cap_mg='Alleppey-il boarding point pala sthalathakam. Client trip-nu munpe exact location chodichu manassilaakkuka. Kooduthal ariyan follow cheyyoo.')

duo('cpd151', 'award_trip', 'A', 'canal', 'അവാർഡ് വിന്നേഴ്സിനായി ഒരു\nട്രിപ്പ് പ്ലാൻ ചെയ്യുകയാണോ?', [('A', 'wide', 'സുനിലേ, യാത്രയിൽ എന്തെങ്കിലും സെഷനുകളോ പരിപാടികളോ ഉണ്ടോ എന്ന് ആദ്യം തീരുമാനിക്കണം.'), ('V', 'V', 'പ്രിയേ, ബോട്ടിനുള്ളിൽ ഇത്തരം കാര്യങ്ങൾക്ക് സൗകര്യം ഉണ്ടാകുമോ?'), ('A', 'A', 'ഉണ്ടാകും, പക്ഷെ അത് മുൻപേ ചോദിച്ചു ഉറപ്പുവരുത്തണം; സൗകര്യങ്ങൾ മാറിയേക്കാം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിംഗ് ഉണ്ടെങ്കിൽ യാത്ര ഗംഭീരമാക്കാം.')],
 'സെഷനുകൾ മുൻപേ\nപ്ലാൻ ചെയ്യൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='മികച്ച പ്രകടനം കാഴ്ചവെച്ച ടീമിനായി ഒരു യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സെഷനുകൾ ഉണ്ടെങ്കിൽ അത് മുൻപേ അറിയിക്കുക. ബോട്ട് ഓപ്പറേറ്ററോട് സൗകര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കാം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning an award trip for your winners? If you need space for sessions or activities, check the facilities with the operator beforehand. Message us for details.',
 cap_mg='Award winners-nu vendi trip plan cheyyumpol sessions undenkil athu munpe parayanam. Boat facilities chodichu manassilaakkuka. Kooduthal ariyan message cheyyoo.')

duo('cpd152', 'hr_planner', 'A', 'park', 'ഹൗസ്ബോട്ടിൽ ടീം യാത്രയ്ക്ക് ഒരു\nസിംഗിൾ കോൺടാക്റ്റ് വേണോ?', [('A', 'wide', 'അനന്തു, അതെ, ഹൗസ്ബോട്ട് ഓപ്പറേറ്ററുമായി സംസാരിക്കാൻ ഒരാളെ മാത്രം ഏൽപ്പിക്കുക.'), ('V', 'V', 'ഗായത്രീ, എല്ലാവരും മാറി മാറി സംസാരിച്ചാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('A', 'A', 'വിവരങ്ങൾ കൈമാറുന്നതിൽ തെറ്റുകൾ വരാൻ സാധ്യതയുണ്ട്; ഒരാൾ മാത്രം സംസാരിക്കുക.'), ('V', 'wide', 'കമ്മ്യൂണിക്കേഷൻ കൃത്യമായാൽ യാത്ര സുഗമമാകും.')],
 'ഒരാളെ മാത്രം\nചുമതലപ്പെടുത്തുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='കോർപ്പറേറ്റ് യാത്രകളിൽ ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ ടീമിൽ നിന്ന് ഒരാളെ മാത്രം ആശയവിനിമയത്തിനായി നിയോഗിക്കുക. ഇത് ബുക്കിംഗ് എളുപ്പമാക്കും. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='To avoid confusion during corporate houseboat bookings, assign a single point of contact to talk to the operator. This ensures clear communication. Ask your doubts in comments.',
 cap_mg='Corporate trips-il confusion ozhivakkan single point of contact nallathaanu. Ith vazhi communication clear aakum. Ningalkku enthenkilum chodikkanundo?')

duo('cpd153', 'startup_team', 'A', 'home', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഒരു ടീം യാത്ര വേണോ?', [('A', 'wide', 'അരുണേ, സ്റ്റാർട്ടപ്പ് ടീമിന് ബോണ്ടിംഗ് കൂടാൻ ആലപ്പുഴയിലെ യാത്ര സഹായിക്കും.'), ('V', 'V', 'സ്നേഹേ, ഇത് അയച്ചു കൊടുക്കേണ്ടത് ആർക്കാണ്? പുതിയ സംരംഭം തുടങ്ങുന്നവർക്ക്.'), ('A', 'A', 'യാത്രയുടെ സമയം, ആഹാരം, റൂട്ട് എന്നിവ മുൻപേ ചോദിച്ചു ഉറപ്പിക്കാൻ പറയുക.'), ('V', 'wide', 'ടീമിനെ ഒന്നിപ്പിക്കാൻ ഇതിലും നല്ലൊരു വഴിയില്ല.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='പുതിയ ഒരു സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. ടീം കെട്ടിപ്പടുക്കാൻ ഒരു ഹൗസ്ബോട്ട് യാത്ര നല്ലൊരു തുടക്കമായിരിക്കും. ഈ വീഡിയോ ആ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Send this to a friend starting a new business. A houseboat trip in Alleppey is perfect for startup team bonding. Send this video to that friend.',
 cap_mg='Puthiya business thudangunna suhruthinu ithu ayachu kodukkuka. Team bonding-nu Alleppey houseboat yathra nallathaanu. Ee video aa suhruthinu ayakkuka.')

