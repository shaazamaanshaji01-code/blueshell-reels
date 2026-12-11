# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd044', 'surprise_planner', 'B', 'veranda', 'സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്തോ?', [('A', 'wide', 'ബാലാ, ആരാണ് കേക്ക് കരുതുതെന്ന് നോക്കണം.'), ('V', 'V', 'ശാന്തേ, ബോട്ടിൽ നിന്ന് തരുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സർപ്രൈസ് ആയി\nകാര്യങ്ങൾ ചോദിച്ചറിയുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='യാത്രയിൽ സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യാറുണ്ടോ? അത് ആരാണ് ഒരുക്കുന്നതെന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഇത് നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a surprise cake on the trip? Always check who arranges it in advance. Send this to your partner.',
 cap_mg='യാത്രയിൽ സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യാറുണ്ടോ? ആരാണ് ഒരുക്കുന്നതെന്ന് ചോദിക്കണം. ഇത് നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.')

duo('hnd046', 'nri_couple', 'A', 'balcony', 'റൂമിലെ എസി എപ്പോഴൊക്കെ കിട്ടും?', [('A', 'wide', 'വിവേക്, എല്ലാ ബോട്ടിലും സമയം ഒരേപോലെ ആകില്ല.'), ('V', 'V', 'അമ്മൂ, സമയം മുൻകൂട്ടി അറിയേണ്ടേ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കുക.')],
 'എസി സമയത്തെക്കുറിച്ച്\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='മുറിയിലെ എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. ബുക്ക് ചെയ്യും മുൻപ് ചോദിച്ചറിയുക. ഇത് നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC operating hours in the room can vary by boat. Always ask before booking. Send this to your partner.',
 cap_mg='മുറിയിലെ എസി സമയം ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. ബുക്ക് ചെയ്യും മുൻപ് ചോദിച്ചറിയുക. ഇത് നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.')

duo('hnd047', 'anniversary_couple', 'A', 'hotellobby', 'പ്രത്യേക അലങ്കാരം ആഗ്രഹിക്കുന്നുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ആഘോഷങ്ങൾ കൂടുതൽ മനോഹരമാക്കാൻ.'), ('V', 'V', 'നീതൂ, ബോട്ട് നൽകുമോ എന്ന് സംശയമുണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് നേരിട്ട് ചോദിക്കുക.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വാട്സാപ്പിൽ വാങ്ങുക.')],
 'അലങ്കാരങ്ങൾക്കായി\nമുൻകൂട്ടി സംസാരിക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ആഘോഷങ്ങൾക്കായി പ്രത്യേക അലങ്കാരം വേണമെന്നുണ്ടോ? ഇത് എല്ലാ ബോട്ടിലും ഒരുപോലെ ആകണമെന്നില്ല. ഇത് നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want special decoration for celebrations? This may not be same in all boats. Send this to your partner.',
 cap_mg='ആഘോഷങ്ങൾക്കായി പ്രത്യേക അലങ്കാരം വേണമെന്നുണ്ടോ? ഇത് എല്ലാ ബോട്ടിലും ഒരുപോലെ ആകണമെന്നില്ല. ഇത് നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.')
