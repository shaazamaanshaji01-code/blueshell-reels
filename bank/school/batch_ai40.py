# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd177', 'pta_planner', 'B', 'veranda', '3 കാര്യം: സ്കൂൾ ബോട്ട് യാത്ര', [('A', 'wide', 'ബാലാ, സ്കൂൾ ബോട്ട് യാത്രയ്ക്ക് എന്തൊക്കെ വേണം?'), ('V', 'V', 'ശാന്തേ, ആളുകളുടെ എണ്ണം, കുട്ടികളുടെ വയസ്സ്, ബോർഡിങ് പോയിന്റ് എന്നിവ പ്രധാനമാണ്.'), ('A', 'A', 'ഇവ എപ്പോഴാണ് പറയേണ്ടത്?'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ കൃത്യമായ വിവരങ്ങൾ ബോട്ട് ഉടമയ്ക്ക് നൽകണം.'), ('V', 'V', 'മാറ്റങ്ങൾ ഉണ്ടായാൽ മുൻകൂട്ടി അറിയിക്കുന്നത് പ്രശ്നങ്ങൾ ഒഴിവാക്കും.'), ('A', 'wide', 'ഞാൻ ഇക്കാര്യം ബാക്കി ഗ്രൂപ്പിൽ പറയാം.')],
 'കൃത്യമായ കണക്ക്\nകുഴപ്പമില്ലാത്ത യാത്ര', topics.CTAS['school'][0], theme='new',
 cap_ml='സ്കൂൾ ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. കണക്കുകൾ കൃത്യമായി നൽകുക.',
 cap_en='Three things to know when planning a school boat trip. Keep numbers and details accurate.',
 cap_mg='School boat trip plan cheyyumbol ariyendaya 3 karyangal. Details correct aayirikkuka.')

duo('scd178', 'tuition_centre', 'B', 'park', 'ട്യൂഷൻ ട്രിപ്പിൽ ആര് സംസാരിക്കണം?', [('A', 'wide', 'അനന്തു, ട്യൂഷൻ ട്രിപ്പിന് സംസാരിക്കാൻ ഒരാൾ മതിയോ?'), ('V', 'V', 'ഗായത്രീ, അതെ, ഒരു ഒഫീഷ്യൽ സംഘാടകൻ മാത്രം സംസാരിക്കുന്നതാണ് നല്ലത്.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് ഒരാൾ മാത്രം മതിയെന്ന് പറയുന്നത്?'), ('V', 'wide', 'ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒറ്റ കോൺടാക്റ്റ് വഴി കാര്യങ്ങൾ സംസാരിക്കണം.'), ('V', 'V', 'സമയവും ബോർഡിങ് പോയിന്റും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ഞാൻ തന്നെ ബാക്കി കാര്യങ്ങൾ സംസാരിക്കാം.')],
 'ഒറ്റ കോൺടാക്റ്റ്\nവ്യക്തത ഉറപ്പ്', topics.CTAS['school'][0], theme='faq',
 cap_ml='ട്യൂഷൻ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാൾ മാത്രം സംസാരിക്കുന്നത് എന്തിനാണ് എന്ന് നോക്കാം. ആശയക്കുഴപ്പം ഒഴിവാക്കാം.',
 cap_en='Why only one coordinator should speak for the tuition trip. Avoids confusion.',
 cap_mg='Tuition trip-nu oraal mathram samsarikkunnath enthukondu ennu nokku. Confusion ozhivakkuka.')
