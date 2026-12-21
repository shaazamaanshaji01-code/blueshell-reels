# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd371', 'winter_visitor', 'B', 'home', 'ക്രിസ്മസ് ന്യൂഇയർ പ്ലാൻ ഉണ്ടോ?\nഫുൾ ആകുന്നതിന് മുൻപ് ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, ഈ ഡിസംബർ ലാസ്റ്റ് ആലപ്പുഴയിൽ ഒരു ബോട്ട് ഹൗസ് കിട്ടാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ആ സമയത്ത് വലിയ തിരക്കായിരിക്കും. ഇപ്പോൾ തന്നെ പ്ലാൻ ചെയ്യുന്നതാണ് നല്ലത്.'), ('A', 'A', 'അപ്പോൾ റൂട്ടും സമയവും ഒക്കെ നേരത്തെ ഉറപ്പിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയവും റൂട്ടും വ്യത്യാസമുണ്ടാകും.'), ('V', 'V', 'വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഇതെല്ലാം എഴുതി ചോദിച്ച് തന്നെ വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, കൺഫേം ചെയ്ത കാര്യങ്ങൾ കയ്യിൽ ഉണ്ടെങ്കിൽ സമാധാനമായി വരാമല്ലോ.')],
 'നേരത്തെ ചോദിക്കൂ\nയാത്ര ഉറപ്പാക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ക്രിസ്മസ് ന്യൂഇയർ സമയത്ത് ആലപ്പുഴയിൽ നല്ല തിരക്കായിരിക്കും. ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് സമയവും റൂട്ടും കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കുക. എല്ലാം വാട്സാപ്പിൽ വാങ്ങി വെക്കുന്നത് നല്ലതാണ്.',
 cap_en='Planning an Alleppey houseboat trip for Christmas or New Year? Make sure to confirm timings and routes in writing via WhatsApp as they vary by boat. Is your holiday plan ready?',
 cap_mg='Christmas New Year plan undo? Alleppey houseboat booking samayathu timings, route ellam WhatsApp-il chodichu urappikkanam. Holiday plan ready aano?')

duo('snd373', 'summer_holiday', 'A', 'houseboat', 'ഏപ്രിൽ മെയ് മാസങ്ങളിൽ\nഎസി സമയം ചോദിക്കണം', [('A', 'wide', 'ബൈജൂ, വേനൽക്കാലത്ത് ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എസി എപ്പോഴൊക്കെ കിട്ടും?'), ('V', 'V', 'ലക്ഷ്മീ, പല ബോട്ടിലും എസി പ്രവർത്തിക്കുന്ന സമയം വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'നമുക്ക് ആവശ്യമുള്ളപ്പോൾ എസി ഇട്ടു തരാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും ഓരോ നിയമമാണ്, അത് ബുക്കിംഗിന് മുൻപ് തന്നെ ചോദിക്കണം.'), ('V', 'V', 'എത്ര മണിക്കൂർ എസി കിട്ടുമെന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു ഉറപ്പിക്കുക.'), ('A', 'wide', 'അത് ശരിയാണ്, ചൂട് കാലമായത് കൊണ്ട് ഇത് നേരത്തെ അറിയുന്നത് നന്നായി.')],
 'എസി സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഏപ്രിൽ മെയ് മാസങ്ങളിൽ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ എസി പ്രവർത്തിക്കുന്ന സമയം കൃത്യമായി ചോദിക്കുക. ഓരോ ബോട്ടിലും ഇത് വ്യത്യസ്തമായിരിക്കും. ഈ വേനൽക്കാലത്ത് ആലപ്പുഴ വരുന്നുണ്ടോ?',
 cap_en='When traveling in April or May, always ask about the AC timings in the houseboat. These hours vary by boat, so get it confirmed in writing. Coming to Alleppey this summer?',
 cap_mg='April May masangalil houseboat yathra cheyyunundo? AC timings oro botilum vyathyasam aayirikkum. Athu chodichu urappikkanam. Ee summeril Alleppey varunnundo?')

duo('snd374', 'long_weekend', 'B', 'veranda', 'ഓണം സീസണിൽ ആലപ്പുഴയിൽ\nറൂട്ട് മാറുമോ?', [('A', 'wide', 'ബാലാ, ഓണം അവധിക്ക് ഹൗസ്ബോട്ട് എടുക്കുമ്പോൾ സാധാരണ റൂട്ടിൽ പോകാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, ഉത്സവ ദിവസങ്ങളിൽ ചിലപ്പോൾ റൂട്ടുകളിൽ നിയന്ത്രണം വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അപ്പോൾ നമ്മൾ കാണാൻ ഉദ്ദേശിച്ച സ്ഥലങ്ങൾ കാണാൻ പറ്റില്ലേ?'), ('V', 'wide', 'അന്നത്തെ സാഹചര്യം അനുസരിച്ചേ പറയാൻ പറ്റൂ, ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'V', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങളിലും ആ ദിവസങ്ങളിൽ മാറ്റം വരാം.'), ('A', 'wide', 'എങ്കിൽ പോകുന്നതിന് മുൻപ് തന്നെ റൂട്ടും സമയവും ചോദിച്ച് ഉറപ്പാക്കാം.')],
 'സീസൺ മാറ്റങ്ങൾ\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഓണം പോലുള്ള സീസൺ സമയങ്ങളിൽ ആലപ്പുഴയിലെ ബോട്ട് റൂട്ടുകളിലും സമയത്തിലും മാറ്റം വരാം. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇക്കാര്യങ്ങൾ ചോദിച്ച് ഉറപ്പാക്കുക. ഈ ഓണത്തിന് വരുന്നുണ്ടോ?',
 cap_en='During festival seasons like Onam, boat routes and timings in Alleppey might change. Always clarify these details with the operator before booking. Planning an Onam trip?',
 cap_mg='Onam season samayathu houseboat route mariyekkam. Booking-nu munpu timings, route ellam chodichu manassilaakkuka. Ee Onathinu varunnundo?')
