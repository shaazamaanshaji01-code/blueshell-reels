# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd039', 'anniversary', 'B', 'veranda', 'ആനിവേഴ്സറി ഡെക്കറേഷൻ, ആര് ചെയ്തുതരും?', [('A', 'wide', 'ബാലാ, ആനിവേഴ്സറിക്ക് ബോട്ട് ഡെക്കറേറ്റ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ഓപ്പറേറ്റർമാരും ഇത് ചെയ്തു തരുമോ?'), ('A', 'A', 'ആർക്കൊക്കെ ചെയ്യാൻ പറ്റും എന്ന് ചോദിച്ചു അറിയണം.'), ('V', 'wide', 'ചിലർക്ക് നമ്മൾ തന്നെ സജ്ജീകരിക്കേണ്ടി വരും.')],
 'ഡെക്കറേഷൻ വിവരം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി ഡെക്കറേഷൻ ആര് ചെയ്യും എന്ന് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം. ചിലർ ക്രമീകരണങ്ങൾ ചെയ്തു തരും. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask the operator in advance about anniversary decorations. Some can arrange it for you. Send this video to your friends planning a trip.',
 cap_mg='Anniversary decoration aar cheyyum ennu operator-odu munkootti chodikkanam. Chilar kramീകരണangal cheithu tharum. Ningalude suhruthukalkku ee video ayachu kodukku.')

duo('ptd040', 'proposal', 'B', 'sunset', 'പ്രൊപ്പോസ് ചെയ്യാൻ പറ്റിയ സമയം എപ്പോൾ?', [('A', 'wide', 'ലിജോ, സൂര്യൻ അസ്തമിക്കുന്ന സമയത്ത് പ്രൊപ്പോസ് ചെയ്യാമോ?'), ('V', 'V', 'രശ്മീ, സമയം കൃത്യമായി പാലിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് സംസാരിച്ച് സമയം ക്രമീകരിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി ഡെക്കിൽനിന്ന് ഈ നിമിഷം ആസ്വദിക്കാം.')],
 'മികച്ച സമയം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='സൂര്യസ്തമയ സമയത്ത് പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ചെയ്യുമ്പോൾ സമയം ഓപ്പറേറ്ററുമായി സംസാരിച്ച് ഉറപ്പാക്കുക. വാട്സാപ്പിൽ ചോദിക്കുന്നത് എളുപ്പമാണ്. പ്രൊപ്പോസ് ചെയ്യാൻ പോകുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Plan your proposal time with the operator in advance, especially around sunset. Get it in writing on WhatsApp. Send this to the friend who needs to see this.',
 cap_mg='Suryasthamaya samayathu propose cheyyan plan cheymbol samayam operator-umayi samsarichu urappakkuka. WhatsApp-il chodikkunnathu eluppamanu. Propose cheyyan pouna aa suhruthinu ithu ayachu kodukku.')

duo('ptd042', 'reunion', 'B', 'houseboat', 'കൂട്ടുകാരു ഒത്തുകൂടൽ, എവിടെയാണ് സുഖം?', [('A', 'wide', 'ബൈജൂ, പഴയ കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ അംഗങ്ങൾ എത്രയാകാം?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും വലിയ കൂട്ടം കയറാൻ പറ്റുമോ?'), ('A', 'A', 'ബോട്ടിലെ ആളുകളുടെ പരിധി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'അംഗങ്ങളുടെ എണ്ണം കൃത്യമായി മുൻകൂട്ടി പറയുക.')],
 'ആളുകളുടെ എണ്ണം\nമുൻകൂട്ടി പറയൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുമായി ഒത്തുകൂടൽ പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ടിൽ കയറാവുന്ന ആളുകളുടെ പരിധി ചോദിച്ചറിയുക. ഇത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഒത്തുകൂടൽ പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check the maximum guest limit with the operator when planning a reunion trip. Get it in writing on WhatsApp. Send this to the friend organizing the next get-together.',
 cap_mg='Koottukarumayi othukoodal plan cheymbol boatil kayravunna aalukalude paridhi chodichariyuka. Ithu WhatsApp-il ezhuthi vanguka. Othukoodal plan cheyyunna aa suhruthinu ithu ayachu kodukku.')

duo('ptd043', 'birthday', 'A', 'jetty', 'ബർത്ത്ഡേ ആഘോഷം, എവിടെ തുടങ്ങണം?', [('A', 'wide', 'അജ്മലേ, ജെട്ടിയിൽ എത്തുമ്പോൾ ആദ്യം എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, സമയം കൃത്യമായി പാലിക്കാൻ ശ്രദ്ധിക്കാമോ?'), ('A', 'A', 'ചെക്ക്-ഇൻ സമയം ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'കൃത്യസമയത്ത് എത്തിയാൽ ആഘോഷങ്ങൾ ആസ്വദിക്കാം.')],
 'ചെക്ക്-ഇൻ സമയം\nചോദിച്ച് അറിയൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ജെട്ടിയിൽ എത്തുമ്പോൾ ചെക്ക്-ഇൻ സമയം വളരെ പ്രധാനമാണ്. ഇത് ഓരോ ബോട്ട് അനുസരിച്ച് മാറും. ജന്മദിനം ആഘോഷിക്കുന്ന നിങ്ങളുടെ ആ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Check-in time at the jetty varies by boat and day. Always confirm it in advance. Send this video to your friend planning a birthday trip.',
 cap_mg='Jettiyil ethumbol check-in samayam valare pradhanamanu. Ithu oru boat anusarichu marum. Janmadinam agoshikkunna ningalude aa suhruthinu ee video ayachu kodukku.')
