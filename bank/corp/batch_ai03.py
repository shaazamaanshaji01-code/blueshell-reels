# corp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd008', 'startup_team', 'B', 'houseboat', 'ഉടനേ ട്രിപ്പ്? ഇത് മറക്കരുത്', [('A', 'wide', 'ബൈജൂ, ബോർഡിംഗ് പോയിന്റ് ക്ലിയർ ആയിരിക്കണം എല്ലാവർക്കും.'), ('V', 'V', 'ലക്ഷ്മീ, എവിടെയാണ്? ഏത് സമയം? ഇത് എഴുതി വെക്കണം.'), ('A', 'A', 'വാട്സ്ആപ്പിൽ ടെക്സ്റ്റ് മീസ്ജേജ് ചെയ്ത് ഈറ്റ് ഇൻ ഹാൻഡ് ആക്കുക.'), ('V', 'wide', "പിന്നീട് 'എവിടെ പോവാന്തന്നെ?' എന്ന് ചോദിക്കേണ്ട.")],
 'വരിച്ചത്.\nതെറ്റില്ല.', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റ് ക്ലിയർ ആയിരിക്കണം.\nവാട്സ്ആപ്പിൽ ടെക്സ്റ്റ് മീസ്ജേജ് ചെയ്ത് കൺഫേർം ചെയ്യുക.\nനിങ്ങളുടെ ടീം ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Always confirm the exact boarding point for your team.\nGet it in writing via WhatsApp to avoid confusion.\nDoes your team do this?',
 cap_mg='Team outing plan cheyyumbol boarding point clear aayirikkunam.\nWhatsApp-il text message cheythu confirm cheyyuk.\nNingalude team ithu cheyyunndao?')

duo('cpd009', 'client_hosting', 'A', 'sunset', 'ക്ലയന്റുമായുള്ള ട്രിപ്പ് ഇത് ചെയ്യൂ', [('A', 'wide', 'ലിജോ, ഇൻവോയ്സ് നിർധാരകൾ മുൻപ് ചോദിച്ചറിയാൻ.'), ('V', 'V', 'രശ്മീ, എന്ത് മുകും? GST? ബിൽ ക്ലയന്റിലേക്കോ?'), ('A', 'A', 'ടിപ്പിംഗ് കഴിഞ്ഞ് ഈ വിവരങ്ങൾ വരിച്ചു വാങ്ങുക.'), ('V', 'wide', 'ഫൈനാൻസ് ഡിപ്പാർട്ട്മെന്റിന് ഇത് വളരെ സഹായകരം.')],
 'കൃത്യം.\nസംഭ്രമമില്ല.', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റ് ഹോസ്റ്റിംഗ് ട്രിപ്പുകൾക്ക് ഇൻവോയ്സ് വിവരങ്ങൾ നേരത്തെ സമർപ്പിക്കുക.\nവാട്സ്ആപ്പിൽ ടെക്സ്റ്റ് മീസ്ജേജ് ചെയ്ത് കൺഫേർം ചെയ്യുക.\nനിങ്ങളുടെ കമ്പനി ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='For client hosting trips, share invoice details early.\nConfirm requirements via text message beforehand.\nDoes your company follow this?',
 cap_mg='Client hosting trips-kku invoice vivarangal nerathe samarpikkuk.\nWhatsApp-il text message cheythu confirm cheyyuk.\nNingalude company ithu cheyyunndao?')

duo('cpd010', 'offsite_day', 'A', 'canal', 'ഓഫ്സൈറ്റ് ഡേ? ചോദിക്കേണ്ട കാര്യം', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ എത്ര സമയം എസി ഉണ്ടാകും?'), ('V', 'V', 'പ്രിയേ, എല്ലാ ബോട്ടിലും ഒരേ സമയമല്ലേ?'), ('A', 'A', 'നിങ്ങളുടെ ഹെഡ്കൗണ്ട് അനുസരിച്ച് ചോദിക്കുക.'), ('V', 'wide', 'വേനലത്ത് ഇത് വിശാലമായ ഒരു വിഷയമാണ്.')],
 'ചോദിച്ചോളൂ.\nഅർത്ഥവിലും.', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ എസി സമയം ചോദിക്കുക.\nഇത് ബോട്ട് പ്രതി ബേസ് ആയി മാറാം.\nനിങ്ങളുടെ ടീം ഇത് ചോദിക്കുന്നുണ്ടോ?',
 cap_en='Ask about AC hours when planning an offsite day.\nThis varies by boat and day.\nDoes your team ask this?',
 cap_mg='Offsite day plan cheyyumbol AC samayam chodikuk.\nIthu boat per base aayi maraam.\nNingalude team ithu chodikunndao?')

duo('cpd011', 'award_trip', 'B', 'jetty', 'അവാർഡ് ട്രിപ്പ്? ഇത് മറക്കരുത്', [('A', 'wide', 'അജ്മലേ, എല്ലാവരും എവിടെയും എപ്പോഴാണ് റിപ്പോർട്ട് ചെയ്യാൻ?'), ('V', 'V', 'ഫാത്തിമാ, ഒരു റിപ്പോർട്ടിംഗ് ടൈം ഫിക്സ് ചെയ്യാൻ.'), ('A', 'A', 'വാട്സ്ആപ്പിൽ ടെക്സ്റ്റ് മീസ്ജേജ് ചെയ്ത് അറിയിക്കുക.'), ('V', 'wide', 'താമസം കൂടാതെ എല്ലാവരും ഒരുമിച്ചെത്തും.')],
 'ഒരു സമയം.\nഒരു സ്ഥലം.', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് ട്രിപ്പുകൾക്ക് ഒരു ക്ലിയർ റിപ്പോർട്ടിംഗ് ടൈം ഫിക്സ് ചെയ്യുക.\nവാട്സ്ആപ്പിൽ ടെക്സ്റ്റ് മീസ്ജേജ് ചെയ്ത് അറിയിക്കുക.\nനിങ്ങളുടെ ടീം ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Fix a clear reporting time for award trips.\nNotify everyone via text message.\nDoes your team do this?',
 cap_mg='Award trips-kku oru clear reporting time fix cheyyuk.\nWhatsApp-il text message cheythu ariyikkuk.\nNingalude team ithu cheyyunndao?')

duo('cpd012', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റ് ബോട്ടിൽ? ഇത് ചോദിക്കൂ', [('A', 'wide', 'ജെയ്സൺ, എത്ര പേർക്ക് ബോർഡ് ചെയ്യാൻ ബോട്ട് സാധിക്കും?'), ('V', 'V', 'നീതൂ, എല്ലാ ബോട്ടിലും ഒരേ കപ്പാസിറ്റി അല്ല.'), ('A', 'A', 'നിങ്ങളുടെ ഹെഡ്കൗണ്ട് അനുസരിച്ച് ചോദിക്കുക.'), ('V', 'wide', 'അധികം പേർ വന്നാൽ പ്രശ്നം സംഭവിക്കും.')],
 'കപ്പാസിറ്റി.\nമുന്നേ അറിയൂ.', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ക്ലയന്റ് ഹോസ്റ്റിംഗ് ട്രിപ്പുകൾക്ക് ബോട്ട് കപ്പാസിറ്റി ചോദിക്കുക.\nഇത് ബോട്ട് പ്രതി ബേസ് ആയി മാറാം.\nഇത് നിങ്ങളുടെ ക്ലയന്റ് മാനേജർക്ക് അയയ്ക്കൂ.',
 cap_en='Ask about boat capacity for client hosting trips.\nThis varies by boat and day.\nSend this to your client manager.',
 cap_mg='Client hosting trips-kku boat capacity chodikuk.\nIthu boat per base aayi maraam.\nIthu ningalude client manager-ku ayankku.')

