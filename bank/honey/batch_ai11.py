# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd052', 'budget_couple', 'B', 'canal', 'മുറിയിലെ എസി എപ്പോഴൊക്കെ?', [('A', 'wide', 'സുനിലേ, എസി പ്രവർത്തിക്കുന്ന സമയം എത്രയെന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിന്റെയും സമയം വ്യത്യസ്തമായിരിക്കാം.'), ('A', 'A', 'കൃത്യമായ സമയം വാട്സാപ്പിൽ ചോദിച്ചു ചോദിച്ചു ഉറപ്പാക്കണം.'), ('V', 'wide', 'വാക്കുകൾക്ക് പകരം എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.')],
 'എസി സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='റൂമിലെ എസി എത്ര സമയം പ്രവർത്തിക്കുമെന്ന് പലർക്കും അറിയേണ്ടതുണ്ട്. ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യാസമുണ്ടാകാം. വാട്സാപ്പിൽ ചാറ്റ് ചെയ്ത് സമയം മുൻകൂട്ടി ചോദിച്ചുറപ്പാക്കുക.\nഈ പ്രധാന വിവരം ആർക്കാണ് അയച്ചു കൊടുക്കേണ്ടത്?',
 cap_en='Many want to know how long the room AC works. This can vary for each boat. Confirm the timings in advance by chatting on WhatsApp.\nWho should this important information be sent to?',
 cap_mg='Roomile AC ethu samayam pravarthikkum ennu palarkum ariyendathundu. Oru boatinum ithil vyathyasamundakam. WhatsAppil chat cheythu samayam munkutti chodichurappakuka.\nEe pradhana vivaram aarkanu ayachu kodukendathu?')

duo('hnd056', 'surprise_planner', 'A', 'homestay', 'യാത്രയിലെ ശാന്തമായ നിമിഷങ്ങൾ?', [('A', 'wide', 'ജോമോനേ, തിരക്കുകളിൽ നിന്ന് മാറി കുറച്ചു സമയം ചെലവഴിക്കണം.'), ('V', 'V', 'ടീനേ, ബോട്ടിലെ റൂട്ട് എല്ലാവർക്കും ഒരുപോലെ ആകണമെന്നില്ല.'), ('A', 'A', 'ശാന്തമായ വഴികളിലൂടെയാണോ യാത്ര എന്ന് ചോദിക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.')],
 'ശാന്തമായ യാത്രയ്ക്ക്\nറൂട്ട് ചോദിക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='ആളുകൾ ഇല്ലാത്ത ശാന്തമായ വഴികളിലൂടെയുള്ള യാത്ര എല്ലാവർക്കും ഇഷ്ടമാണ്. എന്നാൽ ബോട്ട് പോകുന്ന റൂട്ട് ഓരോ ദിവസവും മാറാം. യാത്രയ്ക്ക് മുൻപ് റൂട്ടിനെക്കുറിച്ച് ചോദിച്ചു മനസിലാക്കുക.\nഈ യാത്രയ്ക്ക് ഒപ്പം വരാൻ ആഗ്രഹിക്കുന്ന ആരെയാണ് ഇതിൽ ടാഗ് ചെയ്യാൻ പോകുന്നത്?',
 cap_en='Everyone loves a quiet trip away from crowds. But the boat route can change every day. Ask about the route before the trip.\nWho are you going to tag in this who would love such a trip?',
 cap_mg='Aalukal illatha shanthamaya vazhikaliloodeyulla yatra ellavarkkum ishtamanu. Ennal boat pokunna route oru divasavum maram. Yathraykku munp routeineക്കുറിച്ച് chodichu manasilakuka.\nEe yathraykku oppam varan agrahikkunna areyanu ithil tag cheyan pokunnathu?')

