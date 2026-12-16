# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd249', 'surprise_planner', 'A', 'houseboat', 'ബോട്ടിൽ കേക്ക് ആരുണ്ട്? ഇത് ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, ഹണിമൂണിൽ കേക്ക് വേണം. ആരാണ് കരുതുന്നത്?'), ('V', 'V', 'ലക്ഷ്മീ, ഓപ്പറേറ്റർ ചോദിക്കൂ. ചിലർ ഇത് ഉൾപ്പെടുത്തും, ചിലർ അല്ല.'), ('A', 'A', 'എപ്പോഴാണ് അത് അറിയാൻ പറ്റുക?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ വാട്സാപ്പിൽ എഴുത്ത് അറിയൂ. വാക്കുകൾ മതിയല്ല.'), ('V', 'V', 'മിക്കപ്പോഴും ഇത് അഡ്ഡ് ആയിരിക്കും. എഴുത്ത് കിട്ടിയാൽ സുരക്ഷിതം.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ എഴുത്ത് തന്നെ ചോദിക്കാം.')],
 'എഴുത്ത് എടുക്കൂ.\nപിന്നെ തർക്കമില്ല.', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ കേക്ക് ആരും ഉൾപ്പെടുത്താറില്ല. ഒരുക്കാനുള്ള സൗകര്യം ചോദിച്ചാൽ മതി. നിങ്ങളുടെ യാത്രയിൽ ഇത് വേണോ?',
 cap_en='Honeymoon houseboats rarely include cakes by default. Ask if they can arrange it. Do you want a cake on your trip?',
 cap_mg='Honeymoon boat-il cake aarum ulpekkuthaariyaall. Orukkanlla sowkaryam chodikkaname. Ningalkude yaathrail ithu wena?')

duo('hnd250', 'nri_couple', 'A', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ ബോട്ട് എവിടെ?', [('A', 'wide', 'ലിജോ, സൂര്യാസ്തമയം കാണാൻ ബോട്ട് എവിടെയായിരിക്കണം?'), ('V', 'V', 'രശ്മീ, റൂട്ട് ദിവസം അനുസരിച്ചാണ് അറിയേണ്ടത്. ഓരോ ദിവസവും വ്യത്യാസം.'), ('A', 'A', 'ബുക്ക് ചെയ്യുമ്പോൾ ഇത് ചോദിക്കാം?'), ('V', 'wide', 'അതെ, വാട്സാപ്പിൽ ചോദിക്കൂ. സൂര്യാസ്തമയ സമയം അന്ന് എത്രയാണെന്ന് അറിയൂ.'), ('V', 'V', 'പൂർണ്ണമായ കാഴ്ച ലഭിക്കാൻ റൂട്ട് മാറ്റാം. ഇത് ഓപ്പറേറ്റർ തീരുമാനിക്കും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് ഉച്ചയ്ക്ക് ചോദിക്കാം.')],
 'എഴുത്ത് ചോദിക്കൂ.\nകാഴ്ച ഉറപ്പിക്കൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='സൂര്യാസ്തമയ കാഴ്ചയ്ക്ക് റൂട്ട് ദിവസം അനുസരിച്ചാണ് മാറുന്നത്. ബുക്ക് ചെയ്യുമ്പോൾ സമയം ചോദിക്കൂ. നിങ്ങളുടെ യാത്രയിൽ ഇത് വേണോ?',
 cap_en='Sunset views depend on the daily route. Ask about the timing when booking. Do you want this in your trip?',
 cap_mg='Suryasthamaya kazhchayku rowthu divasam anusariththaan maarnu. Book cheyyumbol samayam chodikkanoo. Ningenkude yaathrail ithu wena?')

duo('hnd252', 'anniversary_couple', 'A', 'canal', 'നൈറ്റ് ക്രൂസ് സമയം എത്ര?', [('A', 'wide', 'സുനിലേ, നൈറ്റ് ഹൗസ്ബോട്ട് യാത്ര സമയം എത്ര?'), ('V', 'V', 'പ്രിയേ, ഓരോ ദിവസവും വ്യത്യാസമുണ്ട്. ഓപ്പറേറ്റർ ചോദിക്കൂ.'), ('A', 'A', 'എസ്സി പ്രവർത്തന സമയം അറിയണം.'), ('V', 'wide', 'രാത്രിയിൽ എസ്സി എപ്പോഴും പ്രവർത്തിക്കണോ? ഇതും ചോദിക്കൂ.'), ('V', 'V', 'ചെക്ക്-ഔട്ട് സമയവും ട്രൂപിനും അനുസരിച്ചാണ് മാറുന്നത്. എഴുത്ത് അറിയൂ.'), ('A', 'wide', 'ഞാൻ വാട്സാപ്പിൽ എല്ലാം ചോദിക്കാം.')],
 'സമയം എഴുത്ത്.\nയാത്ര സമാധാനം.', topics.CTAS['honey'][0], theme='new',
 cap_ml='നൈറ്റ് ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് സമയം ദിവസം അനുസരിച്ചാണ് മാറുന്നത്. എസ്സി സമയവും ചോദിക്കൂ. നിങ്ങൾക്കിത് വേണോ?',
 cap_en='Night houseboat trip hours vary by day. Ask about AC hours too. Do you need this?',
 cap_mg='Night houseboat yaathrayukku samayam divasam anusariththaan maarnu. AC samayamum chodikkanoo. Ningenkku ithu wena?')

duo('hnd253', 'surprise_planner', 'B', 'veranda', 'സർപ്രൈസ് കേക്ക് ആരുണ്ട്?', [('A', 'wide', 'ബാലാ, സർപ്രൈസ് കേക്ക് വേണം. ആരാണ് കരുതുന്നത്?'), ('V', 'V', 'ശാന്തേ, ഓപ്പറേറ്റർ ചോദിക്കൂ. ചിലർ ഇത് ഉൾപ്പെടുത്തും, ചിലർ അല്ല.'), ('A', 'A', 'എപ്പോഴാണ് അത് അറിയാൻ പറ്റുക?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ വാട്സാപ്പിൽ എഴുത്ത് അറിയൂ. വാക്കുകൾ മതിയല്ല.'), ('V', 'V', 'മിക്കപ്പോഴും ഇത് അഡ്ഡ് ആയിരിക്കും. എഴുത്ത് കിട്ടിയാൽ സുരക്ഷിതം.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ എഴുത്ത് തന്നെ ചോദിക്കാം.')],
 'തീരുമാനം എഴുത്ത്.\nസർപ്രൈസ് സുരക്ഷിതം.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ കേക്ക് ആരും ഉൾപ്പെടുത്താറില്ല. ഒരുക്കാനുള്ള സൗകര്യം ചോദിച്ചാൽ മതി. നിങ്ങളുടെ യാത്രയിൽ ഇത് വേണോ?',
 cap_en='Honeymoon houseboats rarely include cakes by default. Ask if they can arrange it. Do you want a cake on your trip?',
 cap_mg='Honeymoon boat-il cake aarum ulpekkuthaariyaall. Orukkanlla sowkaryam chodikkaname. Ningenkude yaathrail ithu wena?')

