# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd173', 'award_trip', 'B', 'veranda', 'അവാർഡ് ട്രിപ്പിൽ സെഷനുകൾ ഉണ്ടോ?', [('A', 'wide', 'ബാലാ, അവാർഡ് ട്രിപ്പിൽ സെഷനുകൾ ഉണ്ടോ?'), ('V', 'V', 'ശാന്തേ, അത് ഓരോരുത്തരുടെ ആവശ്യാനുസരണം മാറ്റങ്ങൾ വരുത്താവുന്നതാണ്.'), ('A', 'A', 'അതിന് എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ആദ്യം തന്നെ ബോട്ടുകാരുമായി സംസാരിച്ച് സമയം ഉറപ്പാക്കണം.'), ('V', 'V', 'ഒറ്റ കോൺടാക്റ്റ് വഴി മാത്രം കാര്യങ്ങൾ ഏകോപിപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ കോൺടാക്റ്റ് വിളിക്കാം.')],
 'സെഷനുകൾ ഉണ്ടെങ്കിൽ\nമുൻപേ പറയുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='അവാർഡ് യാത്രകളിൽ സെഷനുകൾ ഉണ്ടെങ്കിൽ മുൻകൂട്ടി പറയുക. ഒറ്റ കോൺടാക്റ്റ് വഴി കാര്യങ്ങൾ ചെയ്യുക. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning sessions on an award trip? Inform in advance and use a single contact. Send this to your travel group.',
 cap_mg='Award trip-il session-ukal undo? Munkootty parayuka. Otta contact vazhi karyangal cheyyuka. Koottukarkku ithu aychu kodukku.')
