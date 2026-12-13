# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckt132', 'burned_before', 'B', 'jetty', '3 കാര്യം: ബുക്ക് ചെയ്യും മുൻപ് അറിയണം', [('A', 'wide', 'അജ്മലേ, ഭക്ഷണവും സമയവും എസിയും ഉൾപ്പെടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഇതെല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിക്കണം.'), ('A', 'A', 'കൃത്യമായ മറുപടി ലഭിച്ച ശേഷം മാത്രം മുന്നോട്ട് പോവുക.'), ('V', 'wide', 'ഇത് യാത്രയിലെ വലിയൊരു അബദ്ധം തടയും.')],
 'എല്ലാം എഴുതി\nവാങ്ങുക', topics.CTAS['check'][0], theme='tip',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് എന്തെല്ലാം ഉൾപ്പെടുന്നു എന്ന് എഴുതി ചോദിക്കണം. സുരക്ഷിതമായി യാത്ര ആസൂത്രണം ചെയ്യുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Ask what is included in writing before your trip. Plan your journey safely. Share this useful information.',
 cap_mg='Yathrakku munpu enthellam ulppedunnu ennu ezhuthi chodikkanam. Surakshithamaayi yathra aasoothranam cheyyuka. Ee vivaram mattullavarilekku ethikkuk.')

duo('ckd134', 'far_away_booker', 'B', 'home', 'അഡ്വാൻസ് കൊടുത്ത ശേഷം രസീത് വേണം', [('A', 'wide', 'അരുണേ, അഡ്വാൻസ് തുക നൽകിയാൽ റിസീറ്റ് ചോദിക്കാറുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, ആർക്കാണ് പണം നൽകുന്നത് എന്ന് വ്യക്തത വേണം.'), ('A', 'A', 'പണമടച്ചതിന്റെ രേഖകൾ കൃത്യമായി കൈവശം വെക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായ ബുക്കിംഗിന് ഇത് അത്യാവശ്യമാണ്.')],
 'റിസീറ്റ് ചോദിച്ചു\nവാങ്ങുക', topics.CTAS['check'][0], theme='new',
 cap_ml='അഡ്വാൻസ് നൽകുമ്പോൾ കൃത്യമായ റിസീറ്റ് ചോദിച്ചു വാങ്ങണം. പണം നൽകുന്ന വ്യക്തിയെക്കുറിച്ചും വ്യക്തത വേണം. ഈ വിവരം എല്ലാവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Always ask for a receipt when paying an advance. Have clarity on who you pay. Share this information with everyone.',
 cap_mg='Advance nalkumbol kriyathaya receipt chodichu vaanganam. Panam nalkunna vyaktiyekkurichum vyakthatha venam. Ee vivaram ellavarilekku ethikkuk.')
