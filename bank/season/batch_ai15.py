# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd069', 'monsoon_lover', 'A', 'canal', 'മഴക്കാലത്ത് കാലാവസ്ഥ അറിയാമോ?', [('A', 'wide', 'സുനിലേ, മഴക്കാലത്ത് യാത്ര ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർ ഉണ്ടോ?'), ('V', 'V', 'പ്രിയേ, ഈ സമയത്ത് മഴ എപ്പോഴും പെയ്യുമെന്ന് പറയാമോ?'), ('A', 'A', 'കാലാവസ്ഥ വകുപ്പിന്റെ പ്രവചനം നോക്കണമല്ലോ.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് മഴയുടെ അവസ്ഥ പരിശോധിക്കുക.')],
 'മഴക്കാല യാത്രാ വേളയിൽ\nകാലാവസ്ഥ നോക്കുക', topics.CTAS['season'][1], theme='new',
 cap_ml='മഴക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ കാലാവസ്ഥ എങ്ങനെയാണെന്ന് മുൻകൂട്ടി അറിയാൻ ശ്രദ്ധിക്കുക. കൃത്യമായ പ്രവചനങ്ങൾ നോക്കി മാത്രം യാത്ര മാറ്റിവെക്കുകയോ ഉറപ്പിക്കുകയോ ചെയ്യുക.',
 cap_en='Check weather forecasts before planning monsoon trips. Always stay updated with reliable predictions.',
 cap_mg='Mazhakalathu yatra cheyumbol kalavastha enganeyanennu munkooti ariyuka. Prathyekam sradhikkuka.')

duo('snd070', 'summer_holiday', 'A', 'jetty', 'സീസൺ സമയത്ത് തിരക്ക് കൂടുമോ?', [('A', 'wide', 'അജ്മലേ, അവധി ദിവസങ്ങളിൽ ജെട്ടിയിൽ വലിയ തിരക്കാണ്.'), ('V', 'V', 'ഫാത്തിമാ, ഈ സമയത്ത് റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഓരോ ദിവസവും സാഹചര്യങ്ങൾ മാറിവരാം.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'തിരക്കേറിയ സീസണിൽ\nഎല്ലാം ചോദിച്ചറിയുക', topics.CTAS['season'][1], theme='crm',
 cap_ml='സീസൺ സമയത്ത് ജെട്ടികളിലും ബോട്ട് യാത്രകളിലും വലിയ തിരക്ക് അനുഭവപ്പെടാറുണ്ട്. അതിനാൽ സമയക്രമങ്ങളും റൂട്ടുകളും നേരത്തെ തന്നെ ചോദിച്ച് മനസ്സിലാക്കുക.',
 cap_en='Peak seasons can get very busy at jetties. Always check timings and routes in advance.',
 cap_mg='Season samayathu jettykalsil valiya thirakku varam. Timingsum routesum munkooti chodhichariyyuka.')

duo('snt071', 'long_weekend', 'B', 'homestay', '3 കാര്യം: ലോങ് വീക്കൻഡ് യാത്ര', [('A', 'wide', 'ജോമോനേ, നീണ്ട അവധി ദിവസങ്ങളിൽ യാത്ര പോകുന്നുണ്ടോ?'), ('V', 'V', 'ടീനേ, ഈ സമയത്ത് തിരക്ക് കാരണം ബുദ്ധിമുട്ട് ഉണ്ടാകാമോ?'), ('A', 'A', 'മുൻകൂട്ടി ബുക്ക് ചെയ്ത് കാര്യങ്ങൾ ഉറപ്പാക്കുക.'), ('V', 'wide', 'വ്യവസ്ഥകൾ എഴുതി വാങ്ങി സൂക്ഷിക്കുന്നത് നല്ലതാണ്.')],
 'ലോങ് വീക്കൻഡ് യാത്രകൾക്ക്\nമുൻകരുതൽ വേണം', topics.CTAS['season'][1], theme='tip',
 cap_ml='ലോങ് വീക്കൻഡ് സമയത്ത് യാത്ര ചെയ്യുമ്പോൾ തിരക്ക് കൂടുതലായിരിക്കും. അതിനാൽ ആവശ്യമായ കാര്യങ്ങൾ നേരത്തെ തന്നെ പ്ലാൻ ചെയ്ത് ഉറപ്പാക്കുക.',
 cap_en='Long weekends bring heavy crowds. Plan ahead and get all details confirmed in writing.',
 cap_mg='Long weekend samayathu yatra cheyumbol thirakku kooduthalayirikum. Karyangal munkooti sradhikkuka.')

duo('snd073', 'monsoon_lover', 'B', 'houseboat', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര?', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് കായലിലൂടെയുള്ള യാത്ര സുഖകരമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ റൂട്ടുകളും സമയവും മാറാൻ ഇടയുണ്ടോ?'), ('A', 'A', 'ദിവസത്തിനനുസരിച്ച് മാറ്റങ്ങൾ വരാം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.')],
 'മഴക്കാല യാത്രാ വിവരങ്ങൾ\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['season'][1], theme='crm',
 cap_ml='മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ റൂട്ടുകളും സമയങ്ങളും വ്യത്യാസപ്പെടാം. കൃത്യമായ വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കാൻ ശ്രദ്ധിക്കുക.',
 cap_en='Monsoon houseboat trips are unique, but routes and timings can vary. Always check details.',
 cap_mg='Mazhakalathu houseboat yatra cheyumbol routesum timingsum vyathyasappedaam. Sradhichu manasilakkuka.')

