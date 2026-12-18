# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd360', 'anniversary_couple', 'A', 'sunset', 'സൂര്യസ്തമയം കാണാൻ എപ്പോൾ?', [('A', 'wide', 'ലിജോ, സൂര്യസ്തമയം കാണാൻ ബോട്ട് എവിടെയായിരിക്കണം?'), ('V', 'V', 'രശ്മീ, സമയം ദിവസത്തിനനുസരിച്ച് മാറുന്നു.'), ('A', 'A', 'അതെ, ഞാൻ അറിഞ്ഞില്ല.'), ('V', 'wide', 'ഓപ്പറേറ്ററോട് ചോദിക്കൂ, എഴുതി വാങ്ങൂ.'), ('V', 'V', 'വാട്സാപ്പിൽ ഉറപ്പിക്കാൻ മനസ്സിലാക്കൂ.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ചോദിക്കാം.')],
 'സമയം എഴുതി\nവാങ്ങണം.', topics.CTAS['honey'][0], theme='new',
 cap_ml='Boat house യിൽ സൂര്യസ്തമയം കാണാൻ ശ്രമിക്കുമ്പോൾ സമയം അറിയണം. സമയം ദിവസത്തിനനുസരിച്ച് മാറുന്നു. നിങ്ങൾ സമയം ചോദിച്ചോ?',
 cap_en='Trying to see sunset on a boat house? The time changes daily. Ask the operator and get it in writing. Did you ask for the time?',
 cap_mg='Boat house-nil suryasthamam kaananu shramikkumbol samayam aryinam. Samayam divasathinunusarichu marunnu. Nginge samayam chodikko?')

duo('hnd361', 'surprise_planner', 'B', 'kitchen', 'ഹണിമൂൺ കേക്ക് ആർ ഒരുക്കും?', [('A', 'wide', 'രാജേഷേ, ബോട്ടിൽ കേക്ക് കിട്ടുമോ? ആർ ഒരുക്കും?'), ('V', 'V', 'ബിന്ദൂ, ഓപ്പറേറ്റർ അനുസരിച്ച് മാറുന്നു. ചോദിക്കൂ.'), ('A', 'A', 'ഞാൻ ചോദിച്ചിട്ടില്ല.'), ('V', 'wide', 'എഴുതി വാങ്ങൂ, വേണ്ടിയില്ലെങ്കിൽ.'), ('V', 'V', 'പിന്നീട് വിഷമം ഒഴിവാക്കാൻ.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ ചോദിക്കാം.')],
 'കേക്ക് ഉണ്ടോ?\nഇത് ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='Boat house യിൽ ഹണിമൂൺ കേക്ക് വേണോ? ഓപ്പറേറ്റർ അനുസരിച്ച് മാറുന്നു. എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക. നിങ്ങൾ ചോദിച്ചോ?',
 cap_en='Want a honeymoon cake on a boat house? It varies by operator. Get it in writing to be sure. Did you ask?',
 cap_mg='Boat house-nil honeymoon cake vendano? Operator anusarichu marunnu. Ezhuthi vaanganu shraddhikkuk. Nginge chodikko?')

duo('hnt362', 'budget_couple', 'B', 'veranda', '3 കാര്യം ചോദിക്കൂ:', [('A', 'wide', 'ബാലാ, ഹണിമൂൺ ബോട്ട് ബുക്കിംഗ് ചെയ്യുമ്പോൾ എന്ത് ചോദിക്കണം?'), ('V', 'V', 'ശാന്തേ, സ്വകാര്യത, സമയം, കേക്ക് എന്നിവ ചോദിക്കൂ.'), ('A', 'A', 'അതെ, ഞാൻ അറിഞ്ഞില്ല.'), ('V', 'wide', 'എഴുതി വാങ്ങൂ, പിന്നീട് വിഷമം ഒഴിവാക്കാൻ.'), ('V', 'V', 'വാട്സാപ്പിൽ ഉറപ്പിക്കാൻ മനസ്സിലാക്കൂ.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ചോദിക്കാം.')],
 '3 കാര്യം ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['honey'][0], theme='tip',
 cap_ml='Boat house ബുക്കിംഗ് ചെയ്യുമ്പോൾ 3 കാര്യം ചോദിക്കുക: സ്വകാര്യത, സമയം, കേക്ക്. എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക. നിങ്ങൾ ചോദിച്ചോ?',
 cap_en='When booking a boat house, ask 3 things: privacy, time, cake. Get it in writing to be sure. Did you ask?',
 cap_mg='Boat house booking cheyyumbol 3 karyam chodikku: privacy, samayam, cake. Ezhuthi vaanganu shraddhikkuk. Nginge chodikko?')

duo('hnd363', 'anniversary_couple', 'A', 'ferry', 'ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്നവർക്ക്', [('A', 'wide', 'ടോണീ, ഹണിമൂൺ പ്ലാൻ ചെയ്തോ? ഞാൻ ഒരു ചോദ്യം ചോദിക്കാം.'), ('V', 'V', 'മീരേ, ശരി, ചോദിക്കൂ.'), ('A', 'A', 'ബോട്ടിൽ എവിടെയെല്ലാം പോകും?'), ('V', 'wide', 'റൂട്ട് ദിവസത്തിനനുസരിച്ച് മാറുന്നു.'), ('V', 'V', 'ഓപ്പറേറ്ററോട് ചോദിക്കൂ, എഴുതി വാങ്ങൂ.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ അയയ്ക്കാം.')],
 'റൂട്ട് എഴുതി\nവാങ്ങണം.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='Boat house യിൽ ഹണിമൂൺ പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ട് അറിയണം. റൂട്ട് ദിവസത്തിനനുസരിച്ച് മാറുന്നു. നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയക്കൂ.',
 cap_en='Planning a honeymoon on a boat house? Know the route. The route changes daily. Send this to your friends.',
 cap_mg='Boat house-nil honeymoon plan cheyyumbol route aryinam. Route divasathinunusarichu marunnu. Ninge kootukaarkku idu aaykkuk.')

