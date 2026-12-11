# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd042', 'two_hours_only', 'B', 'jetty', 'രണ്ട് മണിക്കൂർ മാത്രം ബാക്കിയുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, വളരെ കുറഞ്ഞ സമയം മാത്രം ഉണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെ ഇത് കവർ ചെയ്യും?'), ('A', 'A', 'ചെറിയ ബോട്ടുകളിൽ ചെറിയ കനാലുകൾ കാണാം.'), ('V', 'wide', 'കൃത്യമായി ചോദിച്ചു മനസിലാക്കുക.')],
 'സമയം കുറവാണോ\nകനാലുകൾ കാണാം', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='കുറഞ്ഞ സമയം കൊണ്ട് കനാലുകൾ കാണാം.\nയാത്രാ സമയം ചോദിച്ചു മനസിലാക്കുക.\nഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='See canals in short time.\nAsk about ride duration clearly.\nShare this with your friends.',
 cap_mg='Kuranja samayam kondu kanalukal kaanam.\nYathra samayam chodichu manasilakkuka.\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('skd043', 'day_trip', 'B', 'canal', 'ഒരു ദിവസം മുഴുവൻ ഷിക്കാരയാണോ?', [('A', 'wide', 'സുനിലേ, മുഴുവൻ ദിവസവും ഷിക്കാര മതിയോ?'), ('V', 'V', 'പ്രിയേ, ഇത് എല്ലാവർക്കും പറ്റുമോ?'), ('A', 'A', 'ചെറിയ യാത്രകൾക്കാണ് ഇവ നല്ലത്.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'സമയം നോക്കി\nയാത്രകൾ പ്ലാൻ ചെയ്യുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ഒരു ദിവസത്തെ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ.\nഎല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങുക.\nഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning a day trip.\nGet all details in writing.\nShare this with your friends.',
 cap_mg='Oru divasathe yathra plan cheyumbol.\nElla karyangalum ezhuthi vaanguka.\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('skd044', 'budget_visitor', 'B', 'houseboat', 'ചെലവ് കുറഞ്ഞ യാത്രകൾ നോക്കുന്നുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ബജറ്റിൽ ഒതുങ്ങുന്ന യാത്രകൾ.'), ('V', 'V', 'ലക്ഷ്മീ, എങ്ങനെ ഇത് ശരിയാക്കും?'), ('A', 'A', 'ബോട്ടുകളുടെ വിവരങ്ങൾ ചോദിക്കുക.'), ('V', 'wide', 'വ്യക്തത വരുത്താൻ മറക്കരുത്.')],
 'ബജറ്റ് നോക്കി\nയാത്ര ചെയ്യുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ബജറ്റിൽ ഒതുങ്ങുന്ന യാത്രാ വഴികൾ.\nകൃത്യമായ വിവരങ്ങൾ ചോദിക്കുക.\nഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Budget friendly travel ways.\nAsk for exact details.\nShare this with your friends.',
 cap_mg='Budget-il othungunna yathra vazhikal.\nKruthyamaya vivarangal chodikkuka.\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('skd045', 'sunset_seeker', 'A', 'sunset', 'സൂര്യൻ താഴേക്ക് പോകുമ്പോൾ കായൽ കാണാം', [('A', 'wide', 'ലിജോ, വൈകുന്നേരത്തെ കാഴ്ചകൾ മനോഹരമാണ്.'), ('V', 'V', 'രശ്മീ, ഏത് സമയത്ത് പോകണം?'), ('A', 'A', 'സമയം മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പിക്കുക.'), ('V', 'wide', 'നല്ല നിമിഷങ്ങൾ നഷ്ടപ്പെടുത്തരുത്.')],
 'സൂര്യസ്തമയം കാണാൻ\nസമയം ചോദിക്കുക', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='വൈകുന്നേരത്തെ കായൽ കാഴ്ചകൾ.\nമികച്ച സമയം ചോദിച്ചു മനസിലാക്കുക.\nഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Evening backwater views.\nUnderstand the best time to go.\nShare this with your friends.',
 cap_mg='Vaikunerathe kayal kazhchakal.\nMicacha samayam chodichu manasilakkuka.\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('skd047', 'two_hours_only', 'B', 'office', 'യാത്ര പോകാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്ത്', [('A', 'wide', 'രാഹുലേ, പെട്ടെന്ന് ഒരു യാത്ര പോകണോ?'), ('V', 'V', 'നേഹേ, എവിടെ തുടങ്ങണം എന്ന് സംശയമുണ്ടോ?'), ('A', 'A', 'ചെറിയ ബോട്ട് യാത്രകൾ നോക്കാം.'), ('V', 'wide', 'വിവരങ്ങൾ ചോദിച്ചു എഴുതി വാങ്ങുക.')],
 'യാത്ര ചെയ്യുമ്പോൾ\nകൂട്ടുകാരെ ഓർക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='പെട്ടെന്ന് യാത്ര പോകുന്ന കൂട്ടുകാർക്ക്.\nഎല്ലാ വിവരങ്ങളും ചോദിച്ചു മനസിലാക്കുക.\nഈ റീൽ ആ യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='For friends traveling soon.\nUnderstand all details by asking.\nSend this reel to your friend planning a trip.',
 cap_mg='Pettannu yathra pokunna koottukarkku.\nElla vivarangalum chodichu manasilakkuka.\nEe reel aa yathra plan cheyyunna suhruthinu ayachu kodukkoo.')
