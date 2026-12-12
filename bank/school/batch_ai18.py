# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd075', 'school_teacher', 'A', 'classroom', 'സ്കൂൾ ട്രിപ്പിൽ എണ്ണം കൃത്യമായി പറയണോ?', [('A', 'wide', 'ആദർശേ, ട്രിപ്പിന് കുട്ടികളുടെ എണ്ണം ചോദിക്കുമ്പോൾ പലർക്കും ടെൻഷനാണ്'), ('V', 'V', 'നിമ്മീ, എണ്ണത്തിൽ മാറ്റം വന്നാൽ എന്താകും സ്ഥിതി?'), ('A', 'A', 'ഓരോ ബോട്ടിനും അതിന്റേതായ നിയമങ്ങളും ആളുകളുടെ പരിധിയുമുണ്ട്'), ('V', 'wide', 'കൃത്യമായ എണ്ണം മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പിക്കുക')],
 'എണ്ണം കൃത്യമാക്കുക\nസൂക്ഷിച്ച് സംസാരിക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ കുട്ടികളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ഇത് ബോട്ട് മാറുന്നതിന് അനുസരിച്ച് വ്യത്യാസപ്പെടാം. കൃത്യമായ വിവരം മുൻകൂട്ടി വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.',
 cap_en='Student count is crucial when planning a school trip. It varies by boat and day. Always get the exact details confirmed in writing via WhatsApp.',
 cap_mg='School trip plan cheyumbol kuttikalude ennam romba important aanu. Boat marubadukalku anusrithamayi ithu maarum. WhatsApp vazhi details confirm cheyyuka.')

duo('scd076', 'college_rep', 'B', 'railway', 'കോളേജ് ട്രിപ്പിൽ സമയം തെറ്റിയാൽ എന്ത്?', [('A', 'wide', 'ദിനേശേ, ബോർഡിങ് പോയിന്റിൽ എത്താൻ വൈകിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഷീബേ, സമയം മാറിയാൽ ബോട്ട് യാത്ര മുടങ്ങുമോ?'), ('A', 'A', 'ബോർഡിങ് സമയവും സ്ഥലവും നേരത്തെ ചോദിച്ച് മനസ്സിലാക്കണം'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്')],
 'സമയം പാലിക്കുക\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പിൽ ബോർഡിങ് സമയവും സ്ഥലവും കൃത്യമായി അറിഞ്ഞിരിക്കണം. ചെറിയ പാളിച്ചകൾ യാത്രയെ ബാധിക്കാം. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുക.',
 cap_en='Boarding time and location are very small details that matter a lot. Always confirm these schedules on WhatsApp before starting your college trip.',
 cap_mg='College tripil boarding time romba mukhyamanu. Details ellam WhatsApp vazhi confirm cheyyuka.')

duo('scd077', 'pta_planner', 'A', 'veranda', 'പിടിഎ ട്രിപ്പിൽ ആര് സംസാരിക്കും?', [('A', 'wide', 'ബാലാ, പലരും ചേർന്ന് സംസാരിച്ചാൽ കാര്യങ്ങൾ കുഴപ്പത്തിലാകും'), ('V', 'V', 'ശാന്തേ, പിന്നെ ആരെയാണ് ഇതിനായി ചുമതലപ്പെടുത്തേണ്ടത്?'), ('A', 'A', 'ഒരു പ്രധാന വ്യക്തി മാത്രം എല്ലാ കാര്യങ്ങളും സംസാരിക്കുക'), ('V', 'wide', 'മാറ്റങ്ങൾ വരുമ്പോൾ അത് കൃത്യമായി രേഖപ്പെടുത്തുക')],
 'ഒരാൾ മാത്രം സംസാരിക്കുക\nകാര്യങ്ങൾ വ്യക്തമാക്കുക', topics.CTAS['school'][0], theme='new',
 cap_ml='പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരാൾ മാത്രം സംസാരിക്കുന്നതാണ് നല്ലത്. എല്ലാ വിവരങ്ങളും കൃത്യമായി വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക.',
 cap_en='It is best for a single person to coordinate with the operator to avoid confusion during PTA trips. Get everything confirmed in writing.',
 cap_mg='PTA trip plan cheyumbol oralaal mathram karyangal samsarikunnathanu nallathu. Details WhatsApp vazhi confirm cheyyuka.')
