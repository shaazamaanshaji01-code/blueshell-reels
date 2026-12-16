# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd205', 'burned_before', 'B', 'balcony', 'ഹൗസ്ബോട്ടിൽ എസി എപ്പോഴും കിട്ടുമോ?\nബുക്കിംഗിന് മുൻപ് അറിയണം!', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എസി എപ്പോഴും ഉണ്ടാകില്ലേ?'), ('V', 'V', 'അമ്മൂ, പല ബോട്ടുകളിലും ജനറേറ്റർ ഉപയോഗിച്ച് രാത്രി മാത്രമാണ് എസി പ്രവർത്തിക്കാറുള്ളത്.'), ('A', 'A', 'അയ്യോ, ഉച്ചയ്ക്ക് ചൂട് എടുക്കില്ലേ?'), ('V', 'wide', 'ഹാൾ തുറന്നിട്ടതായതുകൊണ്ട് ചൂട് അറിയാം, അതിനാൽ എസി സമയം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'കൃത്യമായ സമയവും വിവരങ്ങളും മുൻകൂട്ടി എഴുതി വാങ്ങിയാൽ പേടിക്കേണ്ടതില്ല.'), ('A', 'wide', 'ഇനി ബുക്ക് ചെയ്യുമ്പോൾ എസി സമയം കൃത്യമായി ചോദിക്കാം.')],
 'എസി സമയം കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കൂ!', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രകളിൽ എസി സമയം പ്രധാനമാണ്. ബുക്കിംഗിന് മുൻപ് തന്നെ എസി സമയത്തെക്കുറിച്ച് കൃത്യമായി അറിയണം. നിങ്ങളുടെ യാത്ര സുരക്ഷിതമാക്കാൻ കൂടുതൽ കാര്യങ്ങൾ അറിയേണ്ടതുണ്ടോ?',
 cap_en='Learn about AC timing rules before booking an Alleppey houseboat day cruise or overnight trip. Always get complete check-in details in writing. Want to know more booking tips?',
 cap_mg='Alappuzha houseboat trip-il AC timings clear aayi chodikkaam. Booking cheyyum munpu WhatsApp-il ezhuthi vaangoo. Kooduthal kaaryangal ariyanamo?')

duo('ckd207', 'night_halt_first_timer', 'A', 'veranda', 'രാത്രി ബോട്ട് നിർത്തിയിട്ടാൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'ബാലാ, വൈകുന്നേരം ഹൗസ്ബോട്ട് പാർക്ക് ചെയ്താൽ പിന്നെ എന്താണ് ചെയ്യുക?'), ('V', 'V', 'ശാന്തേ, സാധാരണയായി ബോട്ടിനുള്ളിൽ വേറെ പരിപാടികൾ ഒന്നുമുണ്ടാകില്ല.'), ('A', 'A', 'അപ്പോൾ ബോറടിക്കില്ലേ?'), ('V', 'wide', 'ഗ്രാമീണ നടത്തമോ ചെറിയ ബോട്ട് യാത്രയോ ക്രമീകരിക്കാമോ എന്ന് ചോദിക്കാം.'), ('V', 'V', 'സ്വന്തമായി ഗെയിമുകളോ പാട്ടോ കരുതുന്നത് രാത്രി സമയം രസകരമാക്കും.'), ('A', 'wide', 'എന്നാൽ വൈകുന്നേരത്തെ പ്ലാനുകൾ കൂടി ചോദിച്ചറിയാം.')],
 'വൈകുന്നേരത്തെ സമയം\nനേരത്തെ പ്ലാൻ ചെയ്യൂ!', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് രാത്രി നിർത്തിയിടുമ്പോൾ ചെയ്യാനുള്ള കാര്യങ്ങൾ മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം. ചെറിയ ബോട്ടിലെ യാത്രയോ നാടൻ കാഴ്ചകളോ ചോദിച്ചറിയാം. യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂടുതൽ സുഹൃത്തുക്കൾക്ക് ഇത് അറിയേണ്ടതല്ലേ?',
 cap_en='Plan your evening activities when the houseboat halts for the night in Alleppey backwaters. Ask about village walks or small boat rides. Do you need more trip planning tips?',
 cap_mg='Night halt samayathu enthellam cheyyaam ennathu munpe chodikkaam. Games mathramalla small boat rides ulla karyam clarify cheyyoo. Ningalkku ariyaam aano?')

duo('ckd208', 'far_away_booker', 'A', 'canal', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ ഉൾപ്പെടുന്നു?\nഎഴുതി വാങ്ങണം!', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ട് ബുക്കിംഗിൽ എന്തൊക്കെ ഉൾപ്പെടുന്നു എന്ന് എങ്ങനെ അറിയാം?'), ('V', 'V', 'പ്രിയേ, ഭക്ഷണം, എസി സമയം, യാത്ര സമയം എന്നിവ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'A', 'അധികമായി എന്തെങ്കിലും നൽകേണ്ടി വരുമോ?'), ('V', 'wide', 'ഉൾപ്പെടാത്ത കാര്യങ്ങൾ ഏതാണെന്ന് മുൻകൂട്ടി ചോദിച്ചാൽ ബുദ്ധിമുട്ട് ഒഴിവാക്കാം.'), ('V', 'V', 'വാക്ക വാക്കുകളിൽ ഒതുക്കാതെ വ്യക്തമായ സന്ദേശമായി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഇനി എന്തൊക്കെ ഉൾപ്പെടുമെന്ന് മെസ്സേജ് ആയി വാങ്ങി വെക്കും.')],
 'എല്ലാ കാര്യങ്ങളും\nവാട്സാപ്പിൽ സൂക്ഷിക്കൂ!', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഉൾപ്പെടുന്ന ഭക്ഷണവും സമയവും വാട്സാപ്പിൽ സന്ദേശമായി വാങ്ങി വെക്കണം. പിന്നീട് ഉണ്ടാകുന്ന സർപ്രൈസുകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം ഉപകാരപ്പെട്ടോ?',
 cap_en='Avoid surprises during your Alleppey backwater cruise by confirming all inclusions on WhatsApp beforehand. Keep written records of timings and meals. Was this tip helpful?',
 cap_mg='Houseboat inclusions ellaam WhatsApp-il message aayi vaangi vekkuka. Cruise hours, meals, AC timing ellaam ezhuthi vaangiyaal aabathilla. Tips upakaarapettol?')

