# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd381', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി കാണാൻ\nഎപ്പോഴാണ് പോകേണ്ടത്?', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴയിലെ വള്ളംകളി കാണാൻ ഏത് ദിവസമാണ് എത്തേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ ആഗസ്റ്റ് മാസത്തിലെ രണ്ടാം ശനിയാഴ്ചയാണ് നെഹ്റു ട്രോഫി നടക്കുന്നത്.'), ('A', 'A', 'തീയതിയിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, ഓരോ വർഷവും തീയതി മാറാം. അതുകൊണ്ട് ഔദ്യോഗിക അറിയിപ്പ് നോക്കണം.'), ('V', 'V', 'നൂറ് അടിയിലധികം നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ അന്ന് പുന്നമട കായലിൽ ഉണ്ടാകും.'), ('A', 'wide', 'തീയതി ഉറപ്പിച്ചിട്ട് വേണം ഇനി വണ്ടി ബുക്ക് ചെയ്യാൻ.')],
 'വള്ളംകളി തീയതി\nഉറപ്പാക്കിയിട്ട് ഇറങ്ങുക', topics.CTAS['season'][0], theme='new',
 cap_ml='ആലപ്പുഴയിലെ നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ ആഗ്രഹമുണ്ടോ? തീയതിയും സമയവും ശ്രദ്ധിക്കുക. കൂടുതൽ അറിയാൻ സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Want to watch the legendary Nehru Trophy Boat Race? Make sure to check the dates. Comment SEASON to know more.',
 cap_mg='Alleppey Nehru Trophy vallamkali kanan agrahamundo? Thiyathi sradhikkyuka. Kooduthal ariyan SEASON ennu comment cheyyu.')

duo('snd382', 'summer_holiday', 'B', 'canal', 'സമ്മർ സീസണിൽ\nഎസി സമയം ചോദിക്കണോ?', [('A', 'wide', 'സുനിലേ, വേനൽക്കാലത്ത് ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എസി എപ്പോഴൊക്കെ കിട്ടും?'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിലും എസി പ്രവർത്തിക്കുന്ന സമയം വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'അത് നേരത്തെ ചോദിച്ചാൽ പറഞ്ഞു തരുമോ?'), ('V', 'wide', 'തീർച്ചയായും. രാത്രി മാത്രം മതിയോ അതോ പകലും വേണോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'എത്ര സമയം എസി കിട്ടുമെന്ന് വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കണം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, ചൂട് കൂടുന്നതുകൊണ്ട് ഉറപ്പായും ചോദിക്കണം.')],
 'എസി സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='വേനൽക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എസി സമയം ചോദിക്കാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't forget to confirm the AC timings before booking your summer houseboat trip. Comment SEASON for info.",
 cap_mg='Summer seasonil houseboat pokumbol AC samayam chodikkan marakkalle. Kooduthal ariyan SEASON ennu comment cheyyu.')

duo('snd383', 'long_weekend', 'A', 'office', 'ലോങ് വീക്കൻഡിൽ റൂട്ട്\nമാറാൻ സാധ്യതയുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, അടുത്ത ആഴ്ച അവധിക്ക് ആലപ്പുഴയിൽ പോയാൽ പഴയ റൂട്ട് കിട്ടുമോ?'), ('V', 'V', 'നേഹേ, തിരക്കുള്ള ദിവസങ്ങളിൽ ചിലപ്പോൾ ബോട്ടുകളുടെ റൂട്ടിൽ മാറ്റം വരാം.'), ('A', 'A', 'അതെന്തുകൊണ്ടാണ് അങ്ങനെ സംഭവിക്കുന്നത്?'), ('V', 'wide', 'കായലിൽ ബോട്ടുകൾ കൂടുമ്പോൾ ട്രാഫിക് നിയന്ത്രണങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഏതൊക്കെ സ്ഥലങ്ങളിൽ പോകാൻ പറ്റുമെന്ന് ബോട്ടുകാരോട് ചോദിച്ച് മനസ്സിലാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, തിരക്കുള്ളപ്പോൾ അത് നേരത്തെ ചോദിക്കുന്നതാണ് നല്ലത്.')],
 'തിരക്കുള്ളപ്പോൾ റൂട്ട്\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ലോങ് വീക്കൻഡ് അവധിക്ക് ആലപ്പുഴയിലേക്ക് വരുന്നുണ്ടോ? റൂട്ടിലെ മാറ്റങ്ങൾ ശ്രദ്ധിക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ ട്രാവൽ പാർട്ണർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a long weekend trip to Alleppey? Be aware of route changes. Send this to your travel partner.',
 cap_mg='Long weekend Alleppey yathra plan undo? Route mattangal sradhikkyuka. Ee video ninde travel partner-nu ayachu kodukku.')
