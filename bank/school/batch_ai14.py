# school: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd057', 'school_teacher', 'A', 'classroom', 'സ്കൂൾ ടൂറിന് എനിക്ക്\nപേടിയാണ് മാഷേ!', [('A', 'wide', 'ആദർശേ, അമ്പത് കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര പോകാൻ പേടിയാകുന്നു.'), ('V', 'V', 'നിമ്മീ, എന്താണ് അത്ര വലിയ വിഷയം? പറയൂ.'), ('A', 'A', 'സുരക്ഷയും ബോട്ടിന്റെ സമയവും കൃത്യമായി അറിയണ്ടേ?'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'സംശയങ്ങൾ വാട്സാപ്പിൽ\nഎഴുതി ഉറപ്പാക്കൂ', topics.CTAS['school'][0], theme='crm',
 cap_ml='സ്കൂൾ യാത്രകൾ പ്ലാൻ ചെയ്യുമ്പോൾ കുട്ടികളുടെ സുരക്ഷയും ബോട്ടിന്റെ സമയവും വളരെ പ്രധാനമാണ്. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ മെസ്സേജായി വാങ്ങി സൂക്ഷിക്കുന്നത് ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കും. നിങ്ങളുടെ സ്കൂൾ ട്രിപ്പ് എന്നാണ്?',
 cap_en='When planning school trips, child safety and boat timings are crucial. Get all details in writing via WhatsApp to avoid confusion. When is your school trip planned?',
 cap_mg='School yathrakal plan cheyyumbol kuttikalude suraksha crucial aanu. Ellam WhatsAppil ezhuthi vanguka. Ningalude school trip ennanu?')

duo('scd059', 'pta_planner', 'A', 'veranda', 'പിടിഎ ട്രിപ്പ്:\nവയസ്സ് പറയണോ?', [('A', 'wide', 'ബാലാ, കുട്ടികളുടെ എണ്ണം മാത്രം പറഞ്ഞാൽ പോരേ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യാൻ?'), ('V', 'V', 'ശാന്തേ, പോരാ, കൃത്യമായ എണ്ണവും വയസ്സും മുൻകൂട്ടി പറയണം.'), ('A', 'A', 'അത് എന്തിനാണെന്ന് അറിയാമോ?'), ('V', 'wide', 'ലൈഫ് ജാക്കറ്റ് ക്രമീകരിക്കാൻ വയസ്സ് കൃത്യമായി പറയണം.')],
 'കൃത്യമായ വയസ്സ്\nസുരക്ഷിതമായ യാത്ര', topics.CTAS['school'][0], theme='new',
 cap_ml='പിടിഎ ട്രിപ്പ് ആസൂത്രണം ചെയ്യുമ്പോൾ കുട്ടികളുടെ കൃത്യമായ എണ്ണവും വയസ്സും പറയണം. ഇത് അനുയോജ്യമായ ലൈഫ് ജാക്കറ്റുകൾ ഉറപ്പാക്കാൻ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് trip എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Share the exact count and age of children when planning PTA trips to ensure proper life jackets. Comment TRIP for details.',
 cap_mg='PTA trip plan cheyyumbol kuttikalude krithyamaya ennavum vayassum parayanam. Kooduthal vivarangalkk trip enn comment cheyyu.')

duo('scd060', 'ncc_nss', 'B', 'jetty', 'പെർമിഷൻ ലെറ്റർ\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, എൻ.സി.സി. ക്യാമ്പ് യാത്രയ്ക്ക് പ്രത്യേക അനുമതി വേണോ?'), ('V', 'V', 'ഫാത്തിമാ, സ്ഥാപനത്തിന്റെ അനുമതി പത്രങ്ങൾ കയ്യിൽ കരുതണം.'), ('A', 'A', 'ബോർഡിംഗ് സമയത്ത് ഇത് ചോദിക്കുമോ?'), ('V', 'wide', 'യാത്ര സുഗമമാക്കാൻ രേഖകൾ മുൻകൂട്ടി കരുതുക.')],
 'രേഖകൾ കരുതുക\nസുരക്ഷിതരാവുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='എൻ.സി.സി, എൻ.എസ്.എസ് യാത്രകളിൽ ആവശ്യമായ അനുമതി പത്രങ്ങൾ മുൻകൂട്ടി കരുതുന്നത് സഹായകരമാകും. കൂടുതൽ സംശയങ്ങൾക്ക് trip എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Always carry required institutional permission letters for NCC/NSS trips. Comment TRIP to know more tips.',
 cap_mg='NCC NSS tripsil avashyamaya permission letters kayyil karuthuka. Kooduthal ariyan trip enn comment cheyyu.')

duo('sct061', 'pta_planner', 'B', 'canal', '3 കാര്യം:\nസ്കൂൾ ടൂർ സുരക്ഷ', [('A', 'wide', 'സുനിലേ, കുട്ടികളുടെ യാത്രയിൽ പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'പ്രിയേ, ഒരാൾ മാത്രം കോൺടാക്റ്റ് ആവുക, എണ്ണവും വയസ്സും പറയുക.'), ('A', 'A', 'മറ്റൊരു പ്രധാന കാര്യം എന്താണ്?'), ('V', 'wide', 'ഡെക്കിൽ കുട്ടികളെ സദാസമയവും നിരീക്ഷിക്കുക.')],
 'സുരക്ഷ പ്രധാനം\nയാത്ര സന്തോഷകരം', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ യാത്രകളിൽ കുട്ടികളുടെ സുരക്ഷ ഉറപ്പാക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഡെക്കിൽ കുട്ടികളെ എപ്പോഴും ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് trip എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Follow these 3 tips for a safe school trip to Alleppey backwaters. Keep children supervised at all times. Comment TRIP for details.',
 cap_mg='School yathrakalil kuttikalude surakshaykkaayi ee 3 karyangal shraddhikkuka. Kooduthal vivarangalkk trip enn comment cheyyu.')

