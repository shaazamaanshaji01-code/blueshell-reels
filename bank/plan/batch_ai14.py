# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld072', 'airport_arrival', 'B', 'hotellobby', 'എയർപോർട്ടിൽ ഇറങ്ങി നേരെ ബോട്ടിലേക്ക്?\nസമയം തെറ്റാറുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, എയർപോർട്ടിൽ എത്തി നേരെ ആലപ്പുഴയ്ക്ക് പോയാൽ ടൈമിങ് തെറ്റാം.'), ('V', 'V', 'നീതൂ, യാത്രയിൽ ട്രാഫിക് ഒക്കെ നോക്കേണ്ടേ?'), ('A', 'A', 'എത്തേണ്ട സമയം മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചു വിവരങ്ങൾ ഉറപ്പാക്കൂ.')],
 'യാത്രാ സമയം കൃത്യമായി,\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യുക.', topics.CTAS['plan'][0], theme='crm',
 cap_ml='എയർപോർട്ടിൽ നിന്ന് വരുമ്പോൾ സമയം കൃത്യമായി പ്ലാൻ ചെയ്യുക.',
 cap_en='Plan your travel time carefully when coming from the airport.',
 cap_mg='Airport-il ninnu varumbol samayam ksheerathil plan cheyyuka.')

duo('pld073', 'train_arrival', 'A', 'railway', 'ട്രെയിൻ വൈകിയാൽ എന്ത് ചെയ്യും?\nയാത്ര മുടങ്ങുമോ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ വൈകിയാൽ ബോട്ട് യാത്രയ്ക്ക് സമയം കിട്ടുമോ?'), ('V', 'V', 'ഷീബേ, ഇതുപോലെ പലർക്കും ആശങ്ക ഉണ്ടാകാറുണ്ട്.'), ('A', 'A', 'ട്രെയിൻ സമയം മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചറിയൂ.')],
 'ട്രെയിൻ സമയം നോക്കി,\nയാത്ര സുരക്ഷിതമാക്കൂ.', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ സമയം തെറ്റിയാൽ എന്ത് ചെയ്യണം എന്ന് അറിയാമോ?',
 cap_en='Know what to do if the train time changes.',
 cap_mg='Train samayam thettiyal enthu cheyyanam.')

duo('pld074', 'nri_family', 'A', 'home', 'നാട്ടിൽ വരുമ്പോൾ പെട്ടെന്ന്\nയാത്ര പ്ലാൻ ചെയ്യാറുണ്ടോ?', [('A', 'wide', 'അരുണേ, പെട്ടെന്ന് ഒരു ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ പ്രശ്നമാകാം.'), ('V', 'V', 'സ്നേഹേ, ലഗ്ഗേജും കാര്യങ്ങളും ഒക്കെ നോക്കേണ്ടേ?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'ലിഖിതമായി വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.')],
 'പെട്ടെന്ന് പ്ലാൻ ചെയ്യുമ്പോൾ,\nകാര്യങ്ങൾ ശ്രദ്ധിക്കുക.', topics.CTAS['plan'][0], theme='new',
 cap_ml='നാട്ടിൽ വരുമ്പോൾ ബോട്ട് യാത്ര പെട്ടെന്ന് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കുക.',
 cap_en='Be careful when planning a boat trip suddenly during a vacation.',
 cap_mg='Naattil varumbol boat yatra pettannu plan cheyyumbol shraddhikkuka.')

duo('pld075', 'multi_day_kerala', 'B', 'homestay', 'ഒരു രാത്രി സ്റ്റേ വേണോ?\nബോട്ടിന് മുമ്പ് ഒരു ദിവസം?', [('A', 'wide', 'ജോമോനേ, യാത്രയ്ക്ക് മുമ്പ് ഒരു ദിവസം സ്റ്റേ ആവശ്യമാണോ?'), ('V', 'V', 'ടീനേ, ആളുകൾ പലപ്പോഴും ഇത് സംബന്ധിച്ച് ചോദിക്കാറുണ്ട്.'), ('A', 'A', 'ആദ്യം വന്നു വിശ്രമിക്കുന്നത് നന്നായിരിക്കും.'), ('V', 'wide', 'വിവരങ്ങൾ ചോദിച്ചു ഉറപ്പാക്കുക.')],
 'മുൻകൂട്ടി സ്റ്റേ പ്ലാൻ ചെയ്ത്,\nയാത്ര ആസ്വദിക്കൂ.', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ബോട്ട് യാത്രയ്ക്ക് മുമ്പ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='See how to plan an overnight stay before the boat trip.',
 cap_mg='Boat yatrakku munpu oru rathri stay plan cheyyunnathu enganeyennu noku.')
