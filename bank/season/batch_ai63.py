# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd305', 'long_weekend', 'A', 'office', 'ലോങ് വീക്കൻഡ് യാത്രയാണോ?\nറൂട്ട് ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'രാഹുലേ, അടുത്ത ആഴ്ച ലോങ് വീക്കൻഡ് ആണ്, ആലപ്പുഴ ഹൗസ്ബോട്ട് പോയാലോ?'), ('V', 'V', 'നേഹേ, നല്ല കാര്യമാണ്, പക്ഷേ തിരക്കുള്ള ദിവസങ്ങളിൽ ചില മാറ്റങ്ങൾ വന്നേക്കാം.'), ('A', 'A', 'റൂട്ടിലും സമയത്തിലും മാറ്റം വരുമെന്നാണോ പറയുന്നത്?'), ('V', 'wide', 'അതെ, തിരക്ക് കാരണം ബോട്ട് റൂട്ടും സമയവും മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഏതൊക്കെ റൂട്ടിലൂടെ പോകുമെന്ന് ബുക്കിംഗിന് മുൻപ് എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, വാട്സാപ്പിൽ തന്നെ ഈ കാര്യങ്ങൾ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'വിശദാംശങ്ങൾ എപ്പോഴും\nഎഴുതി വാങ്ങുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='ലോങ് വീക്കൻഡ് സമയങ്ങളിൽ ആലപ്പുഴയിൽ നല്ല തിരക്ക് ഉണ്ടാവാറുണ്ട്. ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ടിനെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en="Alleppey can be crowded during long weekends. Don't forget to ask about the specific route when booking your houseboat. When is your next trip?",
 cap_mg='Long weekend samayangalil Alleppey nalla thirakku undakum. Houseboat book cheyyumbol route chodhikkan marakkalle. Adutha yathra eppozha?')

duo('snt307', 'winter_visitor', 'B', 'railway', '3 കാര്യം: ഒക്ടോബർ-മാർച്ച്\nസമയത്ത് യാത്ര ചെയ്യുമ്പോൾ', [('A', 'wide', 'ദിനേശേ, ഒക്ടോബർ മുതൽ മാർച്ച് വരെയാണ് ആലപ്പുഴയിൽ ഏറ്റവും തിരക്കുള്ള സമയം അല്ലേ?'), ('V', 'V', 'ഷീബേ, അതെ, ഈ സമയത്ത് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ആദ്യത്തെ കാര്യം എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഒന്ന്, ബോട്ട് ബുക്കിംഗ് നേരത്തെ ചെയ്യുക, രണ്ട്, ചെക്ക് ഇൻ സമയം ഉറപ്പിക്കുക.'), ('V', 'V', 'മൂന്ന്, എസി പ്രവർത്തിക്കുന്ന സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ശരിയാണ്, തിരക്കുള്ള സമയം ആയതുകൊണ്ട് ഇതെല്ലാം അറിഞ്ഞിരിക്കണം.')],
 'തിരക്കുള്ള സീസൺ\nപ്ലാനിംഗ് നിർബന്ധം', topics.CTAS['season'][0], theme='tip',
 cap_ml='ഒക്ടോബർ മുതൽ മാർച്ച് വരെ ആലപ്പുഴയിൽ വലിയ തിരക്കായിരിക്കും. ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='October to March is peak season in Alleppey. Keep these 3 things in mind while booking your houseboat trip. When is your next visit planned?',
 cap_mg='October muthal March vare Alleppey peak season aanu. Houseboat book cheyyumbol ee 3 karyangal sradhikkuka. Ningalude adutha yathra eppozha?')

