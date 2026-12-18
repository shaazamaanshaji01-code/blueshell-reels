# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd354', 'budget_couple', 'B', 'jetty', 'ബെഡ്റൂം ഫോട്ടോ? യാഥാർഥ്യം അങ്ങനെ അല്ല', [('A', 'wide', 'അജ്മലേ, ഇൻസ്റ്റഗ്രാമിൽ കണ്ട ബെഡ്റൂം ഫോട്ടോ പോലെയാകും എന്ന് കരുതിയത്.'), ('V', 'V', 'ഫാത്തിമാ, ഡിസ്പ്ലേ ഫോട്ടോകളും യഥാർത്ഥ ബോട്ടിനും വ്യത്യാസം ഉണ്ടാകാം.'), ('A', 'A', 'എന്തുകൊണ്ട്? ഓരോ ബോട്ടിലും ഒന്നുതന്നെല്ലേ?'), ('V', 'wide', 'ബോട്ടുകളുടെ വർഗ്ഗവും മൂല്യവും വ്യത്യാസപ്പെടുന്നു. ഓരോന്നും എല്ലാ സവിശേഷതയും ഉള്ളതല്ല.'), ('V', 'V', 'ബുക്കിംഗ് മുൻപ്, ആ പ്രത്യേക ബോട്ടിന്റെ റിയൽ ഫോട്ടോകൾ വാട്ട്സ്ആപ്പിൽ ചോദിക്കുക.'), ('A', 'wide', 'ശരി, ഞാൻ ഓപ്പറേറ്ററിനോട് ഫോട്ടോ അയക്കണോ എന്ന് ചോദിക്കാം.')],
 'ഫോട്ടോ മാത്രം നോക്കും?\nഇത് അയക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='സോഷ്യൽ മീഡിയയിലെ ഫോട്ടോകൾ യഥാർത്ഥ ബോട്ടിനെ പ്രതിനിധീകരിക്കില്ല. ബെഡ്റൂം ഫോട്ടോ നോക്കി ബുക്ക് ചെയ്യരുത്. യഥാർത്ഥ ബോട്ടിന്റെ ഫോട്ടോ ചോദിക്കൂ. നിങ്ങളുടെ പ്രതീക്ഷ തൃപ്തിപ്പെടുത്തും.\n\nനിങ്ങൾ ഫോട്ടോ നോക്കി ബുക്ക് ചെയ്യുമോ?',
 cap_en='Social media photos may not represent the actual boat. Do not book based on one photo. Ask for real photos of the specific boat. Meet your expectations.\n\nDo you book by looking at photos?',
 cap_mg='Social media photos thatharka boat-enu represent akilla. Photo nokki book cheyarath. Real boat photo chodikkanum.\n\nNingal photo nokki book cheyumoo?')

duo('hnd357', 'newly_married', 'B', 'kitchen', 'ബോട്ടിൽ കേക്ക്? ഈ ടിപ്പ് അറിയൂ', [('A', 'wide', 'രാജേഷേ, ഞാൻ കേക്ക് ഹോട്ടലിൽ നിന്ന് കൊണ്ടുവരൂ. ബോട്ടിൽ സൗകര്യം ഉണ്ടോ?'), ('V', 'V', 'ബിന്ദൂ, ബോട്ടിൽ ഫ്രിഡ്ജ് അല്ലെങ്കിൽ മൂട് ഉള്ളതല്ല. കേക്ക് കെട്ടടങ്ങാം.'), ('A', 'A', 'എന്താണ് ചെയ്യാൻ? കേക്ക് വേണ്ടായെന്ന് പറയുവോ?'), ('V', 'wide', 'ഓപ്പറേറ്ററിനോട് കേക്ക് സംരക്ഷിക്കാനുള്ള സൗകര്യം ഉണ്ടോ എന്ന് ചോദിക്കുക.'), ('V', 'V', 'ഉണ്ടെങ്കിൽ എങ്ങനെ സൂക്ഷിക്കണം എന്ന് നിർദ്ദേശം അയക്കുക.'), ('A', 'wide', 'ശരി, ഞാൻ ഓപ്പറേറ്ററിനോട് ചോദിക്കാം.')],
 'കേക്ക് കെട്ടടങ്ങും?\nഇത് അയക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിൽ കേക്ക് കൊണ്ടുവരുമ്പോൾ സൗകര്യം അറിയണം. ഫ്രിഡ്ജ് എല്ലായിടത്തും ഉള്ളതല്ല. ഓപ്പറേറ്ററിനോട് ചോദിച്ച് ഉറപ്പാക്കുക. നിങ്ങളുടെ കേക്ക് സർപ്രൈസ് സഫലമാകും.\n\nനിങ്ങൾ കേക്ക് കൊണ്ടുവരും?\n\nഈ ടിപ്പ് നിങ്ങളുടെ ഭാര്യയ്ക്ക് അയക്കൂ.',
 cap_en='Know facilities before bringing cake to boat. Fridge is not available everywhere. Ask operator and confirm. Your cake surprise will succeed.\n\nWill you bring a cake?\n\nSend this tip to your wife.',
 cap_mg='Boat-il cake koruvarumponse facility arunanam. Fridge ellayidham ullatalla. Operator-od chodikki urppakku. Cake surprise safalamakum.\n\nNingal cake koruvarum?\n\nEe tip ningal wife-ke ayachu.')

duo('hnd358', 'surprise_planner', 'A', 'homestay', 'ബോട്ടിൽ AC എപ്പോഴൊക്കെ? ഇത് അറിയില്ലേ', [('A', 'wide', 'ജോമോനേ, രാത്രിയിൽ വേനൽകാലമായാൽ AC ഉണ്ടോ എന്ന് പേടിക്കുന്നു.'), ('V', 'V', 'ടീനേ, AC ഉപയോഗ സമയം ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടും. എല്ലാ സമയവും ഉള്ളതല്ല.'), ('A', 'A', 'എപ്പോഴാണ് AC ഉള്ളത്? അത് എങ്ങനെ അറിയും?'), ('V', 'wide', 'ബോട്ട് ഓപ്പറേറ്ററിനോട് AC എപ്പോഴാണ് ഇടാൻ സാധിക്കും എന്ന് ചോദിക്കുക.'), ('V', 'V', 'വൈദ്യുതി ലഭ്യത അനുസരിച്ച് സമയം മാറാം. എഴുത്തായി ഉറപ്പാക്കുക.'), ('A', 'wide', 'ശരി, ഞാൻ ഇന്ന് തന്നെ ചോദിക്കും.')],
 'AC സമയം അറിയൂ\nഇത് അയക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടിൽ AC എല്ലാ സമയവും ഉണ്ടാകണം എന്നില്ല. സമയം വ്യത്യാസപ്പെടും. ഓപ്പറേറ്ററിനോട് ചോദിച്ച് ഉറപ്പാക്കുക. സുഖകരമായ യാത്ര ലഭിക്കും. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അറിയണം.\n\nഈ ടിപ്പ് നിങ്ങളുടെ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='AC is not available all the time on boats. Timing varies. Ask operator and confirm. Get a comfortable trip. Your friend needs to know this.\n\nSend this tip to your friend.',
 cap_mg='Boat-il AC ellayidham undakkaanam ennil. Samayam vary. Operator-od chodikki urppakku. Comfortable travel. Friend-kku aruynaam.\n\nEe tip friend-ke ayachu.')

