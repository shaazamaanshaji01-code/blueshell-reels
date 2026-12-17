# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd254', 'online_booker', 'B', 'home', 'എസി രാത്രി മാത്രം ആണോ?\nഇത് ചോദിച്ചു ഉറപ്പിക്കണം', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ടിൽ എപ്പോഴും എസി കിട്ടില്ലേ? ഫോട്ടോയിൽ കണ്ടിരുന്നല്ലോ.'), ('V', 'V', 'സ്നേഹേ, പല ബോട്ടുകളിലും എസി രാത്രി മാത്രമാണ് പ്രവർത്തിക്കുക.'), ('A', 'A', 'ഉച്ചയ്ക്ക് നല്ല ചൂടുണ്ടാവില്ലേ? അപ്പോൾ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ജനറേറ്ററിൽ ആണ് എസി പ്രവർത്തിക്കുന്നത്, അതുകൊണ്ട് കൃത്യമായ സമയം ചോദിക്കണം.'), ('V', 'V', 'എത്ര മണി മുതൽ എത്ര മണി വരെ എസി കിട്ടും എന്നത് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'അത് നന്നായി, അല്ലെങ്കിൽ ചൂട് കാരണം യാത്രയുടെ രസം പോയേനെ.')],
 'എസി സമയം\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗിൽ എസി സമയം വളരെ പ്രധാനമാണ്. ചില ബോട്ടുകളിൽ രാത്രി മാത്രമേ എസി ലഭ്യമാകൂ. ഇത് മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പിക്കുക.',
 cap_en='AC hours vary in houseboats. Some provide AC only at night. Make sure to get the exact AC timings in writing on WhatsApp before booking.',
 cap_mg='Houseboat-il AC hours correct aayi chodിക്കണം. Chila boat-il rathri mathrame AC undavu. Ithe kurichu kooduthal ariyo?')

duo('ckd256', 'burned_before', 'A', 'balcony', 'മഴ വന്നാൽ എന്ത് ചെയ്യും?\nക്യാൻസലേഷൻ നിയമം അറിയണം', [('A', 'wide', 'വിവേക്, ആലപ്പുഴയിൽ നല്ല മഴയാണെങ്കിൽ ബുക്കിംഗ് ക്യാൻസൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, ഓരോ ബോട്ടിനും ഓരോ ക്യാൻസലേഷൻ നിയമങ്ങളാണ് ഉള്ളത്.'), ('A', 'A', 'മഴ കാരണം യാത്ര മുടങ്ങിയാൽ പണം തിരികെ കിട്ടുമോ?'), ('V', 'wide', 'അഡ്വാൻസ് നൽകുന്നതിന് മുൻപ് റീഫണ്ട് നിയമം വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'കാലാവസ്ഥ മോശമായാൽ എന്ത് സംഭവിക്കും എന്ന് മുൻപേ എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്.'), ('A', 'wide', 'അത് ശരിയാണ്, പേയ്മെന്റ് ചെയ്യും മുൻപ് ഇത് ചോദിച്ചു വെക്കാം.')],
 'റീഫണ്ട് നിയമം\nമുൻപേ ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='മഴയോ മറ്റ് തടസ്സങ്ങളോ വന്നാൽ ബുക്കിംഗ് റീഫണ്ട് എങ്ങനെ ലഭിക്കുമെന്ന് മുൻകൂട്ടി ചോദിക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.',
 cap_en='Check the cancellation and refund rules before booking a houseboat. Ask what happens if the weather is bad and get it in writing.',
 cap_mg='Mazha vannal booking refund kimumo? Cancellation rules munpe chodichu manassilakkuka. Ithu ningal chodikarundo?')
