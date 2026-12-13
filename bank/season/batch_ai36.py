# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd173', 'festival_seeker', 'A', 'balcony', 'നൂറ്റടി നീളമുള്ള ചുണ്ടൻ വള്ളം കാണാം', [('A', 'wide', 'വിവേക്, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നുണ്ടോ?'), ('V', 'V', 'അമ്മൂ, തീയതികൾ വർഷാവർഷം മാറാറുണ്ടോ?'), ('A', 'A', 'ഓഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് സാധാരണ നടക്കാറുള്ളത്.'), ('V', 'wide', 'ഔദ്യോഗിക അറിയിപ്പ് നോക്കി തീയതി ഉറപ്പിക്കുക.')],
 'വള്ളംകളി തീയതി\nഎപ്പോഴും പരിശോധിക്കുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതി കൃത്യമായി പരിശോധിക്കണം. പുന്നമട കായലിലെ ആവേശം കാണാൻ ആഗ്രഹിക്കുന്നവർ ഇത് അറിയുക. നിങ്ങളുടെ പ്രിയപ്പെട്ട വള്ളംകളി ഏതാണ്?',
 cap_en='Nehru Trophy Boat Race on Punnamada Lake is a major highlight. Always check the exact announced date.',
 cap_mg='Nehru Trophy boat race kaanaan pokumbol date ariyendathu enthaanennu nokku. Official site-il ninnu date check cheyyu.')

duo('snt175', 'long_weekend', 'B', 'sunset', 'ഓക്ടോബർ മാർച്ച് സീസൺ യാത്ര എപ്പോൾ?', [('A', 'wide', 'ലിജോ, ഏത് സമയത്താണ് യാത്ര ചെയ്യാൻ നല്ലത്?'), ('V', 'V', 'രശ്മീ, ഓരോ മാസത്തെയും പ്രത്യേകതകൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'കാലാവസ്ഥയും തിരക്കും നോക്കി പ്ലാൻ ചെയ്യുക.'), ('V', 'wide', 'യാത്രാ വിവരങ്ങൾ നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'ശരിയായ സമയം\nകണ്ടെത്തി യാത്ര ചെയ്യൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='വർഷത്തിൽ ഏത് സമയത്താണ് ആലപ്പുഴ യാത്രയ്ക്ക് ഏറ്റവും അനുയോജ്യം? മാസങ്ങൾ തോറുമുള്ള മാറ്റങ്ങൾ അറിയുക. നിങ്ങളുടെ അടുത്ത യാത്രാ ലക്ഷ്യം എവിടേക്കാണ്?',
 cap_en='Wondering which months are best for an Alleppey trip? October to March or monsoon season?',
 cap_mg='October-March vs June-September: eathu samayam aanu trip-nu nallathu enn ariyendathu epdiyennu nokku.')

duo('snd176', 'long_weekend', 'A', 'canal', 'ലോങ് വീക്കൻഡ് യാത്രയിൽ അറിയേണ്ടത്', [('A', 'wide', 'സുനിലേ, നീണ്ട അവധി ദിവസങ്ങളിൽ തിരക്ക് കൂടുതലായിരിക്കും.'), ('V', 'V', 'പ്രിയേ, ഇത് യാത്രയെ എങ്ങനെ ബാധിക്കാം?'), ('A', 'A', 'റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിച്ചറിയുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എല്ലാ വിവരങ്ങളും വാങ്ങി സൂക്ഷിക്കുക.')],
 'ഈ കൂട്ടുകാരന്\nഈ റീൽ അയച്ചു കൊടുക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ലോങ് വീക്കൻഡിൽ ആലപ്പുഴയിലേക്ക് യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a long weekend trip? Send this reel to your friend who is planning a trip to Alleppey.',
 cap_mg='Long weekend-il Alleppey trip plan cheyyunna koottukaaranu ee reel ayachu kodukku.')

