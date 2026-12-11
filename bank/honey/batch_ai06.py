# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd024', 'newly_married', 'A', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ മുറി അറിയാൻ\nഎന്തൊക്കെ ചോദിക്കണം?\nഇത് ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'ബൈജൂ, മുറിയുടെ വിവരങ്ങൾ തരുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('A', 'A', 'അല്ല, ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കൂ.')],
 'കൃത്യമായി ചോദിക്കുക.\nവാട്സാപ്പിൽ എഴുതി വാങ്ങുക.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ മുറിയെക്കുറിച്ച് എന്തൊക്കെ ചോദിക്കണം എന്ന് അറിയാമോ? ഓരോ ബോട്ടിന്റെയും വിവരങ്ങൾ വ്യത്യസ്തമായിരിക്കും. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക.',
 cap_en='Want to know what to ask about the room for your honeymoon trip? Details vary by boat. Always check on WhatsApp.',
 cap_mg='Honeymoon yatrayil muriyokke engane ariyanam? Ovvoru bottum vyathyasthamanu. WhatsAppil chodichu urappakku.')

duo('hnd025', 'surprise_planner', 'B', 'jetty', 'കേക്ക് കരുതാമെന്ന് കരുതിയോ?\nആരാണ് തരുന്നതെന്ന്\nചോദിച്ചോ?', [('A', 'wide', 'അജ്മലേ, കേക്ക് ഒക്കെ കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓപ്പറേറ്റർ തരുമോ എന്ന് നോക്കണം.'), ('A', 'A', 'എല്ലാവരും തരുമെന്നില്ല.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ചോദിച്ചു മനസ്സിലാക്കുക.\nഎല്ലാം വ്യക്തമായി അറിയുക.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യുമ്പോൾ ഓപ്പറേറ്ററോട് ചോദിക്കാൻ മറക്കരുത്. എല്ലാ ബോട്ടിലും ഇത് കിട്ടണമെന്നില്ല. വാട്സാപ്പിൽ ചോദിക്കുക.',
 cap_en="Planning a surprise cake? Don't forget to ask the operator first. It may not be available on all boats.",
 cap_mg='Surprise cake plan cheyyumpol operatorod chodikkan marakkanda. Ella bottilum kittanamennilla. WhatsAppil chodikku.')

duo('hnd026', 'budget_couple', 'B', 'canal', 'യാത്രയിലെ കാഴ്ചകൾ\nഎല്ലാം ഒന്നാണോ?\nഇത് അറിഞ്ഞിരിക്കുക.', [('A', 'wide', 'സുനിലേ, എല്ലാ റൂട്ടും ഒരേപോലെയാണോ?'), ('V', 'V', 'പ്രിയേ, അല്ല, ബോട്ടിനനുസരിച്ച് മാറും.'), ('A', 'A', 'സമയം വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'ചോദിച്ചു വ്യക്തത വരുത്തുക.')],
 'റൂട്ടും സമയവും\nമാറാം.', topics.CTAS['honey'][0], theme='new',
 cap_ml='യാത്രയിലെ റൂട്ടും സമയവും ഓരോ ബോട്ട് അനുസരിച്ച് മാറാറുണ്ട്. യാത്ര പോകുന്നതിന് മുൻപ് ചോദിച്ച് ഉറപ്പാക്കുക.',
 cap_en='Routes and timings can vary depending on the boat. Always check and confirm before you travel.',
 cap_mg='Yathrayile routum samayavum ovvoru boat anusarichu maararundu. Yathra pokunnatin munpu chodichu urappakku.')

duo('hnd027', 'nri_couple', 'B', 'balcony', 'എസി പ്രവർത്തിക്കുന്ന സമയം\nഎത്രയെന്ന്\nഅറിയാമോ?', [('A', 'wide', 'വിവേക്, എസി എപ്പോഴും കിട്ടുമോ?'), ('V', 'V', 'അമ്മൂ, സമയം ഓരോ ബോട്ടിനും മാറും.'), ('A', 'A', 'ചിലയിടത്ത് സമയപരിധി ഉണ്ട്.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചു ചോദിക്കുക.')],
 'എസി സമയം\nചോദിച്ചു മനസ്സിലാക്കുക.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='എസി പ്രവർത്തിക്കുന്ന സമയം എല്ലാ ബോട്ടിലും ഒരേപോലെ ആകണമെന്നില്ല. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='AC operating hours might not be the same on all boats. Ask and confirm before finalizing.',
 cap_mg='AC pravartikkunna samayam ella bottilum orupole aakanamennilla. Book cheyyunnatin munpu chodichu manassilakku.')

duo('hnd028', 'anniversary_couple', 'B', 'sunset', 'സൂര്യൻ മറയുന്ന കാഴ്ച\nഎവിടെയാണ്\nകാണാൻ പറ്റുക?', [('A', 'wide', 'ലിജോ, കാഴ്ച എപ്പോൾ കാണാം?'), ('V', 'V', 'രശ്മീ, സമയം കാലാവസ്ഥയെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'എല്ലാ ദിവസവും ഒരേപോലെയല്ല.'), ('V', 'wide', 'ഓപ്പറേറ്ററോട് ചോദിക്കുക.')],
 'കാഴ്ചകൾ മാറാം.\nകൃത്യമായി ചോദിക്കുക.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='സൂര്യൻ മറയുന്ന കാഴ്ച കാണുന്ന സമയം ഓരോ ദിവസവും മാറാം. കാലാവസ്ഥയും പ്രധാനമാണ്. മുൻകൂട്ടി ചോദിക്കുക.',
 cap_en='Sunset timings and views can change every day based on the weather. Ask the operator in advance.',
 cap_mg='Sooryan marayunna kazhcha kaanunna samayam ovvoru ദിവസവും maaram. Kalavasthayum pradhanamanu. Munkooti chodikku.')

duo('hnd029', 'newly_married', 'A', 'homestay', 'സ്വകാര്യത വേണമെങ്കിൽ\nഎന്താണ് ചെയ്യേണ്ടത്?\nഇത് അറിയുക.', [('A', 'wide', 'ജോമോനേ, തനിച്ചുള്ള ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'ടീനേ, ഷെയറിംഗ് ബോട്ടും ഉണ്ടാകാം.'), ('A', 'A', 'വ്യക്തിഗതമായി ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ തേടുക.')],
 'സ്വകാര്യതയ്ക്കായി\nവ്യക്തമായി ചോദിക്കുക.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത ആഗ്രഹിക്കുന്നവർ തനിച്ചുള്ള ബോട്ട് ആണോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='If you want privacy for your honeymoon, check whether it is a private boat or shared. Ask on WhatsApp.',
 cap_mg='Honeymoon yathrayil swakaryatha agrahikkunnavar thanichulla boat aano ennu chodichu manassilakku.')
