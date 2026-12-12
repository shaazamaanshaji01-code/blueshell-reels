# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd094', 'newly_married', 'A', 'houseboat', 'സ്വകാര്യത വേണോ? ചോദിച്ചിട്ടുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾക്ക് യാത്രയിൽ ഒറ്റ താൻമാരായിരിക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടും അങ്ങനെയാണോ എന്ന് നിങ്ങൾ ചോദിച്ചോ?'), ('A', 'A', 'താൻമാർ മാത്രം എന്നത് ബോട്ടിനനുസരിച്ച് മാറുന്നു. ചോദിക്കൂ.'), ('V', 'wide', 'എഴുതി എടുക്കൂ. വാട്സാപ്പിൽ. അത് മതി.')],
 'എഴുതിയത് മാത്രം\nഉറപ്പുണ്ട്.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ സ്വകാര്യത വേണോ? എല്ലാ ബോട്ടും ഒന്നല്ല. താൻമാർ മാത്രം എന്ന് നിങ്ങൾക്ക് വേണോ എന്ന് ചോദിക്കൂ. ബോട്ടിനനുസരിച്ച് മാറുന്ന കാര്യത്തിനുള്ള ഉത്തരം എഴുതി കിട്ടണം. നിങ്ങൾക്ക് സ്വകാര്യത വേണോ?',
 cap_en='Do you need privacy on your honeymoon boat? Not all boats are the same. Ask if you want just the two of you. Get the answer in writing as it varies by boat. Do you want privacy?',
 cap_mg='Honeymoon boat-il vivaryata veno? Alla boatum onna all. Thammaar marutham enna cheyyam onna chodikkoo. Boat-inunusirkki marnnu kanariya utharam ezuthi kittanam. Ninge vivaryata veno?')

duo('hnd095', 'surprise_planner', 'A', 'canal', 'സർപ്രൈസ്? കേക്ക് ആരാണ് ഒരുക്കുന്നത്?', [('A', 'wide', 'സുനിലേ, പങ്കാളിക്ക് സർപ്രൈസ് നൽകാൻ കേക്ക് വേണം.'), ('V', 'V', 'പ്രിയേ, ബോട്ടിൽ കേക്ക് ഉണ്ടാകുമോ എന്ന് നിങ്ങൾ ചോദിച്ചോ?'), ('A', 'A', 'ഓപ്പറേറ്റർ നൽകുന്നുണ്ടോ എന്ന് ചോദിക്കൂ. എഴുതി എടുക്കൂ.'), ('V', 'wide', 'അറിയില്ല എന്ന് പറഞ്ഞാൽ നിങ്ങൾ തന്നെ കരുതുക.')],
 'എഴുതിയത് മാത്രം\nബോട്ടിൽ കിട്ടും.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ കേക്ക് ഒരുക്കുന്നത് ആരാ? ബോട്ടിൽ ഉണ്ടാകുമോ എന്ന് ചോദിക്കണം. ഓപ്പറേറ്റർ നൽകുന്നുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക. നിങ്ങളുടെ സർപ്രൈസ് പ്ലാനിന് കേക്ക് വേണ്ടോ?',
 cap_en='Who arranges the cake for a honeymoon surprise? Ask if the boat has one. Confirm with the operator if they provide it. Do you need a cake for your surprise plan?',
 cap_mg='Honeymoon surprise plan cheyyumbol cake orukkuttava alaa? Boat-il undaakumo enna chodikkanam. Operator nalukunundo enna urappavaruthuk. Ninge surprise plan-inu cake vendoo?')

duo('hnd096', 'nri_couple', 'A', 'sunset', 'സൂര്യൻ മറയുന്നത് കാണാൻ വൈകിയോ?', [('A', 'wide', 'ലിജോ, കടലിൽ സൂര്യൻ മറയുന്നത് കാണാൻ വൈകി.'), ('V', 'V', 'രശ്മീ, എന്താണ് തെറ്റായത് എന്ന് ചോദിച്ചോ?'), ('A', 'A', 'യാത്രയുടെ സമയം ബോട്ടിനനുസരിച്ച് മാറുന്നു. ചോദിക്കൂ.'), ('V', 'wide', 'എഴുതി എടുത്ത സമയം മാത്രം വിശ്വസിക്കൂ.')],
 'എഴുതിയത് മാത്രം\nസമയം ഉറപ്പ്.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിൽ സൂര്യൻ മറയുന്നത് കാണാൻ വൈകിയതാണോ? യാത്രയുടെ സമയം ബോട്ടിനനുസരിച്ച് മാറുന്നു. എഴുതി കിട്ടിയ സമയം മാത്രം വിശ്വസിക്കുക. നിങ്ങൾക്ക് സമയം ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en='Did you miss the sunset on the boat? Trip hours vary by boat. Trust only the written time. Have you asked for the time?',
 cap_mg='Boat-il sooran marydutt kaanaan vaikiyathano? Yaathrayude samayam boat-inunusirkki marnnu. Ezuthi kittiya samayam matram vishvasikkuk. Ninge samayam chodichittundo?')

duo('hnd097', 'anniversary_couple', 'A', 'ferry', 'ശാന്തമായ വഴി വേണോ? ചോദിക്കൂ.', [('A', 'wide', 'ടോണീ, യാത്രയിൽ ശാന്തമായ വഴികൾ വേണം.'), ('V', 'V', 'മീരേ, എല്ലാ വഴിയും ശാന്തമാണോ എന്ന് ചോദിച്ചോ?'), ('A', 'A', 'വഴികൾ ബോട്ടിനനുസരിച്ച് മാറുന്നു. ചോദിക്കൂ.'), ('V', 'wide', 'എഴുതി എടുക്കൂ. പിന്നെ ധൈര്യം കാണിക്കൂ.')],
 'എഴുതിയത് മാത്രം\nശാന്തത ഉറപ്പ്.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ ശാന്തമായ വഴികൾ വേണോ? എല്ലാ വഴിയും ഒന്നല്ല. ബോട്ടിനനുസരിച്ച് മാറുന്നു. എഴുതി എടുക്കുക. നിങ്ങൾക്ക് ശാന്തത വേണ്ടോ?',
 cap_en='Do you want quiet routes on your honeymoon trip? Not all routes are the same. They vary by boat. Get it in writing. Do you want quietness?',
 cap_mg='Honeymoon yaathrayil shanthamaaya vazhikal veno? Alla vazhiyum onna all. Boat-inunusirkki marnnu. Ezuthi edukuk. Ninge shanthataa vendooo?')
