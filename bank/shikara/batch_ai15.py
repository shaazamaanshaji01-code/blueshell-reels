# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skt074', 'two_hours_only', 'B', 'canal', '3 കാര്യം:\nചെറിയ ബോട്ട് യാത്രയിൽ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'സുനിലേ, സമയം കുറവുള്ളപ്പോൾ കായലിൽ പോകാൻ പ്ലാൻ ഉണ്ടോ?'), ('V', 'V', 'പ്രിയേ, എങ്ങനെയാണ് ഇതിന്റെ സമയം ഒക്കെ എന്ന് നോക്കിയോ?'), ('A', 'A', 'റൈഡ് എത്ര സമയം എന്ന് ചോദിച്ചു ഉറപ്പിക്കുക.'), ('V', 'wide', 'കൃത്യമായ സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സമയം നോക്കി\nയാത്ര ചെയ്യാം', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='സമയം കുറവുള്ളപ്പോൾ ഷിക്കാര യാത്രകൾ തിരഞ്ഞെടുക്കാം. ബോട്ട് യാത്രയ്ക്ക് മുൻപ് സമയം എത്രയെന്ന് ചോദിക്കുക. സുരക്ഷിതമായി ഈ യാത്ര എങ്ങനെ പ്ലാൻ ചെയ്യാം?',
 cap_en='Plan short shikara rides when time is limited. Always check ride duration in advance. How do you plan your backwater trip?',
 cap_mg='Samayam kuravullappol shikara yathrakal thiranjedukkam. Boat yathraykku munp samayam ethrayennu chodikkuka. Susheethalamayi ee yatra engane plan cheyyam?')

duo('skd076', 'budget_visitor', 'B', 'houseboat', 'യാത്രയ്ക്ക് മുൻപ്\nഇത് ചോദിച്ചോ?', [('A', 'wide', 'ബൈജൂ, ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് കൃത്യമായി അറിയാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, സ്ഥലം മാറി എത്തിയാൽ പിന്നെ സമയം നഷ്ടമാകും.'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് എവിടെയെന്ന് വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി ചോദിച്ചു വാങ്ങുക.')],
 'കൃത്യമായ വിവരം\nനേടുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='യാത്ര പുറപ്പെടുന്ന സ്ഥലം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. അല്ലാത്തപക്ഷം സമയം നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ട്. ബോർഡിങ് പോയിന്റ് എവിടെയെന്ന് ചോദിച്ചോ?',
 cap_en='Always confirm the exact boarding point before the trip to avoid wasting time. Did you ask where the boarding point is?',
 cap_mg='Yatra purappeduna sthalam krithyamayi chodichu manassilakkanam. Allathappaksham samayam nashtappadan sadhyatayundu. Boarding point evideyennu chodichotho?')
