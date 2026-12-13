# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd184', 'monsoon_lover', 'A', 'veranda', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് വേണ്ട എന്ന് \nആരു പറഞ്ഞു?', [('A', 'wide', 'ബാലാ, മഴയുള്ളപ്പോൾ ഹൗസ്ബോട്ട് യാത്ര സുരക്ഷിതമല്ല എന്ന് പലരും പറയുന്നുണ്ട്.'), ('V', 'V', 'ശാന്തേ, അതൊക്കെ വെറുതെയാണ് മഴ നനയാതെ കായൽ ഭംഗി കാണാൻ ഇതിലും നല്ല വഴിയില്ല.'), ('A', 'A', 'കാലാവസ്ഥ അറിയാൻ ഐഎംഡി വെബ്സൈറ്റ് നോക്കി പ്ലാൻ ചെയ്താൽ മതി.'), ('V', 'wide', 'മഴ ആസ്വദിക്കാൻ ആഗ്രഹമുള്ളവർക്ക് ഈ സമയം തിരഞ്ഞെടുക്കാം.')],
 'കാലാവസ്ഥ നോക്കി \nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്തെ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയുടെ പ്രത്യേകതകൾ അറിയാം. കൃത്യമായ പ്ലാനിംഗ് ഉണ്ടെങ്കിൽ മഴ ഒരു തടസ്സമല്ല. യാത്രക്ക് മുൻപ് കാലാവസ്ഥ പരിശോധിക്കാൻ മറക്കരുത്.',
 cap_en='Experience the beauty of Alleppey backwaters in monsoon. Plan your houseboat trip by checking the weather forecast in advance. Is monsoon your favorite time for travel?',
 cap_mg='Mazhakkalathu houseboat yathra poyalo? Weather check cheythittu plan cheyyunathaanu nallathu. Monsoon yathra ishtamulla raale tag cheyyu.')

duo('snd186', 'festival_seeker', 'A', 'canal', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട്: \nഅറിയേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'സുനിലേ, ഓണത്തിന് ആലപ്പുഴയിൽ വരാൻ പ്ലാൻ ഉണ്ട് അന്ന് ഹൗസ്ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും കിട്ടും പക്ഷെ തിരക്ക് കാരണം റൂട്ടുകളിൽ മാറ്റം വന്നേക്കാം.'), ('A', 'A', 'ഭക്ഷണവും എസി സമയവും ഒക്കെ ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കിയ ശേഷം ബുക്ക് ചെയ്യുക.')],
 'ഓണം യാത്രകൾക്ക് \nവിവരങ്ങൾ ചോദിച്ചുറപ്പിക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഓരോ ബോട്ടിലെയും മാറ്റങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഇത്തവണത്തെ ഓണം കായലിലാണോ?',
 cap_en='Planning a houseboat trip during Onam? Routes and timings might change due to the festival rush. Always ask for details in writing. Who are you visiting with this Onam?',
 cap_mg='Onam samayathu Alleppey houseboat yathra plan cheyyunnundel ee karyangal sradhikkuka. Details ellam WhatsApp-il chodichu urappikkaam. Are you ready for Onam?')

duo('snd187', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി കാണാൻ പോകുമ്പോൾ \nഈ തീയതി ശ്രദ്ധിക്കണം', [('A', 'wide', 'അജ്മലേ, ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ച വള്ളംകളി കാണാൻ പോകാൻ പ്ലാൻ ഉണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, തീയതിയിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ട് അതുകൊണ്ട് ഔദ്യോഗിക വിവരം നോക്കണം.'), ('A', 'A', 'നൂറ് അടിയിൽ കൂടുതൽ നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ കാണാൻ നല്ല തിരക്കായിരിക്കും.'), ('V', 'wide', 'യാത്രാ സമയവും റൂട്ടും ആ ദിവസം മാറുമോ എന്ന് നേരത്തെ ചോദിക്കണം.')],
 'വള്ളംകളി തീയതി \nനേരത്തെ പരിശോധിക്കൂ', topics.CTAS['season'][1], theme='new',
 cap_ml='ആലപ്പുഴ നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നവർ ശ്രദ്ധിക്കാൻ. ഔദ്യോഗിക വെബ്സൈറ്റിൽ തീയതി പരിശോധിച്ച ശേഷം യാത്ര പ്ലാൻ ചെയ്യുക. നിങ്ങൾ വള്ളംകളി നേരിട്ട് കണ്ടിട്ടുണ്ടോ?',
 cap_en='Planning to watch the Nehru Trophy Boat Race? Dates can change, so check official announcements before booking. Tag someone who loves snake boat races!',
 cap_mg='Nehru Trophy vallamkali kaanan pokunnavar ee karyangal sradhikkuka. Official date check cheythittu yathra plan cheyyu. Share this with a boat race lover.')
