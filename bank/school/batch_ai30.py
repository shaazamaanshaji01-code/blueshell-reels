# school: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd130', 'college_rep', 'B', 'office', 'കോളേജ് ട്രിപ്പിൽ ഒരാൾ മാത്രം\nസംസാരിച്ചാൽ മതിയോ?', [('A', 'wide', 'രാഹുലേ, കോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാളെ മാത്രം കോൺടാക്ട് പേഴ്സൺ ആയി വെക്കുന്നതാണ് നല്ലത്.'), ('V', 'V', 'നേഹേ, പലരും ഒരേ കാര്യം ചോദിച്ചാൽ ആശയക്കുഴപ്പം ഉണ്ടാവില്ലേ?'), ('A', 'A', 'അതുകൊണ്ടാണ് ടീച്ചറോ റെപ്പോ മാത്രം സംസാരിക്കണം എന്ന് പറയുന്നത്.'), ('V', 'wide', 'വിവരങ്ങൾ എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങണം.')],
 'ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ\nഒരാൾ സംസാരിക്കൂ', topics.CTAS['school'][0], theme='new',
 cap_ml='കോളേജ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ഒരു കോർഡിനേറ്റർ മാത്രം സംസാരിക്കുന്നത് കാര്യങ്ങൾ എളുപ്പമാക്കും. റൂട്ട്, സമയം എന്നിവയെല്ലാം വാട്സാപ്പിൽ കൃത്യമായി ചോദിക്കണം. നിങ്ങളുടെ കോളേജ് ട്രിപ്പ് ആരാണ് പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='Having a single point of contact simplifies college trip planning. Get all details like route and timing in writing via WhatsApp. Who is planning your college trip?',
 cap_mg='College trip plan cheyyumpol oraal mathram samsarikkunnathaanu nallathu. Route-um samayavum okke WhatsApp-il chodichu urappikkanam. Ningalude college trip aaraanu plan cheyyunnathu?')

duo('scd132', 'ncc_nss', 'A', 'jetty', 'എൻസിസി ക്യാമ്പ് കഴിഞ്ഞുള്ള\nയാത്ര പ്ലാൻ ചെയ്യുമ്പോഴോ?', [('A', 'wide', 'അജ്മലേ, ക്യാമ്പ് കഴിഞ്ഞ് വരുന്ന ഗ്രൂപ്പുകൾ ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി ചോദിക്കണം.'), ('V', 'V', 'ഫാത്തിമാ, സമയം മാറിയാൽ ബോട്ട് കിട്ടാൻ ബുദ്ധിമുട്ടാവില്ലേ?'), ('A', 'A', 'അതെ, ഓരോ ദിവസത്തെയും ഷെഡ്യൂൾ അനുസരിച്ചാണ് ബോട്ട് വരുന്നത്.'), ('V', 'wide', 'ചെക്ക് ഇൻ സമയം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.')],
 'സമയം കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['school'][0], theme='new',
 cap_ml='എൻസിസി അല്ലെങ്കിൽ എൻഎസ്എസ് ഗ്രൂപ്പുകൾ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിങ് പോയിന്റിനെക്കുറിച്ച് വ്യക്തത വരുത്തണം. ചെക്ക് ഇൻ സമയം കൃത്യമായി പാലിക്കുന്നത് നല്ലതാണ്. നിങ്ങൾ സമയം ചോദിച്ചു ഉറപ്പിക്കാറുണ്ടോ?',
 cap_en='NCC/NSS groups should clarify boarding points before the trip. It is important to adhere to check-in times for a smooth experience. Do you confirm the check-in time?',
 cap_mg='NCC/NSS groups boarding point-ine kurichu chodichu manassilaakkanam. Check-in samayam krithyamayi palikkanam. Ningal samayam chodichu urappikkaarundo?')

duo('sct134', 'college_rep', 'A', 'balcony', '3 കാര്യം:\nകോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'വിവേക്, ആദ്യം, ഒരാൾ മാത്രം സംസാരിക്കുക. രണ്ടാമത്, എണ്ണവും വയസ്സും കൃത്യമായി പറയുക.'), ('V', 'V', 'അമ്മൂ, മൂന്നാമത്തെ കാര്യം എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'റൂട്ടും ഭക്ഷണവും സമയവും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'ഇത്രയും ചെയ്താൽ കോളേജ് ട്രിപ്പ് അടിപൊളിയാക്കാം.')],
 'വിവരങ്ങൾ എല്ലാം\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['school'][0], theme='tip',
 cap_ml='കോളേജ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ആശയവിനിമയത്തിലെ വ്യക്തത യാത്ര കൂടുതൽ സുഖകരമാക്കും. നിങ്ങളുടെ കോളേജ് ട്രിപ്പ് എന്ന് തുടങ്ങുന്നു?',
 cap_en='Follow these 3 tips when planning a college houseboat trip. Clear communication ensures a better experience. When does your college trip start?',
 cap_mg='College trip plan cheyyumpol ee 3 karyangal sradhikku. Samsarikkumpol vyakthatha undayirikkanam. Ningalude college trip ennaanu thudangunnathu?')

