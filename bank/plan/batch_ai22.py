# plan: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld110', 'multi_day_kerala', 'A', 'balcony', 'ഒരു ദിവസം മാത്രം ആലപ്പുഴ? സമയം പ്ലാൻ.', [('A', 'wide', 'വിവേക്, ഒരു ദിവസം മാത്രമേ ഉണ്ടെങ്കിൽ കൂടി ബോട്ട് യാത്ര ചെയ്യാം.'), ('V', 'V', 'അമ്മൂ, എന്നാൽ ഡേ ക്രൂസ് മാത്രം സാധ്യമാണ്.'), ('A', 'A', 'ഓവർനൈറ്റ് ബോട്ടിന് സമയം മതിയാകില്ല.'), ('V', 'wide', 'ഡേ ക്രൂസ് സമയം ഓൺലൈനിൽ ചോദിച്ചറിയൂ.')],
 'ഓവർനൈറ്റിന് സമയം മതിയില്ല.\nഡേ ക്രൂസ് പ്ലാൻ ചെയ്യൂ.', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഒരു ദിവസം മാത്രം സമയം ഉണ്ടെങ്കിൽ ഡേ ക്രൂസ് മാത്രം സാധ്യമാണ്. ഓവർനൈറ്റ് ബോട്ടിന് സമയം മതിയാകില്ല. ഡേ ക്രൂസ് സമയം ഓൺലൈനിൽ ചോദിച്ചറിയേണ്ടതാണ്.',
 cap_en='If you have only one day, only a day cruise is possible. An overnight boat is not enough time. You should ask for day cruise time online.',
 cap_mg='Oru divasam matheram samayam undenkil day cruise marama sadyama. Overnight boat kku samayam matiyakilla. Day cruise time online chodikkariyund.')

duo('pld111', 'out_of_state', 'B', 'ferry', 'കർണാടകയിൽ നിന്ന് വരുമ്പോൾ? സമയം പ്ലാൻ.', [('A', 'wide', 'ടോണീ, കർണാടകയിൽ നിന്ന് വരുമ്പോൾ യാത്രാ സമയം കൂടുതൽ ആണ്.'), ('V', 'V', 'മീരേ, അതുകൊണ്ട് ബോട്ട് സമയം ഫിക്സാക്കരുത്.'), ('A', 'A', 'ട്രാഫിക്കും റോഡിനും അനുസരിച്ച് സമയം മാറും.'), ('V', 'wide', 'ഫ്ലെക്സിബിൾ സമയം കാണിക്കുന്ന സ്റ്റേസ് തിരഞ്ഞെടുക്കൂ.')],
 'സമയം ഫ്ലെക്സിബിളായി കാണിക്കൂ.\nട്രാഫിക് കണക്കാക്കി.', topics.CTAS['plan'][0], theme='crm',
 cap_ml='കർണാടകയിൽ നിന്ന് വരുമ്പോൾ യാത്രാ സമയം കൂടുതലാകും. ബോട്ട് ചെക്ക് ഇൻ സമയം ഫ്ലെക്സിബിളായി കാണിക്കുന്ന സ്റ്റേസ് തിരഞ്ഞെടുക്കുന്നത് നല്ലതാണ്. നിങ്ങളുടെ യാത്രാ പ്ലാൻ ഫ്ലെക്സിബിളാണോ?',
 cap_en='When coming from Karnataka, travel time is longer. It is good to choose stays with flexible check-in times. Is your travel plan flexible?',
 cap_mg='Karnataka ninnu varumbol travel time kooduthaakum. Boat check-in time flexible kanikkunnu stay sthirangalkal thirannethedukkonnu naallath. Ninge travel plan flexible aano?')

duo('pld112', 'nri_family', 'B', 'veranda', 'ബോട്ടിന് മുൻപ് ഒരു രാത്രി സ്റ്റേ വേണോ?', [('A', 'wide', 'ബാലാ, ബോട്ടിന് മുൻപ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് നല്ലതാണ്.'), ('V', 'V', 'ശാന്തേ, യാത്രാ സമയം കണക്കിലെടുത്ത് സമയം മതിയാകും.'), ('A', 'A', 'ട്രാഫിക്കും റോഡിനും അനുസരിച്ച് സമയം മാറും.'), ('V', 'wide', 'ഫ്ലെക്സിബിൾ സമയം കാണിക്കുന്ന സ്റ്റേസ് തിരഞ്ഞെടുക്കൂ.')],
 'ഒരു രാത്രി സ്റ്റേ നല്ലതാണ്.\nസമയം മതിയാകും.', topics.CTAS['plan'][0], theme='new',
 cap_ml='ബോട്ടിന് മുൻപ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് നല്ലതാണ്. യാത്രാ സമയം കണക്കിലെടുത്ത് സമയം മതിയാകും. നിങ്ങളുടെ യാത്രാ പ്ലാൻ ഫ്ലെക്സിബിളാണോ? ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയയ്ക്കൂ.',
 cap_en='Planning a night stay before the boat is good. Travel time will be sufficient. Is your travel plan flexible? Send this to your friend.',
 cap_mg='Boat kku mupunnu oru rathri stay plan cheyyundan naallath. Travel time kanakileduyttyakay samayam matiyaakum. Ninge travel plan flexible aano? Ith ninge suhrrhin ayanku.')

