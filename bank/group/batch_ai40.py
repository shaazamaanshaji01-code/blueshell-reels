# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd198', 'bachelor_trip', 'A', 'jetty', 'ബാച്ചിലർ ട്രിപ്പിന് പാട്ട് വെക്കാമോ?\nരാത്രിയിലെ നിയമങ്ങൾ അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, പലർക്കും രാത്രി വലിയ ശബ്ദത്തിൽ പാട്ട് വെക്കണം.'), ('V', 'V', 'ഫാത്തിമാ, എന്നാൽ കായലിലെ നിയമങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ചില ബോടുകളിൽ സമയപരിധി കർശനമാണ്.'), ('V', 'wide', 'നിയമങ്ങൾ ബുക്കിങ്ങിന് മുൻപ് തന്നെ ചോദിച്ചറിയുക.')],
 'യാത്ര ആസ്വദിക്കാൻ കായലിലെ\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['group'][0], theme='crm',
 cap_ml='ബാച്ചിലർ സംഘങ്ങൾ ആലപ്പുഴ ബോട്ട് യാത്രകളിൽ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യമാണിത്. പാട്ട് വെക്കുന്നതുമായി ബന്ധപ്പെട്ട നിയമങ്ങൾ ഓരോ ബോട്ടിനും മാറും. ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know the rules about music and night time before your bachelor trip in Alleppey. Comment GROUP to learn more.',
 cap_mg='Bachelor trip-il pattuvekkamo? Rathri rules ennanu? Ithu mumbay chodikkanam. Group ennu comment cheyyu.')

duo('grd199', 'office_friends', 'A', 'office', 'ഓഫീസ് കൂട്ടായ്മയ്ക്ക് രണ്ട് ബോട്ട്\nആവശ്യമായി വന്നാൽ എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, വലിയ ടീം ആണെങ്കിൽ ഒരു ബോട്ട് തികഞ്ഞെന്നുവരില്ല.'), ('V', 'V', 'നേഹേ, രണ്ട് ബോട്ട് എടുത്താൽ എങ്ങനെ കോർഡിനേറ്റ് ചെയ്യും?'), ('A', 'A', 'രണ്ട് ബോടുകളുടെയും റൂട്ടും സമയവും ഒന്നാക്കാൻ ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'പരസ്പരം ബന്ധപ്പെടാൻ വാട്സാപ്പ് ഗ്രൂപ്പ് ഉണ്ടാക്കുക.')],
 'വലിയ സംഘമാണെങ്കിൽ കൃത്യമായ\nആസൂത്രണം ആവശ്യമാണ്.', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് ട്രിപ്പുകൾക്ക് വലിയ സംഘങ്ങൾ വരുമ്പോൾ രണ്ട് ബോട്ട് വേണ്ടിവരാം. ഇവ എങ്ങനെ ഒപ്പത്തിനൊപ്പം കൊണ്ടുപോകാം എന്ന് നോക്കാം. ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning for a large office gang on Alleppey backwaters? Here is how to coordinate multiple boats. Comment GROUP for details.',
 cap_mg='Office trip-il kooduthal per undel randu boat vendivaram. Ithu engane plan cheyyam? Group ennu comment cheyyu.')

duo('grd201', 'bachelor_trip', 'B', 'homestay', 'യാത്രയ്ക്കിടയിൽ ആളുകൾ കൂടിയാൽ\nബോട്ട് മാറാൻ പറ്റുമോ?', [('A', 'wide', 'ജോമോനേ, പെട്ടെന്ന് പ്ലാൻ മാറി കൂടുതൽ ആളുകൾ എത്താം.'), ('V', 'V', 'ടീനേ, ഈ അവസ്ഥയിൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ആദ്യം തന്നെ ബോട്ട് ഓപ്പറേറ്ററോട് ഈ കാര്യം സംസാരിക്കുക.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'അപ്രതീക്ഷിത മാറ്റങ്ങൾ വന്നാൽ\nഉടൻ തന്നെ ബന്ധപ്പെടുക.', topics.CTAS['group'][0], theme='crm',
 cap_ml='യാത്ര തുടങ്ങുന്നതിന് മുൻപ് ആളെണ്ണം മാറിയാൽ ചെയ്യേണ്ട കാര്യങ്ങൾ. ബുക്കിംഗ് വിവരങ്ങൾ കൃത്യമായി ചോദിച്ചറിയുക. ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What happens if your group size changes right before your Alleppey trip? Always check in writing. Comment GROUP.',
 cap_mg='Yathraykkiidayil alennam koodiyal enthu cheyyum? Ethu mumbay chodhichariyuka. Group ennu comment cheyyu.')
