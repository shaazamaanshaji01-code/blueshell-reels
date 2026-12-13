# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd191', 'summer_holiday', 'A', 'classroom', 'ഗൾഫ് സ്കൂൾ അവധിക്ക് വരുമ്പോൾ\nബോട്ട് ഹൗസ് കിട്ടുമോ?', [('A', 'wide', 'ആദർശേ, നാട്ടിൽ വരുമ്പോൾ കുട്ടികളുമായി ഒരു യാത്ര പോകണം എന്ന് വിചാരിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, അവധി ദിവസങ്ങളിൽ തിരക്ക് കൂടും. റൂമുകളുടെ എണ്ണം നേരത്തെ പറയണം.'), ('A', 'A', 'ഗസ്റ്റ് ലിമിറ്റ് ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കുമല്ലേ?'), ('V', 'wide', 'അതെ. എത്ര പേർ ഉണ്ടെന്ന് പറഞ്ഞ് വാട്സാപ്പിൽ കൺഫർമേഷൻ വാങ്ങണം.')],
 'അവധി യാത്രകൾ\nനേരത്തെ ഉറപ്പിക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='സ്കൂൾ അവധി കാലത്ത് ആലപ്പുഴ ബോട്ട് ഹൗസ് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഗസ്റ്റ് ലിമിറ്റ് ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം നിങ്ങളുടെ പ്രവാസിയായ സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning an Alleppey boat house trip during school holidays, confirm the guest limit in advance. Send this to your brother in the Gulf.',
 cap_mg='School avadhi kalathu Alleppey boat house yathra plan cheyyumbol guest limit chodichu manassilakkuka. Ee vivaram ningalude pravasiyaya sahodaranu ayachu kodukkoo.')

duo('snt193', 'long_weekend', 'A', 'balcony', '3 കാര്യം: സീസൺ സമയത്ത്\nയാത്ര ചെയ്യുമ്പോൾ', [('A', 'wide', 'വിവേക്, തിരക്കുള്ള സമയത്ത് യാത്ര ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അമ്മൂ, ആദ്യമേ ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയം വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'എസി പ്രവർത്തിക്കുന്ന സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'യാത്ര തുടങ്ങുന്ന ജെട്ടി ഏതാണെന്ന് നേരത്തെ ഉറപ്പ് വരുത്തണം.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nമനസ്സിലാക്കാം', topics.CTAS['season'][0], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ പ്രത്യേകം ചോദിച്ചു മനസ്സിലാക്കുക. കൂടുതൽ വിവരങ്ങൾക്കായി താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Keep these 3 things in mind while planning an Alleppey houseboat trip during the peak season. Comment below for more info.',
 cap_mg='Season samayathu Alleppey houseboat yathra cheyyumbol ee 3 karyangal prathyekam chodichu manassilakkuka. Kooduthal vivarangalkkayi thazhe comment cheyyu.')

