# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd324', 'online_booker', 'A', 'houseboat', 'ബോട്ടിൽ എസി രാത്രി മാത്രം ആണോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ എസി രാത്രി മാത്രം ആണോ കിട്ടുക?'), ('V', 'V', 'ലക്ഷ്മീ, പല ബോട്ടിലും രാത്രി മാത്രമേ എസി പ്രവർത്തിക്കൂ.'), ('A', 'A', 'പകൽ സമയത്ത് എസി കിട്ടില്ലേ?'), ('V', 'wide', 'ജനറേറ്റർ ഉപയോഗിക്കുന്നതിനാൽ പകൽ ലഭിക്കില്ല.'), ('V', 'V', 'എസി പ്രവർത്തിക്കുന്ന സമയം ബുക്കിംഗിന് മുൻപ് ചോദിക്കൂ.'), ('A', 'wide', 'ഞാൻ ഇത് വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'എസി സമയം മുൻകൂട്ടി ചോദിക്കുക.\nഎഴുതി വാങ്ങി സൂക്ഷിക്കുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ എസി എപ്പോൾ കിട്ടും എന്ന് ബുക്ക് ചെയ്യും മുൻപ് ചോദിക്കണം. കൃത്യമായ സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഇത് യാത്രക്കാർ അറിഞ്ഞിരിക്കേണ്ട കാര്യമാണ്.',
 cap_en='Ask about AC timings before booking your houseboat. Get the exact hours in writing on WhatsApp. This is something every traveler should know.',
 cap_mg='Houseboat-il AC eppol kittum ennu book cheyyum munpu chodikkanam. Kuthya samayam WhatsApp-il ezhuthi vanguka. Ith yatrakaar arinjirikkanam.')

duo('ckd327', 'avoid_surprises', 'A', 'sunset', 'രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട് ഓടുമോ?', [('A', 'wide', 'ലിജോ, രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട് വെള്ളത്തിലൂടെ സഞ്ചരിക്കുമോ?'), ('V', 'V', 'രശ്മീ, ഇല്ല, രാത്രി ഹൗസ്ബോട്ട് കരയിൽ നിർത്തിയിടും.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് ബോട്ട് രാത്രി ഓടാത്തത്?'), ('V', 'wide', 'രാത്രി മീൻപിടിക്കാൻ വലയിടുന്നതിനാൽ സർക്കാർ നിയമമുണ്ട്.'), ('V', 'V', 'ഏത് സമയം വരെ ക്രൂയിസ് ഉണ്ടെന്ന് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഞാൻ യാത്രാ സമയങ്ങൾ നേരത്തെ തന്നെ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'രാത്രിയിൽ ബോട്ട് സഞ്ചരിക്കില്ല.\nയാത്രാ സമയം മുൻകൂട്ടി ചോദിക്കുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട് ഓടുമെന്നാണ് പലരും കരുതുന്നത്. എന്നാൽ രാത്രി ബോട്ട് കരയിൽ നിർത്തിയിടും. ക്രൂയിസ് സമയം എത്രയെന്ന് മുൻകൂട്ടി ചോദിക്കുക.',
 cap_en='Many think houseboats cruise all night. But boats are parked at night. Ask in advance about the exact cruising hours.',
 cap_mg='Rathri muzhuvan houseboat odum ennaanu palarum karuthunnu. Ennal rathri boat karayil nirthiyidum. Cruise samayam ethrayennu munkootti chodikkuka.')
