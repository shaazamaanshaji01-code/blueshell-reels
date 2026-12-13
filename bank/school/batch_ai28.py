# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd117', 'college_rep', 'A', 'jetty', 'Students-ne deck-il engane nokkanam?\nകോളേജ് ട്രിപ്പിൽ ശ്രദ്ധിക്കാൻ\nഈ കാര്യം അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, ഡെക്കിൽ നിൽക്കുമ്പോൾ കുട്ടികളെ നിയന്ത്രിക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെയാണ് സുരക്ഷിതമായി ഡെക്കിൽ ആളുകളെ നിർത്തേണ്ടത്?'), ('A', 'A', 'എല്ലാ സമയത്തും കുട്ടികളുടെ മേൽ ഒരു കൺട്രോൾ വേണം.'), ('V', 'wide', 'അധ്യാപകരുടെയോ സംഘാടകരുടെയോ മേൽനോട്ടം നിർബന്ധമാണ്.')],
 'ഡെക്കിലെ നിരീക്ഷണം\nവളരെ അത്യാവശ്യമാണ്', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പിൽ ഡെക്കിൽ കുട്ടികളെ എങ്ങനെ ശ്രദ്ധിക്കണം? സുരക്ഷാ മുൻകരുതലുകൾ എന്തൊക്കെയാണ്? ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to supervise students on the deck during college trips? What safety precautions to take? Send this to your college friends.',
 cap_mg='College trip-il deck-il kuttikale engane shraddhikkanam? Safety munkaruthalukal entokkeyanu? Trip plan cheyyunna kuttukarkku ee reel anachu kodukkuka.')

duo('sct118', 'pta_planner', 'A', 'office', '3 കാര്യം: പിടിഎ ട്രിപ്പ് പ്ലാൻ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ\nഇതാദ്യമായി അറിയുന്നവർ', [('A', 'wide', 'രാഹുലേ, പിടിഎ മീറ്റിംഗിൽ ട്രിപ്പ് ചർച്ച ചെയ്യുമ്പോൾ ആര് സംസാരിക്കും?'), ('V', 'V', 'നേഹേ, ഒറ്റയാൾ മാത്രം കാര്യങ്ങൾ സംസാരിച്ചാൽ പോരെ?'), ('A', 'A', 'ഒരു പ്രധാന സംഘാടകൻ മാത്രം എല്ലാ കാര്യങ്ങളും സംസാരിക്കുക.'), ('V', 'wide', 'വ്യക്തതയ്ക്കായി വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nവിജയം തരും', topics.CTAS['school'][0], theme='tip',
 cap_ml='പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='What are the key points to consider when planning a PTA trip? Get details in writing on WhatsApp. Send this to someone who needs to see it.',
 cap_mg='PTA trip plan cheyyumbol shraddhikkendya pradhana karyangal entokkeyanu? WhatsApp-il vivarangal ezhuthi vanguka. Ee vivaram matravarakku anachu kodukkuka.')

duo('scd119', 'ncc_nss', 'A', 'canal', 'എൻസിസി ട്രിപ്പിൽ പെർമിഷൻ ലെറ്റർ\nനിങ്ങൾ അറിഞ്ഞിരിക്കേണ്ടത്\nഇതാദ്യമായി കേൾക്കുന്നു', [('A', 'wide', 'സുനിലേ, എൻസിസി അല്ലെങ്കിൽ എൻഎസ്എസ് ട്രിപ്പുകൾക്ക് പെർമിഷൻ വേണോ?'), ('V', 'V', 'പ്രിയേ, സ്ഥാപനത്തിന്റെ അനുമതി പത്രം നിർബന്ധമാണോ?'), ('A', 'A', 'ആവശ്യമായ പെർമിഷൻ ലെറ്ററുകൾ മുൻകൂട്ടി കരുതുക.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള രേഖകൾ കയ്യിൽ കരുതുന്നത് നന്ന്.')],
 'രേഖകൾ കയ്യിൽ\nകരുതുക എപ്പോഴും', topics.CTAS['school'][0], theme='faq',
 cap_ml='എൻസിസി ട്രിപ്പുകൾക്ക് പെർമിഷൻ ലെറ്റർ ആവശ്യമുണ്ടോ? സ്ഥാപനത്തിന്റെ നിയമങ്ങൾ അനുസരിച്ച് പ്രവർത്തിക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Are permission letters needed for NCC trips? Follow institutional rules accordingly. Send this to someone who needs to see it.',
 cap_mg='NCC trip-ukalkku permission letter avasyamundo? Sthapanathinte niyamangal anusarichu pravarthikkuka. Ee vivaram matravarakku anachu kodukkuka.')

duo('scd120', 'school_teacher', 'B', 'balcony', 'ബോർഡിങ് പോയിന്റ് മാറ്റാൻ പറ്റുമോ\nട്രിപ്പ് സമയത്ത്\nഈ അബദ്ധം പറ്റരുത്', [('A', 'wide', 'വിവേക്, യാത്ര തുടങ്ങുന്നതിന് മുൻപ് ബോർഡിങ് പോയിന്റ് മാറ്റാമോ?'), ('V', 'V', 'അമ്മൂ, സമയം തെറ്റിയാൽ എന്ത് ചെയ്യും എന്ന് ആശങ്കയുണ്ടോ?'), ('A', 'A', 'ബോർഡിങ് സമയവും സ്ഥലവും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nഉറപ്പുവരുത്തുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുന്നത് നല്ലതാണ്. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Understand boarding points and timing clearly. It's best to get this in writing on WhatsApp. Send this to someone who needs to see it.",
 cap_mg='Boarding point-um samayavum krrithyamayi chodichu manassilakkuka. WhatsApp-il ithu ezhuthi vangunnathu nallathanu. Ee vivaram suhruthukkarkku anachu kodukkuka.')

duo('sct121', 'college_rep', 'A', 'sunset', 'കോളേജ് ട്രിപ്പിൽ എണ്ണം മാറിയാൽ\nപാനിക് ആകേണ്ടതില്ല\nഇത് ചെയ്യൂ', [('A', 'wide', 'ലിജോ, ട്രിപ്പിന് തൊട്ടുമുമ്പ് കുട്ടികളുടെ എണ്ണത്തിൽ വ്യത്യാസം വന്നാൽ?'), ('V', 'V', 'രശ്മീ, ആകെ കൺഫ്യൂഷൻ ആകുന്നുണ്ടോ ഈ അവസ്ഥയിൽ?'), ('A', 'A', 'ഉടൻ തന്നെ ബോട്ട് ഓപ്പറേറ്ററെ വിളിച്ച് വിവരം പറയുക.'), ('V', 'wide', 'മാറ്റങ്ങൾ വരുമ്പോൾ കൃത്യമായി സംസാരിച്ച് പരിഹരിക്കുക.')],
 'മാറ്റങ്ങൾ ഉടൻ\nപറഞ്ഞു തീർക്കുക', topics.CTAS['school'][0], theme='tip',
 cap_ml='കോളേജ് ട്രിപ്പിൽ കുട്ടികളുടെ എണ്ണം മാറിയാൽ എന്ത് ചെയ്യണം? ഉടൻ തന്നെ ഓപ്പറേറ്ററെ അറിയിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if student counts change on a college trip? Inform the operator immediately. Send this to someone who needs to see it.',
 cap_mg='College trip-il kuttikalude ennam mariyal entu cheyyanam? Udan thanne operator-e ariyikkuka. Ee vivaram kuttukarkku anachu kodukkuka.')

