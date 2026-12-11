# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt047', 'kids_small', 'A', 'canal', '3 കാര്യം: കുട്ടികളുമായി പോകുമ്പോൾ!', [('A', 'wide', 'സുനിലേ, കുട്ടികളുടെ ഭക്ഷണം എപ്പോഴും പ്രശ്നമാകാറുണ്ടോ.'), ('V', 'V', 'പ്രിയേ, എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ.'), ('A', 'A', 'കുട്ടികൾക്കായുള്ള ഭക്ഷണം മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യാസപ്പെടാം.')],
 'കുട്ടികളുടെ ഭക്ഷണം,\nകൃത്യമായി ചോദിക്കുക.', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ ഭക്ഷണം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. എരിവില്ലാത്ത ഭക്ഷണം ഓരോ ബോട്ടിലും മാറുമായിരിക്കും. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കുമോ?',
 cap_en='Ask about food for kids in advance when traveling. Food options vary by boat. Will you share this with your friends?',
 cap_mg='Kuttikalumayi yathra cheyumbol bhakshanam munkutti chodichu manassilakkanam. Erivillatha bhakshanam ororo bottilum marumayirikkum. Ningalude suhruthukalkku ithu ayachu kodukkumo?')

duo('fmd049', 'first_family_trip', 'A', 'home', 'ആദ്യ യാത്രയിലെ സമയം മാറുമോ?', [('A', 'wide', 'അരുണേ, ചെക്ക് ഇൻ സമയം കൃത്യമായിരിക്കുമോ.'), ('V', 'V', 'സ്നേഹേ, യാത്രയിൽ സമയം മാറാൻ സാധ്യതയുണ്ടോ.'), ('A', 'A', 'ഓരോ ദിവസവും സമയങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'ഇത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സമയം ചോദിക്കുക,\nഎല്ലാ വിവരവും നേടുക.', topics.CTAS['family'][0], theme='new',
 cap_ml='ആദ്യമായി യാത്ര ചെയ്യുമ്പോൾ സമയങ്ങൾ മാറാൻ സാധ്യതയുണ്ട്. ഓരോ ബോട്ടിനും ഇത് വ്യത്യാസമാണ്. ആർക്കാണ് ഈ വീഡിയോ അയക്കേണ്ടത് എന്ന് ഓർക്കുക.',
 cap_en='Times may change when traveling for the first time. This varies by boat. Remember who needs this video.',
 cap_mg='Aadhyamayi yathra cheyumbol samayangal maran sadhyathayund. Ororo bottinum ithu vyathyasamanu. Arkkanu ee video ayakkendathu ennu orkkuka.')

duo('fmd051', 'joint_family', 'B', 'houseboat', 'വലിയ കുടുംബം ഒരേ ബോട്ടിലേ?', [('A', 'wide', 'ബൈജൂ, മുറികളുടെ എണ്ണം എല്ലാവർക്കും തികയുമോ.'), ('V', 'V', 'ലക്ഷ്മീ, അതിഥികളുടെ പരിധി അറിയാമോ.'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും ശേഷി ചോദിക്കുക.'), ('V', 'wide', 'ആളുകളുടെ കണക്ക് കൃത്യമാക്കുക.')],
 'മുറികളുടെ വിവരം,\nമുൻകൂട്ടി ചോദിക്കുക.', topics.CTAS['family'][0], theme='faq',
 cap_ml='വലിയ കുടുംബത്തോടൊപ്പം യാത്ര ചെയ്യുമ്പോൾ ഗൾഫിലുള്ള നിങ്ങളുടെ ചേട്ടന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും ചോദിക്കാൻ മറക്കരുത്.',
 cap_en="Send this video to your brother in the Gulf when traveling with a large family. Don't forget to ask for room counts and guest limits.",
 cap_mg='Valiya kudumbathoppam yathra cheyumbol gulfilulla ningalude chettanu ee video ayachu kodukku. Murikalude ennavum adhidhikalude paridhiyum chodikkan marakkathu.')

