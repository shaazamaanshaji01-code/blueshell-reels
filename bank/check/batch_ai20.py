# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd078', 'online_booker', 'B', 'office', 'വാട്സാപ്പിൽ കാര്യങ്ങൾ സംസാരിക്കുമ്പോൾ\nഎഴുതി വാങ്ങാൻ മറക്കരുത്.', [('A', 'wide', 'രാഹുലേ, വാഗ്ദാനങ്ങൾ മാത്രം വെച്ച് എങ്ങനെ വിശ്വസിക്കും?'), ('V', 'V', 'നേഹേ, പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഉൾപ്പെടുന്ന കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'പിന്നീടുള്ള ടെൻഷൻ പൂർണ്ണമായി ഒഴിവാക്കാം.')],
 'വാക്കുകൾക്ക് വിലയില്ല,\nഎഴുത്ത് തന്നെ പ്രധാനം.', topics.CTAS['check'][0], theme='crm',
 cap_ml='സംസാരിച്ച കാര്യങ്ങൾ പിന്നീട് മാറിപ്പോകാൻ സാധ്യതയുണ്ട്. അതിനാൽ എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക. യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things discussed can change later. Therefore, get everything in writing on WhatsApp. Send this to a friend planning a trip.',
 cap_mg='Samsaricha karyangal pinnedu maripovan sadhyatayundu. Athinal ellam whatsappil ezhuthi chodichu vanguka. Yathra plan cheyyunna suhruthinu ithu ayachu kodukku.')

duo('ckd080', 'big_group_booking', 'A', 'houseboat', 'കൂട്ടമായി യാത്ര പോകുമ്പോൾ\nഅധിക ആളുകൾ വന്നാലോ?', [('A', 'wide', 'ബൈജൂ, കൂടെ വരുന്നവരുടെ എണ്ണം കൂടിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് നേരത്തെ ചോദിച്ചിരുന്നോ?'), ('A', 'A', 'അധിക ആളുകളുടെ നിയമങ്ങൾ ആദ്യം തന്നെ ചോദിക്കുക.'), ('V', 'wide', 'യാത്രയിൽ പെട്ടെന്ന് ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'അളവുകൾ അറിയുക,\nയാത്ര സുഖകരമാക്കുക.', topics.CTAS['check'][0], theme='new',
 cap_ml='കൂടുതൽ ആളുകൾ ഒപ്പം വരുമ്പോൾ അവിടത്തെ നിയമങ്ങൾ എന്താണെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. അവസാന നിമിഷത്തെ ടെൻഷൻ ഒഴിവാക്കാൻ ഇത് നല്ലതാണ്. ഇത് അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask in advance about the rules when more people join. This is good to avoid last-minute tension. Send this to the friend who needs to know.',
 cap_mg='Kooduthal alukal oppam varumbol avidetta niyamangal enthanennu munkootty chodichariyuka. Avanasana nimithe tension ozhivakkan ithu nallathanu. Ithu ariyenna suhruthinu ayachu kodukku.')

duo('ckd081', 'far_away_booker', 'A', 'home', 'യാത്ര ദിവസത്തെ ബോർഡിംഗ് പോയിന്റ്\nകൃത്യമായി അറിയാമോ?', [('A', 'wide', 'അരുണേ, സ്ഥലം മാറി പോയാൽ സമയം നഷ്ടപ്പെടില്ലേ?'), ('V', 'V', 'സ്നേഹേ, കൃത്യമായ സ്ഥലം എങ്ങനെ മനസ്സിലാക്കും?'), ('A', 'A', 'ബോർഡിംഗ് പോയിന്റും കോൺടാക്റ്റ് നമ്പറും മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'അന്ന് ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'സ്ഥലം ഉറപ്പാക്കുക,\nസമയം ലാഭിക്കുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='യാത്ര ദിവസം എവിടെ എത്തണം എന്നതിനെക്കുറിച്ച് വ്യക്തത ഉണ്ടാകണം. ബോർഡിംഗ് പോയിന്റും അന്നേദിവസം ബന്ധപ്പെടേണ്ട നമ്പറും ചോദിച്ചു വെക്കുക. ഇത് അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Have clarity on where to reach on the travel day. Ask for the boarding point and contact number. Send this to the friend who needs to know.',
 cap_mg='Yathra divasam evide ethanam ennathinekkurichu vyakthatayundakanam. Boarding pointum annedivasam bandhapedenda numberum chodichu vekkuka. Ithu ariyenna suhruthinu ayachu kodukku.')
