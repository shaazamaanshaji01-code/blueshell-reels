# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd257', 'newly_married', 'B', 'veranda', 'ഷെയറിങ് ബോട്ടിലേക്ക് പോകേണ്ടോ?', [('A', 'wide', 'ബാലാ, ഹണിമൂണിന് ഷെയറിങ് ബോട്ട് വേണോ?'), ('V', 'V', 'ശാന്തേ, സ്വകാര്യത വേണമെങ്കിൽ സോളോ ചാർട്ടർ ചോദിക്കൂ'), ('A', 'A', 'എന്താണ് സോളോ ചാർട്ടർ?'), ('V', 'wide', 'നിങ്ങൾക്ക് മാത്രം ബോട്ട്, വേറെ ആരും ഇല്ല'), ('V', 'V', 'വാട്സാപ്പിൽ എഴുതി ഉറപ്പിക്കണം'), ('A', 'wide', 'എന്ന് കൊണ്ട് ഞാൻ ചോദിക്കാം')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nഈ വാക്ക് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ട് ഹൗസിലോ അല്ലെപ്പിയിലോ യാത്ര ചെയ്യുമ്പോൾ സ്വകാര്യത വളരെ പ്രധാനമാണ്. സോളോ ചാർട്ടർ ആണോ എന്ന് വാട്സാപ്പിൽ എഴുതി ഉറപ്പിക്കുക. നിങ്ങളുടെ ബോട്ടിൽ വേറെ ആരാകും?',
 cap_en='Privacy is key for your Alappuzha backwater trip. Always confirm if it is a solo charter via WhatsApp. Who else might be on your boat?',
 cap_mg='Boat house-il yaarum illa nee privasi vechu. Solo charter aano? WhatsApp-il eduthu urappikkuk. Neengalude boat-il vere aaroom?')

duo('hnd258', 'surprise_planner', 'B', 'kitchen', 'കേക്ക് ആരാ ഒരുക്കും? ഇത് അറിയണം', [('A', 'wide', 'രാജേഷേ, ബോട്ടിൽ കേക്ക് സർപ്രൈസ് കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, ബോട്ട് ഓപ്പറേറ്റർ ആണ് അത് ഒരുക്കേണ്ടത്'), ('A', 'A', 'ഞാൻ വച്ച് കൊടുക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'അവരുടെ അനുമതിയോടെ മാത്രം ചെയ്യൂ'), ('V', 'V', 'വാട്സാപ്പിൽ ചോദിച്ച് എഴുത്ത് വാങ്ങൂ'), ('A', 'wide', 'ശരി, ഞാൻ ചോദിക്കാം')],
 'സർപ്രൈസ് കേക്ക് വേണമെങ്കിൽ\nആരാ വരുന്നത് എന്ന് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ ട്രിപ്പിൽ കേക്ക് സർപ്രൈസ് വേണമെന്ന് കരുതിയോ? ഇത് ബോട്ട് ഓപ്പറേറ്റർ തന്നെ ചെയ്യേണ്ടത്. പൂർവ്വാംഗീകാരം വാട്സാപ്പിൽ എടുക്കൂ. നിങ്ങളുടെ കേക്ക് ആരാണ് കൊണ്ടുവരുന്നത്?',
 cap_en='Planning a cake surprise on your houseboat? The operator must arrange it. Get prior approval on WhatsApp. Who is bringing your cake?',
 cap_mg='Honeymoon trip-il cake surprise vechu? Boat operator thanne cheyyam. Pooorvangaikaramu WhatsApp-il edukkuk. Neengalude cake aaroom konduvaru?')

duo('hnd260', 'nri_couple', 'A', 'balcony', 'ശാന്തമായ കായൽ വഴികൾ കാണണോ?', [('A', 'wide', 'വിവേക്, ശാന്തമായ കായൽ വഴികൾ കാണണമെങ്ങനെ?'), ('V', 'V', 'അമ്മൂ, വഴി പുലാൻ ഓപ്പറേറ്ററിനോട് ചോദിക്കൂ'), ('A', 'A', 'ഏത് വഴിയാണ് ശാന്തമാകുന്നത്?'), ('V', 'wide', 'സീസൺ അനുസരിച്ച് അത് മാറാം'), ('V', 'V', 'വാട്സാപ്പിൽ വഴിയാസം ചോദിച്ച് എഴുതി വാങ്ങൂ'), ('A', 'wide', 'എന്ന് കൊണ്ട് ഞാൻ ചോദിക്കാം')],
 'ശാന്തത വേണമെങ്കിൽ\nവഴി ചോദിച്ചറിയൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='കായലിൽ ശാന്തമായ യാത്ര വേണമെങ്കിൽ പോകുന്ന വഴി ഓപ്പറേറ്ററിനോട് ചോദിക്കുക. സീസണിനനുസരിച്ച് വഴികൾ മാറാം. നിങ്ങളുടെ യാത്ര ഏത് വഴിയാണ്?',
 cap_en='For a calm backwater cruise, ask the operator about the route. Routes can vary by season. Which route is your trip on?',
 cap_mg='Kayal-il shanthamaya yaara vechonam enkil pokkuna vazhi operator-inod chodikuk. Season-inunusrich vazhikal varum. Neengalude yaara ethu vazhi?')

duo('hnd261', 'anniversary_couple', 'A', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ എവിടെ പോകും?', [('A', 'wide', 'ലിജോ, സൂര്യാസ്തമയം കാണാൻ ബോട്ട് എവിടെയാകും?'), ('V', 'V', 'രശ്മീ, സമയം അനുസരിച്ച് ബോട്ട് ചലിക്കും'), ('A', 'A', 'എപ്പോൾ എവിടെയാകും ഒരു നിശ്ചയമുണ്ടോ?'), ('V', 'wide', 'അത് ദിവസവും മാറാം'), ('V', 'V', 'വാട്സാപ്പിൽ സമയം ചോദിച്ച് എഴുതി വാങ്ങൂ'), ('A', 'wide', 'എന്ന് കൊണ്ട് ഞാൻ ചോദിക്കാം')],
 'സൂര്യാസ്തമയം കാണാൻ\nസമയം ചോദിച്ചറിയൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='സൂര്യാസ്തമയം കാണാൻ ബോട്ട് എവിടെയാകും എന്ന് മുൻപ് അറിയാം. സമയം ദിവസവും മാറാം. വാട്സാപ്പിൽ ചോദിക്കൂ. നിങ്ങളുടെ സൂര്യാസ്തമയം കാഴ്ച ഏത് ദിവസം?',
 cap_en='Find out where the boat will be for sunset. The time changes daily. Ask on WhatsApp. Which day is your sunset view?',
 cap_mg='Sunset kaanadan boat evide aakum ennum muppri ariyam. Samayam divasamum varum. WhatsApp-il chodikuk. Neengalude sunset view ethu divasam?')

duo('hnd262', 'newly_married', 'A', 'homestay', 'ബോട്ടിൽ വേറെ ആളുകളും ഉണ്ടാകുമോ?', [('A', 'wide', 'ജോമോനേ, ബോട്ടിൽ വേറെ ആളുകളും ഉണ്ടാകുമോ?'), ('V', 'V', 'ടീനേ, ഷെയറിങ് ബോട്ടിലെങ്കിൽ ഉണ്ടാകും'), ('A', 'A', 'സ്വകാര്യത വേണമെങ്കിൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'സോളോ ചാർട്ടർ ആകണോ എന്ന് ചോദിക്കൂ'), ('V', 'V', 'വാട്സാപ്പിൽ എഴുതി ഉറപ്പിക്കണം'), ('A', 'wide', 'എന്ന് കൊണ്ട് ഞാൻ ചോദിക്കാം')],
 'യുദ്ധം വേണ്ട\nസോളോ ചാർട്ടർ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ട് ഹൗസിൽ സ്വകാര്യത വേണമെങ്കിൽ സോളോ ചാർട്ടർ എന്ന് ചോദിക്കുക. വാട്സാപ്പിൽ എഴുതി ഉറപ്പിക്കുക. ഹണിമൂൺ പോകുന്നവർക്ക് ഓർമ്മപ്പെടുത്താൻ അയയ്ക്കൂ.',
 cap_en='For privacy on a houseboat, ask for a solo charter. Confirm it in writing on WhatsApp. Send this to someone planning a honeymoon.',
 cap_mg='Boat house-il privasi vechonam enkil solo charter aane chodikuk. WhatsApp-il eduthu urappikkuk. Honeymoon pokkunavarkku ormappeeduthaan ayykunnu.')
