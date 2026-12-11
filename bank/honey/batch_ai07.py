# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd030', 'newly_married', 'A', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത കിട്ടുമോ?\nഅത് ബോട്ടിൽ എങ്ങനെ അറിയാം?', [('A', 'wide', 'ബൈജൂ, നമ്മൾ മാത്രം ഉള്ള ബോട്ട് ആണോ എന്ന് ആദ്യം ചോദിക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, മറ്റു യാത്രക്കാർ കൂടെ ഉണ്ടാകുമോ?'), ('A', 'A', 'ഇക്കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്തുക.'), ('V', 'wide', 'സ്വകാര്യത ചോദിച്ചറിയുക.')],
 'സ്വകാര്യത പ്രധാനം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സ്വകാര്യതയെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. ബോട്ടിൽ വേറെ ആളുകൾ ഉണ്ടോ എന്ന് മുൻകൂട്ടി അറിയുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't forget to ask about privacy when planning a honeymoon trip. Know in advance if there are other people on the boat. Send this to your friends.",
 cap_mg='Honeymoon yatra plan cheyyumbol privacy-ye kurchu chodikkan marakkaruth. Boat-il vere alukal undo ennu munkutti ariyu. Ningalude friends-inu ithu ayachu kodukku.')

duo('hnd033', 'nri_couple', 'B', 'balcony', 'മുറിയിലെ എസി\nഎത്ര സമയം പ്രവർത്തിക്കും?', [('A', 'wide', 'വിവേക്, യാത്രയ്ക്കിടയിൽ എസി എപ്പോൾ പ്രവർത്തിക്കും?'), ('V', 'V', 'അമ്മൂ, സമയം എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('A', 'A', 'ബോട്ടുകൾ അനുസരിച്ച് ഇത് മാറാറുണ്ട്.'), ('V', 'wide', 'ചോദിച്ച് വ്യക്തത വരുത്തുക.')],
 'എസി സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ബോട്ടിലെ മുറിയിൽ എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ ഇത് ചോദിച്ച് ഉറപ്പാക്കുക. പ്രവാസികളായ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC operating time in boat rooms may vary for each boat. Confirm this by asking on WhatsApp. Send this to your NRI friends.',
 cap_mg='Boat-ile room-il AC pravarthikkunna samayam oru boat-inum vyathyasappedam. Whatsapp-il ithu chodichu urappakkuka. Pravasikalaya kuttukarkku ithu ayachu kodukku.')

duo('hnd035', 'newly_married', 'A', 'homestay', 'ശാന്തമായ നിമിഷങ്ങൾ\nയാത്രയിൽ കിട്ടുമോ?', [('A', 'wide', 'ജോമോനേ, തിരക്കുകളിൽ നിന്ന് മാറി കുറച്ച് സമയം.'), ('V', 'V', 'ടീനേ, യാത്രയിൽ വെറുതെ ഇരിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ശാന്തമായ സ്റ്റോപ്പുകൾ ഓരോ ബോട്ടിനും മാറും.'), ('V', 'wide', 'ഇത് മുൻകൂട്ടി ചോദിക്കുക.')],
 'ശാന്തമായ യാത്ര\nചോദിച്ച് അറിയുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='തിരക്കുകളിൽ നിന്ന് മാറി കുറച്ചു സമയം ശാന്തമായി ഇരിക്കാൻ ആഗ്രഹമുണ്ടോ? സ്റ്റോപ്പുകളെക്കുറിച്ചും സമയത്തെക്കുറിച്ചും ചോദിക്കുക. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to sit peacefully away from the rush? Ask about stops and timings. Send this to your friends.',
 cap_mg='Thirakkukalil ninnu mari kurachu samayam shanthamayi irikkan agrahamundo? Stop-ukale kurichum samayathe kurichum chodikku. Ithu kuttukarkku ayachu kodukku.')
