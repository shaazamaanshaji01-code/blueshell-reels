# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd083', 'online_booker', 'B', 'office', 'യഥാർത്ഥ ബോട്ട് വീഡിയോ ചോദിച്ചോ?', [('A', 'wide', 'രാഹുലേ, പലപ്പോഴും ഫോട്ടോകൾ കണ്ടാണ് ആളുകൾ ബുക്ക് ചെയ്യുന്നത്.'), ('V', 'V', 'നേഹേ, പിന്നെ എത്തിയ ബോട്ട് കണ്ടോ?'), ('A', 'A', 'ബോട്ടിൽ കയറുന്നതിന് മുൻപ് പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'കയ്യിലുള്ള ബോട്ടാണോ എന്ന് ഉറപ്പുവരുത്തുക.')],
 'വീഡിയോ ചോദിക്കൂ\nവ്യക്തത വരുത്തൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ഫോട്ടോ മാത്രം കണ്ട് ബോട്ട് ബുക്ക് ചെയ്യരുത്. പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങി ഉറപ്പിക്കുക. നിങ്ങൾ വീഡിയോ ചോദിക്കാറുണ്ടോ?',
 cap_en='Never book a boat by just looking at photos. Always ask for a recent video to be sure. Do you ask for videos before booking?',
 cap_mg='Photo mathram kandu boat book cheyyaruth. Puthiya video chodichu vangi urappikkuka. Ningal video chodിക്കാr undo?')

duo('ckd084', 'burned_before', 'A', 'balcony', 'കഴിഞ്ഞ തവണ വാക്ക് പാലിച്ചില്ലേ?', [('A', 'wide', 'വിവേക്, പറഞ്ഞ കാര്യങ്ങൾ ഒന്നും യാത്രയിൽ കിട്ടിയില്ല.'), ('V', 'V', 'അമ്മൂ, ഇനി ആവർത്തിക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('V', 'wide', 'രേഖാമൂലം ഉള്ള ഉറപ്പുകൾ എപ്പോഴും സഹായിക്കും.')],
 'എഴുതി വാങ്ങൂ\nവിശ്വസിച്ചു യാത്ര ചെയ്യൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='കഴിഞ്ഞ യാത്രകളിൽ വാക്ക് പാലിക്കാത്ത അനുഭവം ഉണ്ടായോ? കാര്യങ്ങൾ എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ഇനി മറക്കരുത്. ഇത്തരം പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ എന്ത് ചെയ്യും?',
 cap_en='Had a bad experience with broken promises on your last trip? Always get everything in writing on WhatsApp to avoid issues. How do you prevent such problems?',
 cap_mg='Kazhinja yathrakalil vaakku palikkatha anubhavam undayo? Karyangal ellam whatsappil ezhuthi vangan ini marakkaruth. Ithrem prasangalkk enth cheyyum?')
