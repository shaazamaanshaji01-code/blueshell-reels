# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd257', 'festival_seeker', 'B', 'jetty', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട്:\nഇക്കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അജ്മലേ, ഓണം അവധിക്ക് കുടുംബത്തോടൊപ്പം ആലപ്പുഴയിൽ വരാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'ഫാത്തിമാ, നല്ല തീരുമാനമാണ്, പക്ഷേ ഓണം ദിവസങ്ങളിൽ റൂട്ടിലും സമയത്തിലും മാറ്റം വരാം.'), ('A', 'A', 'അതെന്താണ് അങ്ങനെ, എല്ലാ ദിവസവും ഒരേ റൂട്ട് അല്ലേ?'), ('V', 'wide', 'ചില വള്ളംകളികൾ ഉള്ളപ്പോൾ കായലിൽ നിയന്ത്രണങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'യാത്ര തുടങ്ങുന്നതിന് മുൻപ് റൂട്ടിനെ കുറിച്ച് ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കണം.'), ('A', 'wide', 'റൂട്ട് മാറിയാൽ കാഴ്ചകളും മാറുമല്ലോ, എന്തായാലും ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'ഓണം യാത്രയിൽ\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം അവധിക്ക് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ ശ്രദ്ധിക്കാൻ. വള്ളംകളി ഉള്ള ദിവസങ്ങളിൽ ചിലപ്പോൾ റൂട്ടിൽ മാറ്റങ്ങൾ വന്നേക്കാം. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് റൂട്ട് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഓണം ആലപ്പുഴയിൽ ആഘോഷിക്കണ്ടേ?',
 cap_en='Going for an Alleppey houseboat trip during Onam? Routes might change due to local boat races. Always ask the operator about the specific route for that day. Planning an Onam trip?',
 cap_mg='Onam avadhikku Alleppey houseboat yathra pokunnundo? Vallamkali ulla divasangalil route maran sadhyatha undu. Munkootti details chodichu manassilaakkuka. Onam Alleppey-il aagoshikkande?')

duo('snd259', 'summer_holiday', 'A', 'office', 'ഏപ്രിൽ-മെയ് മാസങ്ങളിൽ\nയാത്ര പോകുന്നത് നല്ലതാണോ?', [('A', 'wide', 'രാഹുലേ, വേനലവധിക്ക് കുട്ടികളുമായി ആലപ്പുഴയിൽ ഒരു ഹൗസ്ബോട്ട് ട്രിപ്പ് പോകണം.'), ('V', 'V', 'നേഹേ, നല്ലതാണ്, പക്ഷേ ഈ സമയത്ത് എസി പ്രവർത്തിക്കുന്ന സമയം പ്രത്യേകം ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും എസി സമയം ഒരേപോലെ ആയിരിക്കില്ലേ?'), ('V', 'wide', 'ഇല്ല, അത് ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'എസി എത്ര സമയം ലഭിക്കുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, ചൂട് സമയമായതുകൊണ്ട് ഇക്കാര്യം ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'എസി സമയം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='വേനലവധിക്ക് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ ശ്രദ്ധിക്കാൻ. ഓരോ ബോട്ടിലും എസി പ്രവർത്തിക്കുന്ന സമയം വ്യത്യസ്തമായിരിക്കും. ബുക്കിംഗിന് മുൻപ് എസി സമയം ചോദിച്ചു മനസ്സിലാക്കുക. ഈ സമ്മർ ട്രിപ്പ് പ്ലാൻ ചെയ്തോ?',
 cap_en='Planning a summer houseboat trip in Alleppey? AC hours vary between different boats and operators. Make sure to confirm the AC timings in writing before you book. Ready for the summer trip?',
 cap_mg='Summer holiday samayathu Alleppey houseboat yathra pokunno? AC hours oro botilum vyathyasappedum. Athukondu details munkootti chodichu urappikkanam. Summer trip plan cheytho?')

duo('snd260', 'long_weekend', 'B', 'balcony', 'ലോങ് വീക്കൻഡ് യാത്രകളിൽ\nതിരക്ക് ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'വിവേക്, അടുത്ത ആഴ്ചയിലെ അവധിക്ക് ആലപ്പുഴയിൽ പോകാൻ പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'അമ്മൂ, ലോങ് വീക്കൻഡ് ആയതുകൊണ്ട് കായലിൽ നല്ല തിരക്ക് അനുഭവപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'തിരക്ക് കാരണം യാത്രാ സമയം കുറയുമോ?'), ('V', 'wide', 'ബോട്ടുകൾ ജെട്ടിയിൽ നിന്ന് മാറാൻ താമസിച്ചാൽ സമയത്തിൽ മാറ്റം വരാം.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയവും ക്രൂയിസിംഗ് സമയവും കൃത്യമായി വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, തിരക്കുള്ളപ്പോൾ കൃത്യമായ സമയം ചോദിക്കുന്നത് നല്ലതാണ്.')],
 'യാത്രാ സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='ലോങ് വീക്കൻഡുകളിൽ ആലപ്പുഴയിൽ നല്ല തിരക്കായിരിക്കും. യാത്രാ സമയം, റൂട്ട് എന്നിവയിൽ മാറ്റം വരാൻ സാധ്യതയുള്ളതിനാൽ മുൻകൂട്ടി ചോദിക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ യാത്രാ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Long weekends mean busy backwaters in Alleppey. Cruise timings and routes might vary due to the rush. Send this video to your travel partner and plan ahead.',
 cap_mg='Long weekend samayathu Alleppey-il nalla thirakku undakum. Timing, route okke munkootti chodichu manassilaakkuka. Ee video ningalude travel partner-nu ayachu kodukkuka.')

duo('snt261', 'summer_holiday', 'A', 'classroom', '3 കാര്യം: ഗൾഫ് സ്കൂൾ\nഅവധിക്ക് വരുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ആദർശേ, ഗൾഫിലെ സ്കൂൾ അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴയിൽ പോകാൻ പ്ലാൻ ഉണ്ട്.'), ('V', 'V', 'നിമ്മീ, ആ സമയത്ത് തിരക്ക് കൂടുമെന്നത് കൊണ്ട് 3 കാര്യങ്ങൾ പ്രത്യേകം ശ്രദ്ധിക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണെന്ന് ഒന്ന് പറഞ്ഞു തരാമോ?'), ('V', 'wide', 'ഒന്ന്, എത്ര കുട്ടികളുണ്ടെന്ന് പറഞ്ഞ് കുട്ടികളുടെ അളവിലുള്ള ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('V', 'V', 'രണ്ട്, ഓരോ ബോട്ടിന്റെയും ബെഡ്റൂം എണ്ണം വ്യത്യസ്തമായിരിക്കും, അത് നേരത്തെ ചോദിക്കണം.'), ('V', 'V', 'മൂന്ന്, ഭക്ഷണ മെനു എന്തായിരിക്കുമെന്ന് നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ലൈഫ് ജാക്കറ്റും റൂമും മെനുവും ചോദിച്ചു ഉറപ്പിക്കാം, അത് തന്നെ നല്ലത്.')],
 'കുട്ടികളുടെ സുരക്ഷയ്ക്ക്\nലൈഫ് ജാക്കറ്റ് ചോദിക്കൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='ഗൾഫ് സ്കൂൾ അവധിക്ക് നാട്ടിൽ എത്തുമ്പോൾ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്കുള്ള 3 ടിപ്സുകൾ. കുട്ടികളുടെ ലൈഫ് ജാക്കറ്റ്, ബെഡ്റൂം എണ്ണം, ഭക്ഷണ മെനു എന്നിവ മുൻകൂട്ടി ചോദിക്കുക. ഈ അവധിക്കാലം ആലപ്പുഴയിൽ ആഘോഷിക്കണ്ടേ?',
 cap_en="3 tips for those planning an Alleppey trip during Gulf school holidays. Always ask for kids' life jackets, number of bedrooms, and the food menu in advance. Ready for the vacation?",
 cap_mg='Gulf school holiday samayathu Alleppey yathra pokunnavarkku 3 tips. Kids life jacket, bedroom count, food menu okke munkootti chodichu urappikkanam. Vacation aagoshikkande?')

