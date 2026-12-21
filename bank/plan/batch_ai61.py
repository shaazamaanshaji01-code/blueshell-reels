# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld306', 'nri_family', 'B', 'home', 'നാട്ടിലെത്തുമ്പോൾ ഹൗസ്ബോട്ട്\nപ്ലാൻ ചെയ്യുന്ന ഗൾഫുകാർക്ക്', [('A', 'wide', 'അരുണേ, ഞാൻ അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ ഫാമിലി ആയി ഒരു ബോട്ട് യാത്ര പോകണം.'), ('V', 'V', 'സ്നേഹേ, നല്ല തീരുമാനമാണ്, പക്ഷേ ആൾക്കാരുടെ എണ്ണം അനുസരിച്ച് വേണം ബോട്ട് നോക്കാൻ.'), ('A', 'A', 'കുട്ടികൾ ഉള്ളപ്പോൾ എന്തെങ്കിലും പ്രത്യേകം ശ്രദ്ധിക്കാനുണ്ടോ?'), ('V', 'wide', 'കുട്ടികൾക്ക് ചേരുന്ന ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'അതുപോലെ കുട്ടികൾ ഡെക്കിലും വശങ്ങളിലും നിൽക്കുമ്പോൾ ശ്രദ്ധ വേണം.'), ('A', 'wide', 'ഈ കാര്യം ഞാൻ തീർച്ചയായും ഓർത്തിരിക്കും.')],
 'ഈ വീഡിയോ നാട്ടിലുള്ള\nപ്രവാസികൾക്ക് അയക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='അവധിക്ക് നാട്ടിലെത്തുന്ന പ്രവാസികൾക്കായി ഒരു ആലപ്പുഴ യാത്ര. കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സുരക്ഷാ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഈ വീഡിയോ പ്രവാസികളായ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a family trip to Alleppey this vacation? Keep safety first, especially with kids. Send this reel to your NRI friends.',
 cap_mg='Nattilethumpol houseboat plan cheyyunna Gulf-ukar ee karyangal sradhikkuka. Ithu NRI friends-inu ayachu kodukku.')
