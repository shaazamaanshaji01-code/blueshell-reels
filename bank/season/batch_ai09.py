# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd041', 'monsoon_lover', 'A', 'houseboat', 'മഴക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ\nപ്രശ്നം വരാറുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് യാത്ര ചെയ്യാൻ പലർക്കും പേടിയാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തുകൊണ്ടാണ് മഴയിൽ തടസ്സങ്ങൾ വരുന്നത്?'), ('A', 'A', 'കാലാവസ്ഥ മുൻകൂട്ടി അറിയാൻ ഐഎംഡി നോക്കുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കൂ.')],
 'മഴക്കാല യാത്രകൾ\nസുരക്ഷിതമാക്കാം.', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ കാലാവസ്ഥ നോക്കാൻ മറക്കരുത്. ഐഎംഡി പ്രവചനം മുൻകൂട്ടി പരിശോധിക്കുക.',
 cap_en='Always check the weather forecast from IMD before planning a monsoon trip to the backwaters.',
 cap_mg='Mazhakkalathu yathra cheyumbol aalukal alpam sradhikkuka. IMD forecast munkootti nokkuka.')

duo('snd042', 'winter_visitor', 'B', 'jetty', 'സീസൺ സമയത്ത് ജെട്ടിയിൽ\nഎത്തുമ്പോൾ തിരക്കാണോ?', [('A', 'wide', 'അജ്മലേ, സീസൺ സമയത്ത് ആളുകൾ വളരെ കൂടുതലാണ്.'), ('V', 'V', 'ഫാത്തിമാ, എന്തുകൊണ്ട് തിരക്ക് ഒഴിവാക്കാൻ പറ്റുന്നില്ല?'), ('A', 'A', 'മുൻകൂട്ടി ബുക്ക് ചെയ്ത് സമയം ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'തിരക്കേറിയ ദിവസങ്ങളിൽ\nജാഗ്രത പാലിക്കുക.', topics.CTAS['season'][0], theme='crm',
 cap_ml='തിരക്കേറിയ സീസണിൽ ജെട്ടിയിൽ എത്തുമ്പോൾ സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='During crowded seasons, always confirm timing details well in advance.',
 cap_mg='Theerakeriya seasonil jettynil ethumbol samayam munkootti chodichu manasvilakkuka.')

duo('snd043', 'festival_seeker', 'B', 'canal', 'വള്ളംകളി ദിവസത്തെ തീയതി\nമാറാൻ സാധ്യതയുണ്ടോ?', [('A', 'wide', 'സുനിലേ, ആഗസ്റ്റിലെ നെഹ്റു ട്രോഫി തീയതി മാറാറുണ്ട്.'), ('V', 'V', 'പ്രിയേ, എങ്ങനെയാണ് കൃത്യമായ തീയതി അറിയുക?'), ('A', 'A', 'ടൂറിസം പോർട്ടലിലെ പ്രഖ്യാപനം നോക്കണം.'), ('V', 'wide', 'ഔദ്യോഗിക അറിയിപ്പ് മാത്രം ആശ്രയിക്കുക.')],
 'തീയതികൾ മാറിപ്പോകാതെ\nശ്രദ്ധയോടെ നോക്കുക.', topics.CTAS['season'][1], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി തീയതി ചില വർഷങ്ങളിൽ മാറാറുണ്ട്. ഔദ്യോഗിക വെബ്സൈറ്റ് വഴി ഇത് പരിശോധിക്കുക.',
 cap_en='The Nehru Trophy date can change in some years. Always check official tourism announcements.',
 cap_mg='Nehru Trophy theeyathi sila varshangalil maararundu. ഔദ്യോഗിക site vazhi check cheyyuka.')

duo('snd045', 'long_weekend', 'A', 'balcony', 'ലോങ് വീക്കൻഡ് സമയത്ത്\nയാത്ര പോകാൻ നോക്കാറുണ്ടോ?', [('A', 'wide', 'വിവേക്, അവധി ദിവസങ്ങളിൽ വലിയ തിരക്ക് ഉണ്ടാകും.'), ('V', 'V', 'അമ്മൂ, റൂട്ടുകളും സമയവും മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കാര്യങ്ങൾ ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'അവധി ദിവസങ്ങളിൽ\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യുക.', topics.CTAS['season'][1], theme='crm',
 cap_ml='ലോങ് വീക്കൻഡ് ദിവസങ്ങളിൽ റൂട്ടുകളും സമയവും മാറിയേക്കാം. കൃത്യമായ വിവരം ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='During long weekends, routes and timings might change. Always get written confirmation.',
 cap_mg='Long weekend divasangalil routukalum samayavum maariyeakam. Vivaram munkootti edukkuka.')

duo('snt046', 'festival_seeker', 'B', 'houseboat', '3 കാര്യം: ഫെസ്റ്റിവൽ\nസീസൺ യാത്ര ചെയ്യുമ്പോൾ', [('A', 'wide', 'ബൈജൂ, ഫെസ്റ്റിവൽ ദിവസങ്ങളിൽ തിരക്ക് വളരെ കൂടുതലാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെ കാര്യങ്ങൾ നമ്മൾ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'തീയതിയും സമയവും റൂട്ടും മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'ഫെസ്റ്റിവൽ യാത്രകൾ\nസുരക്ഷിതമായി ആസൂത്രണം ചെയ്യുക.', topics.CTAS['season'][1], theme='tip',
 cap_ml='ഫെസ്റ്റിവൽ സീസണിൽ യാത്ര ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind when traveling during festival seasons. Send this to a friend.',
 cap_mg='Festival seasonil yathra cheyumbol ee moonu karyangal sradhikkuka. Koottukaranu ayachu kodukkuka.')

