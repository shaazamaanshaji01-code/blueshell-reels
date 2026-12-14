# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd164', 'anniversary', 'B', 'balcony', 'ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ\nസമയം തെറ്റിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'വിവേക്, സൺസെറ്റ് സമയത്ത് കേക്ക് മുറിക്കാൻ നോക്കിയാൽ ക്രൂയിസിംഗ് സമയം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'അമ്മൂ, ബോട്ട് എവിടെയാണെന്നും എപ്പോൾ നിർത്തുമെന്നും മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'യാത്രയുടെ സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും, അത് കൃത്യമായി ചോദിക്കണം.'), ('V', 'wide', 'അവസാന നിമിഷം ടെൻഷൻ അടിക്കാതെ വാട്സാപ്പിൽ സമയം ഉറപ്പിക്കൂ.')],
 'സമയം കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ ക്രൂയിസിംഗ് സമയത്തെക്കുറിച്ച് അറിഞ്ഞിരിക്കണം. ഓരോ ബോട്ടിനും ഓരോ സമയമായിരിക്കും. നിങ്ങളുടെ പ്ലാനുകൾ വാട്സാപ്പിൽ അയച്ചു കൊടുക്കൂ. നിങ്ങൾ ആനിവേഴ്സറി ആഘോഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Check the cruising hours before planning an anniversary surprise on a houseboat. Timings vary by boat, so get clarity from the operator first. Have you ever celebrated an anniversary on a boat?',
 cap_mg='Houseboat-il anniversary surprise plan cheyyumbol cruising hours-ine kurichu arinjirikkannam. Oro boat-inum oro samayam aayirikkum. Ningal anniversary aagoshichittundo?')

duo('ptd165', 'proposal', 'A', 'sunset', 'ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യാൻ\nഏതാണ് നല്ല സമയം?', [('A', 'wide', 'ലിജോ, പ്രൊപ്പോസ് ചെയ്യാൻ സൺസെറ്റ് സമയമാണോ അതോ രാത്രിയാണോ നല്ലതെന്ന് സംശയമുണ്ടോ?'), ('V', 'V', 'രശ്മീ, ഓരോ ബോട്ടിലും ക്രൂയിസിംഗ് തീരുന്ന സമയം വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'ഡെക്കറേഷൻ അനുവദിക്കുമോ എന്നും സമയം എത്ര വരെ കിട്ടുമെന്നും വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി ചോദിച്ചു വാങ്ങിയാൽ പ്ലാൻ പാളിപ്പോകില്ല.')],
 'വാട്സാപ്പിൽ ചോദിച്ചു\nവിവരങ്ങൾ ഉറപ്പിക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസൽ പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. ഡെക്കറേഷനും സമയവും ബോട്ടുകൾക്ക് അനുസരിച്ച് മാറും. എല്ലാം മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ. പ്രൊപ്പോസൽ പ്ലാൻ ഉണ്ടോ?',
 cap_en='Planning a proposal on a houseboat? Decoration rules and cruising times vary, so get all details in writing via WhatsApp. Are you planning a surprise proposal soon?',
 cap_mg='Houseboat yathrayil proposal plan cheyyunnavar ee karyangal sredhikkannam. Decoration-um samayavum ellam WhatsApp-il chodichu manassilaakkoo. Proposal plan undo?')

duo('ptd166', 'reunion', 'B', 'office', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര?\nഎത്ര പേർക്ക് കയറാം?', [('A', 'wide', 'രാഹുലേ, റീയൂണിയൻ യാത്രയിൽ എത്ര പേർക്ക് കയറാമെന്ന് ബോട്ടിലെ ബെഡ്റൂം അനുസരിച്ചിരിക്കും.'), ('V', 'V', 'നേഹേ, പകൽ യാത്രയ്ക്കും രാത്രി താമസിനും ഗസ്റ്റ് ലിമിറ്റുകൾ വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ബോട്ടിലെ സൗകര്യങ്ങളെക്കുറിച്ച് വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഉറപ്പിക്കണം.'), ('V', 'wide', 'കൂട്ടുകാർ എല്ലാവരും ഒരുമിച്ചുണ്ടെങ്കിൽ യാത്ര അടിപൊളിയാകും.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുമായി ഒരു റീയൂണിയൻ യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ഹൗസ്ബോട്ടിൽ എത്ര പേർക്ക് കയറാമെന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഡേ ക്രൂയിസിനും ഓവർനൈറ്റിനും നിയമങ്ങൾ മാറും. ഈ വിവരം നിങ്ങളുടെ ഗ്യാങ്ങിന് അയച്ചു കൊടുക്കൂ. നിങ്ങളുടെ ഗ്യാങ്ങിൽ എത്ര പേരുണ്ട്?',
 cap_en='Planning a reunion trip with friends? Check the guest limit for day cruise and overnight stays on the houseboat first. Share this with your travel gang. How many people are in your group?',
 cap_mg='Koottukaarumayi oru reunion yathra plan cheyyukayaano? Houseboat-il ethra perkku kayaraam ennu munkooti chodikkanam. Ee vivaram ningale gang-inu ayachu kodukkoo. Ningalude gang-il ethra perundu?')

duo('ptd168', 'anniversary', 'B', 'railway', 'ആനിവേഴ്സറി ആഘോഷം ബോട്ടിൽ ചെയ്യാമോ?\nഇതൊന്ന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ദിനേശേ, ഗൾഫിലുള്ള ഇക്കയ്ക്ക് സർപ്രൈസ് ആയി ഇത് അയച്ചു കൊടുക്കൂ.'), ('V', 'V', 'ഷീബേ, നാട്ടിൽ വരുമ്പോൾ ബോട്ടിൽ ആനിവേഴ്സറി ആഘോഷിക്കാൻ പ്ലാൻ ചെയ്യാം.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിച്ചാൽ അവർ പ്ലാനുകൾ പറഞ്ഞു തരും.'), ('V', 'wide', 'ആനിവേഴ്സറി മനോഹരമാക്കാൻ ഇത് ഉപകരിക്കും.')],
 'ഗൾഫിലുള്ള ഇക്കയ്ക്ക്\nഈ വീഡിയോ അയയ്ക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ആനിവേഴ്സറി ആഘോഷിക്കാൻ പ്ലാൻ ചെയ്യുന്നവർക്കായി ഒരു ടിപ്പ്. ഗൾഫിലുള്ള പ്രിയപ്പെട്ടവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ. നാട്ടിൽ വരുമ്പോൾ സർപ്രൈസ് പ്ലാൻ ചെയ്യാൻ ഇത് ഉപകരിക്കും. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an anniversary celebration on an Alleppey houseboat? Send this to your loved ones in the Gulf. It will help them plan a surprise when they visit home. Send this video to them.',
 cap_mg='Alleppey houseboat yathrayil anniversary aagoshikkaan plan cheyyunnavarkkayi oru tip. Gulf-ilulla priyappettavarkku ithu ayachu kodukkoo. Ee video avarkku ayachu kodukkoo.')
