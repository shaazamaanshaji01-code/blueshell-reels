# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd001', 'newly_married', 'B', 'houseboat', 'ഹണിമൂൺ ബോട്ടിൽ വേറെ ആൾക്കാർ ഉണ്ടാകുമോ?', [('A', 'wide', 'ബൈജൂ, നാലുപേർ ചോദിക്കുന്നു, ഫുൾ ബോട്ട് കിട്ടുമോ എന്ന്.'), ('V', 'V', 'ലക്ഷ്മീ, രണ്ടുപേർക്കായി മാത്രം ബോട്ട് കിട്ടുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും റൂം കണക്ക് വ്യത്യാസമാണ്.'), ('V', 'wide', 'ആളുകളുടെ എണ്ണം നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുക.')],
 'വ്യക്തിപരമായ സ്വകാര്യത\nവാട്സാപ്പിൽ ചോദിച്ചറിയുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്ക് മുഴുവൻ ബോട്ട് കിട്ടുമോ എന്ന സംശയം പലർക്കുമുണ്ട്. ഓരോ ബോട്ടിന്റെയും സൗകര്യങ്ങൾ വ്യത്യസ്തമാണ്. യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തത വരുത്തുക.',
 cap_en='Many couples wonder if they get the full houseboat for just the two of them. Boat sizes and rules vary. Always check the details on WhatsApp before you plan.',
 cap_mg='Honeymoon yathrakku full boat kittumo enna sanshayam palarkkumundu. Oru boatinteyum sowkaryangal vyathyasamanu. Yathrakku munpu WhatsAppil chodichu vyakthatha varuthuka.')

duo('hnd002', 'surprise_planner', 'B', 'jetty', 'രഹസ്യമായി കേക്ക് കരുതാമെന്ന് കരുതിയോ?', [('A', 'wide', 'അജ്മലേ, യാത്രയിൽ സർപ്രൈസ് കേക്ക് വേണം എന്ന് ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ട് യാത്രയിൽ കേക്ക് കിട്ടുമോ?'), ('A', 'A', 'ഓപ്പറേറ്റർമാർ തരാൻ സാധ്യതയുണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കുക.')],
 'ആഗ്രഹിക്കുന്ന സർപ്രൈസ്\nഎഴുതി ചോദിച്ചു വാങ്ങുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='യാത്രയ്ക്കിടയിൽ സർപ്രൈസ് കേക്ക് വേണമെന്ന് ആഗ്രഹിക്കുന്നവർ പലരുണ്ട്. എല്ലാ ബോട്ടിലും ഇത് കിട്ടണമെന്നില്ല. ഓപ്പറേറ്ററോട് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കുക.',
 cap_en='Planning a surprise cake on the boat? Not all operators provide it. Always ask them in advance and get confirmation on WhatsApp.',
 cap_mg='Yathrakkidayil surprise cake venamennu agrahikkunar palarundu. Ella bottilum ithu kittanaminna. Operatorodu munkooti WhatsAppil chodichurappakkuka.')

duo('hnd003', 'budget_couple', 'B', 'canal', 'സൂര്യൻ മറയുന്ന കാഴ്ച എപ്പോൾ കാണാം?', [('A', 'wide', 'സുനിലേ, കായലിലെ സൂര്യാസ്തമയം കാണാൻ കാത്തിരിക്കുന്നു.'), ('V', 'V', 'പ്രിയേ, ഏതു സമയത്താണ് കായലിൽ അത്താഴം?'), ('A', 'A', 'റൂട്ടും സമയവും ഓരോ ദിവസവും മാറാറുണ്ട്.'), ('V', 'wide', 'കൃത്യമായ സമയം യാത്രയ്ക്ക് മുൻപ് ചോദിക്കുക.')],
 'സമയം ചോദിച്ചറിയൂ\nവ്യക്തത വരുത്തുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='കായലിലെ സൂര്യാസ്തമയ കാഴ്ച എല്ലാവർക്കും ഇഷ്ടമാണ്. എന്നാൽ ക്രൂയിസിംഗ് സമയവും റൂട്ടും ഓരോ ദിവസവും വ്യത്യാസപ്പെടാം. കൃത്യമായ വിവരം മുൻകൂട്ടി ചോദിച്ചറിയുക.',
 cap_en='Watching the sunset on the backwaters is magical, but timings and routes can change. Always ask the operator for exact details beforehand.',
 cap_mg='Kayalile sooryasthamaya kazhcha ellavarkkum ishtamanu. Ennal cruising samayavum routum oru divasavum vyathyasappedaam. Kruthyaya vivaram munkooti chodichariyuka.')

duo('hnd004', 'nri_couple', 'A', 'balcony', 'റൂമിൽ എസി പ്രവർത്തിക്കുന്ന സമയം എത്ര?', [('A', 'wide', 'വിവേക്, എസി റൂമിൽ എപ്പോഴൊക്കെ തണുപ്പ് കിട്ടും?'), ('V', 'V', 'അമ്മൂ, രാത്രി മുഴുവൻ എസി ഉണ്ടാകുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വേറെയാണ്.'), ('V', 'wide', 'എസി സമയവും ബാക്കി വിവരങ്ങളും ചോദിക്കുക.')],
 'എസി സമയം കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ boat അനുസരിച്ച് മാറും. രാത്രി മുഴുവൻ പ്രവർത്തിക്കുമോ എന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുന്നത് നന്ന്.',
 cap_en='AC timings inside houseboat bedrooms vary by boat. Always check if it runs all night or only during specific hours before you confirm.',
 cap_mg='Housebottile AC pravarthikkunna samayam oru boat anusarichu maarum. Rathri muzhuvan pravarthikkumo ennu munkooti chodichu manasılakkunnathu nannu.')

duo('hnd005', 'anniversary_couple', 'B', 'homestay', 'ആഗ്രഹിച്ച ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'ജോമോനേ, യാത്രയിൽ പ്രത്യേക ഭക്ഷണം കഴിക്കാൻ മോശമില്ല.'), ('V', 'V', 'ടീനേ, മെനുവിൽ മാറ്റങ്ങൾ വരുത്താൻ പറ്റുമോ?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും മെനു വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആഹാരത്തിന്റെ കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'ഭക്ഷണത്തിന്റെ വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിച്ചറിയുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='യാത്രയിലെ ഭക്ഷണ മെനുവിനെക്കുറിച്ച് പലർക്കും സംശയങ്ങളുണ്ട്. ഓരോ ദിവസവും മെനു മാറാറുണ്ട്. ഇഷ്ടമുള്ള വിഭവങ്ങൾ കിട്ടുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക.',
 cap_en='Curious about the food menu on board? Menus vary day by day. Always check what is included and discuss your preferences beforehand.',
 cap_mg='Yathrayile bhakshana menuvinekkurichu palarkkum sanshayangalundu. Oru divasavum menu maararundu. Ishtamulla vibhavangal kittumo ennu munkooti chodikkuka.')
