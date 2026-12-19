# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd309', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി കാണാൻ പോകുമ്പോൾ\nഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'അജ്മലേ, ആഗസ്റ്റിലെ രണ്ടാം ശനിയാഴ്ച വള്ളംകളി കാണാൻ ആലപ്പുഴയിൽ പോകുന്നുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, വള്ളംകളി തീയതികളിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ട്, അത് ആദ്യം ഉറപ്പിക്കണം.'), ('A', 'A', 'അന്ന് ഹൗസ്ബോട്ട് യാത്രയിൽ എന്തെങ്കിലും മാറ്റം ഉണ്ടാവുമോ?'), ('V', 'wide', 'പുന്നമട കായലിൽ നിയന്ത്രണങ്ങൾ ഉള്ളതുകൊണ്ട് റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'നൂറടിയിൽ കൂടുതൽ നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ കാണാൻ നല്ല തിരക്കായിരിക്കും.'), ('A', 'wide', 'റൂട്ട് മാറുമോ എന്ന് ഞാൻ ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കട്ടെ.')],
 'വള്ളംകളി തീയതി\nഉറപ്പാക്കി യാത്ര പോകൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നവർ തീയതി കൃത്യമായി ഉറപ്പാക്കണം. ആ ദിവസങ്ങളിൽ ഹൗസ്ബോട്ട് റൂട്ടുകളിൽ മാറ്റമുണ്ടാകാൻ സാധ്യതയുള്ളതിനാൽ മുൻകൂട്ടി ചോദിക്കുക. വള്ളംകളി കാണാൻ പോകുന്നുണ്ടോ?',
 cap_en='Those going to see the Nehru Trophy Boat Race must confirm the date. Houseboat routes might change during those days, so ask in advance. Are you planning to watch the race?',
 cap_mg='Nehru Trophy vallamkali kaanaan pokunnavar thiyathi krithyamayi urappakkanam. Aa divasangalil houseboat route-ukalil maattamundaakan saadhyathayulla thinaal munkootti chodikkuka. Vallamkali kaanaan pokunundo?')

duo('snd310', 'festival_seeker', 'B', 'canal', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട് യാത്രയിൽ\nഅറിയേണ്ട കാര്യങ്ങൾ എന്തൊക്കെ?', [('A', 'wide', 'സുനിലേ, ഓണം അവധിക്ക് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് കിട്ടാൻ പ്രയാസമാണോ?'), ('V', 'V', 'പ്രിയേ, തിരക്കുള്ള സമയമാണ്, റൂട്ടുകളിലും സമയത്തിലും മാറ്റം വന്നേക്കാം.'), ('A', 'A', 'ഭക്ഷണവും മറ്റും നേരത്തെ പറഞ്ഞു വെക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'ഭക്ഷണക്രമം ഓരോ ബോട്ടിലും മാറും, അത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ചെക്ക് ഔട്ട് സമയം വൈകാൻ സാധ്യതയുണ്ടോ എന്നും നേരത്തെ അറിയണം.'), ('A', 'wide', 'എങ്കിൽ എല്ലാം ഒന്ന് എഴുതി ചോദിച്ചു ഉറപ്പിക്കുന്നത് തന്നെ നല്ലത്.')],
 'അവധി ദിവസങ്ങളിൽ\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഓണം പോലുള്ള ആഘോഷ ദിവസങ്ങളിൽ ആലപ്പുഴയിൽ വലിയ തിരക്കായിരിക്കും. ബോട്ടിലെ ഭക്ഷണവും സമയവും നേരത്തെ തന്നെ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. ഈ ഓണത്തിന് ആലപ്പുഴയിൽ വരുന്നുണ്ടോ?',
 cap_en='Alleppey will be very crowded during festivals like Onam. Confirm the food and timings on the boat in advance via WhatsApp. Are you coming to Alleppey this Onam?',
 cap_mg='Onam polulla aaghosha divasangalil Alleppey-il valiya thirakkairikkum. Boat-ile bhakshanavum samayavum nerathe thanne WhatsApp-il chodichu urappakkuka. Ee Onathinu Alleppey-il varunnundo?')

