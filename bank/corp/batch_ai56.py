# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd240', 'award_trip', 'B', 'veranda', 'അവാർഡ് ട്രിപ്പിൽ സെഷനുകൾ വെക്കാമോ?', [('A', 'wide', 'ബാലാ, അവാർഡ് ട്രിപ്പിൽ സെഷനുകൾ വെക്കാമോ?'), ('V', 'V', 'ശാന്തേ, അത് ബോട്ടിലെ സൗകര്യങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'ഞങ്ങൾക്ക് ചെറിയ മീറ്റിംഗ് നടത്തണം.'), ('V', 'wide', 'ആദ്യം തന്നെ ബോട്ട് ഓപ്പറേറ്ററോട് ഇത് ചോദിക്കുക.'), ('V', 'V', 'സ്ഥല സൗകര്യം ഉണ്ടെന്ന് ഉറപ്പുവരുത്തുക.'), ('A', 'A', 'സമയം എപ്പോൾ അറിയിക്കണം?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്ത് തന്നെ ആവശ്യങ്ങൾ പറയുക.'), ('A', 'wide', 'ഞാൻ ഇത് സംസാരിച്ചു നോക്കാം.')],
 'അവാർഡ് ട്രിപ്പ് സെഷനുകൾക്ക്\nമുൻകൂട്ടി അനുമതി വാങ്ങുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് ട്രിപ്പിൽ സെഷനുകൾ വെക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ആലപ്പുഴ ബോട്ട് ഹൗസ് യാത്ര കൂടുതൽ മികച്ചതാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to note when planning sessions on an award trip. This helps make your Alleppey houseboat trip better. Send this information to your friends.',
 cap_mg='Award trip-il sessions vekkumbol sreddikkenda karyangal. Alappuzha boat house yatra kooduthal mittakkukal sahayikkum.')
