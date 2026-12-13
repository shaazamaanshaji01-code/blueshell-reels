# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd128', 'two_hours_only', 'A', 'canal', 'രണ്ട് മണിക്കൂർ മാത്രം ഉണ്ടോ കായലിൽ?\nവലിയ ബോട്ടുകൾ അല്ല വേണ്ടത്.\nചെറിയ ബോട്ടുകൾ നോക്കൂ.', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ടുകൾ പോകാത്ത വഴികൾ അറിയാമോ?'), ('V', 'V', 'പ്രിയേ, എങ്ങനെയാണ് അവിടേക്ക് പോകുന്നത്?'), ('A', 'A', 'ചെറിയ ബോട്ടുകൾക്ക് മാത്രമെ ആ വഴികളിൽ പോകാൻ കഴിയൂ.'), ('V', 'wide', 'സമയം കുറവാണെങ്കിൽ ചെറിയ ബോട്ടുകൾ തിരഞ്ഞെടുക്കുക.')],
 'സമയം കുറവാണോ?\nചെറിയ ബോട്ട് നോക്കൂ.', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='കായലിൽ സമയം കുറവാണെങ്കിൽ വലിയ ബോട്ടുകൾക്ക് പകരം ചെറിയ ബോട്ടുകൾ തിരഞ്ഞെടുക്കാം. വലിയ ബോട്ടുകൾക്ക് പ്രവേശിക്കാൻ കഴിയാത്ത ഇടുങ്ങിയ കനാലുകളിലൂടെ പോകാൻ ഇവ സഹായിക്കും. നിങ്ങളുടെ അടുത്ത കായൽ യാത്രയ്ക്ക് ഇത് ഉപകരിക്കുമോ?',
 cap_en='If you have less time for the backwaters, smaller boats are better than large ones. They can enter narrow canals where big boats cannot go. Will this help your next trip?',
 cap_mg='kayalil samayam kuravanenkil valiya botalukalukku pakaram cheriya botalukal theriezhukkam. valiya botalukalukku pravesikkan kazhiyatha idungiya kanlalukalude pokan iva sahayamakkum.')

duo('skd129', 'day_trip', 'B', 'jetty', 'രാവിലെ ചെറിയ ബോട്ട് യാത്ര,\nപിന്നെ വലിയ ബോട്ട് യാത്ര.\nഇത് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, ഒരു ദിവസത്തെ യാത്രയിൽ എന്തൊക്കെ ചെയ്യാം?'), ('V', 'V', 'ഫാത്തിമാ, രാവിലത്തെ സമയം എങ്ങനെ ഉപയോഗിക്കും?'), ('A', 'A', 'രാവിലെ ചെറിയ ബോട്ടിലും പിന്നീട് വലിയ ബോട്ടിലും പോകാം.'), ('V', 'wide', 'രണ്ട് അനുഭവങ്ങളും ഒരു ദിവസത്തിൽ ആസ്വദിക്കാം.')],
 'ഒരു ദിവസം.\nരണ്ട് ബോട്ട് യാത്ര.', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ഒരു ദിവസത്തെ യാത്രയിൽ രാവിലെ ചെറിയ ബോട്ടിലും പിന്നീട് വലിയ ബോട്ടിലും യാത്ര ചെയ്യുന്നത് പരീക്ഷിക്കാവുന്നതാണ്. കനാലുകളും വിശാലമായ കായലുകളും ഒരുപോലെ കാണാൻ ഇത് സഹായിക്കും. ഈ രീതി നിങ്ങൾ പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='You can try a morning small boat ride followed by a large boat trip on a day tour. This helps you see both narrow canals and wide lakes. Have you tried this method?',
 cap_mg='oru divasathe yathrayil raavile cheriya botalum pinnedu valiya botalum yathra cheyyunnathu parikshikkavunathanu. ee reethi ningal parikshichittundo?')

duo('skt133', 'two_hours_only', 'B', 'ferry', 'ബോർഡിങ് പോയിന്റ്\nഏതാണെന്ന് അറിയാമോ?\nഇത് ശ്രദ്ധിക്കണം.', [('A', 'wide', 'ടോണീ, യാത്ര തുടങ്ങുന്ന സ്ഥലം കൃത്യമായി അറിയാമോ?'), ('V', 'V', 'മീരേ, തെറ്റായ സ്ഥലത്ത് എത്താൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായ ലൊക്കേഷൻ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'നേരത്തെ എത്തിയാൽ ടെൻഷൻ ഒഴിവാക്കാം.')],
 'ലൊക്കേഷൻ ചോദിക്കൂ.\nസമയം പാലിക്കൂ.', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. പലപ്പോഴും ആളുകൾക്ക് സ്ഥലം മാറിപ്പോകാൻ സാധ്യതയുണ്ട്. കൃത്യസമയത്ത് എത്താൻ ഇത് സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കാൻ മറക്കരുത്.',
 cap_en="Clearly ask and understand which is the boarding point. Often people might reach the wrong place. This helps you arrive on time. Don't forget to share this information.",
 cap_mg='boarding point ethanennu kruthyamayi chodichu manassilakkuka. palappozhum alukalukku sthalam marippokan sadhyathayundu. kruthyasamyathathu ethan ithu sahayamakkum.')
