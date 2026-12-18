# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd279', 'monsoon_lover', 'A', 'houseboat', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്രയിൽ\nമഴ ഉറപ്പാണോ?', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ മഴ ഉണ്ടാകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, മഴ പെയ്യുമോ എന്ന് ആർക്കും ഉറപ്പ് പറയാൻ പറ്റില്ല, അത് പ്രകൃതിയല്ലേ.'), ('A', 'A', 'അപ്പോ യാത്രയ്ക്ക് മുൻപ് എങ്ങനെ അറിയാൻ പറ്റും?'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഐഎംഡി വെബ്സൈറ്റിൽ കാലാവസ്ഥാ പ്രവചനം നോക്കുന്നത് നല്ലതാണ്.'), ('V', 'V', 'മഴ ഉള്ളപ്പോൾ കായലിന്റെ ഭംഗി വേറെ തന്നെയാണ്, പക്ഷേ മുൻകൂട്ടി ചെക്ക് ചെയ്യണം.'), ('A', 'wide', 'ശരിയാണ്, ഐഎംഡി പോർട്ടൽ നോക്കി ഒരു തീരുമാനം എടുക്കാം.')],
 'കാലാവസ്ഥ നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര മഴക്കാലത്ത് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കാലാവസ്ഥാ പ്രവചനം മുൻകൂട്ടി നോക്കുന്നത് യാത്ര സുഗമമാക്കും. മഴക്കാലത്തെ കായൽ ഭംഗി ആസ്വദിക്കാൻ തയ്യാറാണോ?',
 cap_en='Planning a houseboat trip in Alleppey during monsoon? Always check the IMD weather forecast before you start. Are you ready for the backwater rains?',
 cap_mg='Alleppey houseboat yathra mazhakkalathu plan cheyyumpol weather check cheyyanam. IMD forecast nokki yathra thudangoo. Mazhakkalam ishtamaano?')

duo('snd280', 'winter_visitor', 'B', 'jetty', 'ക്രിസ്മസ് ന്യൂഇയർ പ്ലാനിംഗ്\nഇപ്പോഴേ തുടങ്ങണോ?', [('A', 'wide', 'അജ്മലേ, ക്രിസ്മസ് സമയത്ത് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് കിട്ടാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'ഫാത്തിമാ, ഡിസംബർ മാസത്തിൽ വലിയ തിരക്കായിരിക്കും, ഇപ്പോഴേ പ്ലാൻ ചെയ്തില്ലെങ്കിൽ പെട്ടുപോകും.'), ('A', 'A', 'അതെയോ, അന്ന് എന്തെങ്കിലും മാറ്റങ്ങൾ ഉണ്ടാകുമോ?'), ('V', 'wide', 'തിരക്കുള്ള ദിവസങ്ങളിൽ റൂട്ടും സമയവും മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങുന്നത് പിൽക്കാലത്ത് ഉപകരിക്കും.'), ('A', 'wide', 'എങ്കിൽ ഇപ്പോൾ തന്നെ കാര്യങ്ങൾ ചോദിച്ച് ഉറപ്പിക്കാം.')],
 'തിരക്കുള്ള സീസണിൽ\nനേരത്തെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ക്രിസ്മസ് ന്യൂഇയർ സമയത്ത് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? തിരക്കുള്ള സീസണായതുകൊണ്ട് മുൻകൂട്ടി കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. പ്ലാനിംഗ് ഇപ്പോഴേ തുടങ്ങൂ.',
 cap_en='Planning an Alleppey houseboat trip for Christmas or New Year? It gets very busy, so plan early and get all details in writing. Have you started planning?',
 cap_mg='Christmas New Year samayathu Alleppey houseboat trip plan cheyyunnundo? Thirakkulla season aayahtu kondu munnkootti ellam chodhichu manassilaakkoo. Planning thudangiyillai?')

duo('snd282', 'long_weekend', 'A', 'railway', 'ലോങ് വീക്കൻഡ് സമയത്ത്\nറൂട്ട് മാറുമോ?', [('A', 'wide', 'ദിനേശേ, അവധി ദിവസങ്ങളിൽ ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വലിയ തിരക്കുണ്ടാകുമോ?'), ('V', 'V', 'ഷീബേ, ലോങ് വീക്കൻഡുകളിൽ കായലിൽ ബോട്ടുകൾ കൂടുതലായിരിക്കും.'), ('A', 'A', 'അപ്പോൾ നമ്മൾ പോകുന്ന റൂട്ട് മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'തിരക്ക് കാരണം ചിലപ്പോൾ റൂട്ടിലോ സമയത്തോ മാറ്റങ്ങൾ വരാം.'), ('V', 'V', 'ഏതൊക്കെ സ്ഥലങ്ങൾ കാണാൻ പറ്റുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, എഴുതി വാങ്ങിയാൽ പിന്നീട് കൺഫ്യൂഷൻ ഉണ്ടാവില്ലല്ലോ.')],
 'റൂട്ടും സമയവും\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ലോങ് വീക്കൻഡ് അവധി ദിവസങ്ങളിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ ശ്രദ്ധിക്കാൻ. തിരക്ക് കാരണം റൂട്ടുകളിൽ മാറ്റം വന്നേക്കാം, അത് മുൻകൂട്ടി ചോദിക്കുക. നിങ്ങൾ എപ്പോഴാണ് വരുന്നത്?',
 cap_en='Going for a houseboat trip during a long weekend? Routes and timings might change due to the rush, so get details in writing. When is your next trip?',
 cap_mg='Long weekend samayathu Alleppey houseboat yathra pokunnavar shradhikkan. Thirakku karanam route maaramo ennu munnkootti chodhikkuka. Next trip eppozha?')
