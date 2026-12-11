# shoot: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd011', 'prewedding', 'B', 'sunset', 'ലൈറ്റ് നഷ്ടപ്പെട്ടപ്പോൾ', [('A', 'wide', 'ലിജോ, സൌണ്ട് ട്രാക്ക് ഇല്ലാതെ ചിത്രം മോശം ആയി.'), ('V', 'V', 'രശ്മീ, എന്താണ് പറ്റിയത്? ടൈംഗ് മിസ് ആയി.'), ('A', 'A', 'സൗണ്ട് ട്രാക്ക് എപ്പോഴും ചോദിക്കണം, വെലിംഗ് ഗ്ലാസ് ഇല്ലാതെ.'), ('V', 'wide', 'ശ്രദ്ധിക്കൂ, നേരം അറിഞ്ഞാൽ മാത്രം.')],
 'നേരം ചോദിക്കൂ\nലൈറ്റ് നേടൂ', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='പ്രീവെഡിംഗ് ഷൂട്ടിൽ ലൈറ്റിംഗ് അത്യാധികം പ്രധാനമാണ്. ഓപ്പറേറ്ററிடം നിശ്ചിത സമയം ചോദിക്കുക. നിങ്ങളുടെ ഷൂട്ട് എപ്പോഴാണ്?',
 cap_en='Lighting is key for pre-wedding shoots. Ask the operator for specific timings. When is your shoot?',
 cap_mg='Pre-wedding shoot-il lighting athyaadhikam pradhanaam. Operator-iram nishchitha samayam chodikkuka. Ningingude shoot epozhan?')

duo('shd012', 'content_creator', 'A', 'jetty', 'ഡ്രോൺ പറത്താൻ മുൻപ്', [('A', 'wide', 'അജ്മലേ, ഡ്രോൺ പറത്താൻ പെട്ടന്ന് തീരുമാനിച്ചു.'), ('V', 'V', 'ഫാത്തിമാ, അത് സുരക്ഷിതമാണോ?'), ('A', 'A', 'ഇന്ത്യൻ നിയമങ്ങൾ പരിശോധിച്ചേക്കണം, അനുമതി കിട്ടേണ്ടിവരാം.'), ('V', 'wide', 'നിയമം അറിഞ്ഞു മാത്രം പറത്തൂ.')],
 'നിയമം ചോദിക്കൂ\nപിന്നെ പറത്തൂ', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ ഡ്രോൺ ഉപയോഗിക്കാൻ മുൻപ് നിയമങ്ങൾ പരിശോധിക്കുക. അനുമതി ആവശ്യമായി വരാറുണ്ട്. നിങ്ങൾ ഡ്രോൺ ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='Check laws before using drones on houseboats. Permissions might be needed. Do you use drones?',
 cap_mg='Houseboat-il drone upayogikkanna munpar nyamangal parishodikkuka. Anumathi aavashyam avarundu. Ningu drone upayogikkarundoo?')

duo('shd013', 'family_photos', 'A', 'canal', 'കുട്ടികൾക്ക് സുരക്ഷ', [('A', 'wide', 'സുനിലേ, കുട്ടികൾ ഡെക്കിൽ ചാടുന്നു, ഡാഞ്ചർ.'), ('V', 'V', 'പ്രിയേ, എങ്ങനെ കോൺട്രോൾ ചെയ്യാം?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ധരിപ്പിക്കണം, പ്രത്യേകിച്ച് കുട്ടികൾക്ക്.'), ('V', 'wide', 'സുരക്ഷ ആദ്യം, ഫോട്ടോ ഓരേ.')],
 'ലൈഫ് ജാക്കറ്റ് ധരിപ്പിക്കൂ\nസുരക്ഷ ഉറപ്പിക്കൂ', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കുടുംബ ഫോട്ടോ സെഷനിൽ കുട്ടികളുടെ സുരക്ഷ അത്യാധികം പ്രധാനമാണ്. ലൈഫ് ജാക്കറ്റുകൾ ധരിപ്പിക്കുക. നിങ്ങളുടെ കുടുംബ ഷൂട്ട് എപ്പോഴാണ്?',
 cap_en='Child safety is crucial for family photo sessions. Ensure life jackets are worn. When is your family shoot?',
 cap_mg='Kudumb photo session-il kutikalude suraksha athyaadhikam pradhanaam. Life jackets hariippikuka. Ningingude kudumba shoot epozhan?')

duo('shd014', 'brand_shoot', 'B', 'veranda', 'ബ്രാൻഡ് ഷൂട്ട്, സ്ഥലം', [('A', 'wide', 'ബാലാ, ബ്രാൻഡ് ഷൂട്ടിന് ഡെക്ക് തീർത്തു, പക്ഷേ എസി ഇല്ല.'), ('V', 'V', 'ശാന്തേ, എങ്ങനെ പരിഹരിക്കാം?'), ('A', 'A', 'ഷൂട്ടിംഗ് സമയം ചോദിക്കുക, എസി സമയം വെൽജിംഗിൽ ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം നേരത്തേ ചോദിക്കണം.')],
 'സമയം ചോദിക്കൂ\nസംതൃപ്തി നേടൂ', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ബ്രാൻഡ് ഷൂട്ടിന് മുൻപ് എസി സമയം ഓപ്പറേറ്ററുടെ വെൽജിംഗിൽ ചോദിക്കുക. ചിലപ്പോൾ ചില സമയങ്ങളിൽ മാത്രം ലഭ്യമാകും. നിങ്ങളുടെ ബ്രാൻഡ് ഷൂട്ട് പ്ലാൻ ചെയ്തുണ്ടോ?',
 cap_en='Ask the operator about AC hours in writing before a brand shoot. It might only be available at certain times. Planning a brand shoot?',
 cap_mg='Brand shoot-il munpar AC samayam operator-ude veljiming-il chodikkuka. Chilappol chil samayangil matrom labhyamaakum. Ningu brand shoot plan cheythundo?')

duo('shd015', 'save_the_date', 'A', 'sunset', 'സേവ് ദി ഡേറ്റ്, ടൈം', [('A', 'wide', 'ലിജോ, സേവ് ദി ഡേറ്റ് ഷൂട്ട് വൈകിട്ട് ആക്കി, പക്ഷേ ലൈറ്റ് പോയി.'), ('V', 'V', 'രശ്മീ, എന്ത് ചെയ്താൽ നന്ന?'), ('A', 'A', 'ഗോൾഡൻ ഹൗർ സമയം ഓപ്പറേറ്ററൂടെ ചോദിക്കുക, എഴുതി ചോദിക്കുക.'), ('V', 'wide', 'എഴുതിയത് മാത്രം വിശ്വസിക്കൂ.')],
 'എഴുതി ചോദിക്കൂ\nകുഴഭ്രമം ഒഴിവാക്കൂ', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ടിന് ഗോൾഡൻ ഹൗർ സമയം വെൽജിംഗിൽ ചോദിക്കുക. ഓർക്കുക, ഇത് ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും. നിങ്ങളുടെ ഷൂട്ട് എപ്പോഴാണ്?',
 cap_en='Ask in writing for the golden hour time for your save the date shoot. Remember, it varies by boat and day. When is your shoot?',
 cap_mg='Save the date shoot-il golden hour samayam veljiming-il chodikkuka. Oruk, ithu boat-um divasatheyum anusariyke marum. Ningu shoot epozhan?')

duo('shd016', 'prewedding', 'A', 'jetty', 'ശൂട്ടിംഗ് സ്ഥലം, ചോദ്യം', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ ശൂട്ടിംഗ് ചെയ്യാമോ എന്ന് ചോദിച്ചു.'), ('V', 'V', 'ഫാത്തിമാ, അത് എപ്പോഴും സാധ്യമാണോ?'), ('A', 'A', 'ഓപ്പറേറ്ററുടെ വെൽജിംഗിൽ ചോദിക്കുക, ഇത് ബോട്ടിനും സീസണിനും അനുസരിച്ച് മാറാം.'), ('V', 'wide', 'എഴുതി ഉറപ്പിക്കൂ.')],
 'വെൽജിംഗിൽ ചോദിക്കൂ\nഉറപ്പ് നേടൂ', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ ശൂട്ടിംഗ് അനുവദിക്കുന്നത് ബോട്ടിനും സീസണിനും അനുസരിച്ച് മാറാം. ഓപ്പറേറ്ററുടെ വെൽജിംഗിൽ ചോദിക്കുക. നിങ്ങളുടെ ബുക്ക് ചെയ്തയാർക്കോ?',
 cap_en='Shooting on houseboats varies by boat and season. Ask the operator in writing. Who did you book with?',
 cap_mg='Houseboat-il shooting anuvadikkunthu boat-um season-um anusariyke marum. Operator-ude veljiming-il chodikkuka. Ningu book cheytharkao?')

duo('sht017', 'family_photos', 'B', 'balcony', '3 കാര്യം: ഷൂട്ടിംഗ് സുരക്ഷ', [('A', 'wide', 'വിവേക്, കുട്ടികൾ, ഇടവഴികൾ, ലൈഫ് ജാക്കറ്റുകൾ.'), ('V', 'V', 'അമ്മൂ, എന്താണ് പ്രധാനം?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും, കുട്ടികൾക്ക് പ്രത്യേക പരിഗണന.'), ('V', 'wide', 'സുരക്ഷ ആദ്യം, ഫോട്ടോ ഓരേ.')],
 'ലൈഫ് ജാക്കറ്റ് ധരിപ്പിക്കൂ\nസുരക്ഷ ഉറപ്പിക്കൂ', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='കുടുംബ ഫോട്ടോ ഷൂട്ടിന് 3 കാര്യങ്ങൾ: ലൈഫ് ജാക്കറ്റുകൾ, കുട്ടികളുടെ സുരക്ഷ, ഇടവഴികളിൽ ശ്രദ്ധ. നിങ്ങളുടെ ഷൂട്ട് സുരക്ഷിതമാണോ?',
 cap_en='3 things for family photo shoots: life jackets, child safety, watch out for edges. Is your shoot safe?',
 cap_mg='Kudumb photo shoot-il 3 karyangal: life jackets, kutikalude suraksha, idavazhikil shradha. Ningu shoot surakshithamaano?')

