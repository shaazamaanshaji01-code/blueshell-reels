# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld157', 'nri_family', 'B', 'home', 'നാട്ടിൽ വരുമ്പോൾ\nബോട്ടിന് മുൻപ് ഒരു രാത്രി സ്റ്റേ?', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ എയർപോർട്ടിൽ നിന്ന് നേരെ ബോട്ടിലേക്ക് കയറാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, പറ്റും, പക്ഷെ ഫ്ലൈറ്റ് വൈകിയാൽ ബോട്ട് കിട്ടാൻ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'അപ്പോൾ തലേദിവസം തന്നെ ആലപ്പുഴയിൽ എത്തുന്നത് ആയിരിക്കും നല്ലത് അല്ലെ?'), ('V', 'wide', 'അതാണ് നല്ലത്, ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്താൽ കുട്ടികൾക്കും മുതിർന്നവർക്കും ക്ഷീണം ഉണ്ടാവില്ല.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയത്തിന് കൃത്യമായി എത്താനും സാധിക്കും.'), ('A', 'wide', 'അത് ശരിയാണ്, എന്നാൽ ഒരു ദിവസം മുൻപേ റൂം എടുക്കാം.')],
 'യാത്ര സുഖകരമാക്കാൻ\nനേരത്തെ എത്തൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിൽ എത്തുമ്പോൾ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ചെക്ക് ഇൻ സമയം മിസ്സ് ആവാതിരിക്കാൻ ഒരു രാത്രി മുൻപേ എത്തുന്നത് ആലോചിക്കൂ. നിങ്ങൾക്ക് എപ്പോഴാണ് യാത്ര?',
 cap_en='Coming home for holidays? Plan your houseboat check-in carefully to avoid missing the cruise. Do you prefer staying a night before?',
 cap_mg='Nattil ethumbon Alleppey boat plan undo? Check-in time miss aavathe nokkanam. Ningal eppozhanu varunnathu?')
