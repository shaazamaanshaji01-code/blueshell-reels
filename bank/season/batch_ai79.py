# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd375', 'winter_visitor', 'B', 'home', 'ക്രിസ്മസ് പ്ലാൻ ഉണ്ടെങ്കിൽ\nഇപ്പോഴേ ബുക്ക് ചെയ്യണോ?', [('A', 'wide', 'അരുണേ, ആലപ്പുഴയിൽ ക്രിസ്മസിന് വരാൻ നോക്കുവാ, ഇപ്പോഴേ എല്ലാം ബുക്ക് ചെയ്യണോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ഡിസംബർ ജനുവരി സമയത്ത് ആലപ്പുഴയിൽ വൻ തിരക്കായിരിക്കും.'), ('A', 'A', 'അപ്പോ നേരത്തെ പറഞ്ഞില്ലെങ്കിൽ ബോട്ടൊന്നും കിട്ടില്ലേ?'), ('V', 'wide', 'നല്ല ബോട്ടുകൾ പെട്ടെന്ന് ഫുൾ ആകും, അതുകൊണ്ട് റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('V', 'V', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ ഓരോ ബോട്ടിലും മാറ്റമുണ്ടാകാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ ഇപ്പോഴേ പ്ലാൻ ചെയ്ത് മെസേജ് അയക്കാം.')],
 'നേരത്തെ പ്ലാൻ ചെയ്യൂ\nയാത്ര ഉഷാറാക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ക്രിസ്മസ് ന്യൂഇയർ സമയത്ത് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? തിരക്ക് ഒഴിവാക്കാൻ നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കൂ. സമയവും റൂട്ടും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കല്ലേ. പ്ലാനിങ് തുടങ്ങിയോ?',
 cap_en='Planning an Alleppey houseboat trip for Christmas or New Year? Popular boats get fully booked fast during this peak season. Always confirm check-in times and routes in writing. Have you started planning?',
 cap_mg='Christmas New Year samayathu Alleppey houseboat yathra plan cheyyunnundo? Thirakku ozhivakkan nerathe chodichu manassilakkoo. Timing koode WhatsApp-il chodichu urappikkaam. Planning thudangiyo?')

duo('snd376', 'monsoon_lover', 'B', 'veranda', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ടിൽ പോയാൽ\nമഴ കാണാൻ പറ്റുമോ?', [('A', 'wide', 'ബാലാ, ജൂൺ മാസത്തിൽ ഹൗസ്ബോട്ട് യാത്ര പോയാൽ മഴ ഉറപ്പായും കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, കേരളത്തിലെ മഴ പ്രവചിക്കാൻ പറ്റില്ലല്ലോ, യാത്രയ്ക്ക് മുൻപ് ഐഎംഡി വെബ്സൈറ്റ് നോക്കണം.'), ('A', 'A', 'മഴ പെയ്താൽ ബോട്ട് ഓടിക്കുമോ?'), ('V', 'wide', 'സാധാരണ മഴയിൽ ബോട്ട് ഓടും, പക്ഷെ കാറ്റും കനത്ത മഴയും ഉണ്ടെങ്കിൽ മാറ്റം വരാം.'), ('V', 'V', 'ഓരോ ദിവസത്തെയും കാലാവസ്ഥ അനുസരിച്ചാണ് ബോട്ട് ഓപ്പറേറ്റർമാർ തീരുമാനമെടുക്കുന്നത്.'), ('A', 'wide', 'എന്നാൽ പോകുന്നതിന് മുൻപ് കാലാവസ്ഥ ഒന്ന് കൂടി നോക്കാം.')],
 'കാലാവസ്ഥ നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='crm',
 cap_ml='മഴക്കാലത്ത് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ആഗ്രഹിക്കുന്നവർ ഐഎംഡി സൈറ്റിലെ കാലാവസ്ഥാ പ്രവചനം ശ്രദ്ധിക്കണം. കനത്ത കാറ്റും മഴയും ഉണ്ടെങ്കിൽ യാത്രയിൽ മാറ്റങ്ങൾ വരാം. മഴയാത്ര ഇഷ്ടമാണോ?',
 cap_en='Planning a monsoon houseboat trip in Alleppey? Check the IMD forecast before you head out. Heavy rain or wind might affect cruising schedules for safety. Do you love the rain?',
 cap_mg='Mazhakkalathu Alleppey houseboat yathra agrahikkunnavar IMD site-ile weather forecast sredhikkuka. Mazhayathra ishtamano?')

duo('snd377', 'festival_seeker', 'B', 'jetty', 'നെഹ്റു ട്രോഫി കാണാൻ\nഓഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ച മതിയോ?', [('A', 'wide', 'അജ്മലേ, വള്ളംകളി കാണാൻ ഓഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ച ആലപ്പുഴയിൽ വന്നാൽ മതിയോ?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ അപ്പോഴാണ് നടക്കാറുള്ളത്, പക്ഷെ തീയതി മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അപ്പോ തീയതി എങ്ങനെ ഉറപ്പിക്കും?'), ('V', 'wide', 'കേരള ടൂറിസം സൈറ്റിൽ വരുന്ന ഔദ്യോഗിക അറിയിപ്പ് നോക്കി മാത്രം യാത്ര പ്ലാൻ ചെയ്യുക.'), ('V', 'V', 'വള്ളംകളി ദിവസം ഹൗസ്ബോട്ട് റൂട്ടുകളിലും സമയത്തിലും വലിയ മാറ്റങ്ങൾ വരാം.'), ('A', 'wide', 'അതറിയുന്നത് നന്നായി, തീയതി ഒന്നുകൂടി ചെക്ക് ചെയ്യാം.')],
 'തീയതി ഉറപ്പാക്കി\nയാത്ര തിരിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ആലപ്പുഴ നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പ്ലാൻ ഉണ്ടോ? ഔദ്യോഗിക തീയതി പ്രഖ്യാപിച്ച ശേഷം മാത്രം ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുക. വള്ളംകളി ദിവസം റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ട്. വള്ളംകളി കാണാൻ വരുന്നുണ്ടോ?',
 cap_en='Planning to watch the Nehru Trophy Boat Race in Alleppey? Always check the official date before booking your houseboat, as it can change. Routes might be restricted on race day. Coming for the race?',
 cap_mg='Alleppey Nehru Trophy vallamkali kaanan plan undo? Official date urappichu mathram houseboat book cheyyuka. Vallamkali kaanan varunnundo?')

duo('snd379', 'long_weekend', 'A', 'balcony', 'ലോങ് വീക്കൻഡ് വരുമ്പോൾ\nആലപ്പുഴയിൽ തിരക്ക് കൂടുമോ?', [('A', 'wide', 'വിവേക്, അടുത്ത ആഴ്ച ലോങ് വീക്കൻഡ് ആണ്, ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് കിട്ടാൻ പാടാണോ?'), ('V', 'V', 'അമ്മൂ, അവധി ദിവസങ്ങളിൽ സാധാരണയേക്കാൾ കൂടുതൽ തിരക്ക് അനുഭവപ്പെടാറുണ്ട്.'), ('A', 'A', 'അപ്പോ ഹൗസ്ബോട്ട് കിട്ടാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'wide', 'നല്ല ബോട്ടുകൾ പെട്ടെന്ന് ബുക്ക് ആകും, റൂട്ടിലും തിരക്ക് കാരണം മാറ്റം വരാം.'), ('V', 'V', 'പോകുന്നതിന് മുൻപ് ബോട്ട് ഓപ്പറേറ്ററോട് റൂട്ടിനെ കുറിച്ച് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'തിരക്ക് നോക്കി നേരത്തെ തന്നെ വിളിച്ചു ചോദിക്കാം.')],
 'അവധി ദിവസങ്ങളിൽ\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='crm',
 cap_ml='ലോങ് വീക്കൻഡ് സമയത്ത് ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? അവധി ദിവസങ്ങളിൽ നല്ല തിരക്ക് ഉണ്ടാകാൻ സാധ്യതയുള്ളതിനാൽ നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുക. യാത്ര പ്ലാൻ ചെയ്തോ?',
 cap_en='Planning an Alleppey trip during a long weekend? Expect more crowd than usual. It is best to confirm your houseboat and route details early to avoid last-minute issues. Have you planned your trip?',
 cap_mg='Long weekend samayathu Alleppey yathra plan cheyyunnundo? Avadhi divasangalil thirakku koodan sadhyathayullathinal nerathe chodichu urappikkaam. Yathra plan cheytho?')
