# group: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd116', 'office_friends', 'B', 'veranda', 'ഓഫീസ് കൂട്ടായ്മയിൽ റൂം തികയാതെ വരുമോ?', [('A', 'wide', 'ബാലാ, ചിലർ എപ്പോഴും ക്ലിനിക്കൽ ആയിരിക്കണം, പക്ഷേ ബേഡ് എണ്ണം എങ്ങനെതെന്ന് അറിയില്ല.'), ('V', 'V', 'ശാന്തേ, അതെങ്കിലും ഒരു ബോട്ടിൽ പോരേ?'), ('A', 'A', 'ഒരു ബോട്ടിന്റെ കപ്പാസിറ്റി വ്യത്യാസപ്പെടാം, അതിനാൽ രണ്ട് ബോട്ട് വേണ്ടി വന്നാലോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'ലിഖിതമായ ഉത്തരം വാട്ട്\u200cസാപ്പിൽ വാങ്ങണം.')],
 'ആദ്യം ചോദിക്കൂ\nപിന്നെ ബുക്ക് ചെയ്യൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഓഫീസ് കൂട്ടായ്മയിൽ ബേഡ് എണ്ണം ഇത് മതി എന്നു പറയാൻ പറ്റില്ല. ഓരോ ബോട്ടിനും കപ്പാസിറ്റി വ്യത്യസ്തമാണ്. നിങ്ങളുടെ ടീമിനും ഇത് അറിയണം എന്ന് തോന്നുന്നില്ലേ?',
 cap_en='Bed count for office trips is not fixed. Each boat has a different capacity. Do you want your team to know this before planning?',
 cap_mg='Office trip bed count is not fixed. Each boat has different capacity. Do you want your team to know this before planning?')

duo('grd117', 'big_gang', 'B', 'canal', 'വലിയ സംഘം വരുമ്പോൾ ഒന്നു ചോദിക്കേണ്ടത്', [('A', 'wide', 'സുനിലേ, 12 പേർ ഒരു ബോട്ടിൽ കയറാമോ എന്ന് ചോദിച്ചു, പക്ഷേ ഉത്തരം ക്ലിയാർ അല്ലായിരുന്നു.'), ('V', 'V', 'പ്രിയേ, എന്ത് പ്രശ്നമാണ്? എല്ലാവർക്കും സൗകര്യം വേണമല്ലോ.'), ('A', 'A', 'ബോട്ടിന്റെ തരം തന്നെ മാറാം, അതിനാൽ എത്ര പേർക്ക് സ്ഥലമുണ്ട് എന്ന് ലിഖിതമായി ചോദിക്കണം.'), ('V', 'wide', 'വാട്ട്\u200cസാപ്പ് മെസേജ് സൂക്ഷിക്കൂ.')],
 'ലിഖിതം വാങ്ങൂ\nസംഭവിക്കില്ല', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ സംഘത്തിന് ഒരു ബോട്ട് മതിയോ എന്ന് ചോദിക്കുമ്പോൾ ഉത്തരം ക്ലിയാർ അല്ല. ബോട്ടിന്റെ തരം തന്നെ മാറാം. നിങ്ങളുടെ സംഘത്തിനും ഇത് വേണ്ടേ?',
 cap_en='Asking if one boat is enough for a big gang gives unclear answers. The boat type might change. Does your gang need this?',
 cap_mg='Asking if one boat is enough for a big gang gives unclear answers. The boat type might change. Does your gang need this?')

duo('grd118', 'girls_trip', 'B', 'balcony', 'പെൺകുട്ടികളുടെ യാത്രയിൽ സംഭവിച്ച ഘടന', [('A', 'wide', 'വിവേക്, ഞങ്ങളുടെ കൂട്ടം ഒരു ബോട്ടിൽ കയറാൻ തീരുമാനിച്ചു, പക്ഷേ റൂമുകൾ പൂർണ്ണമായി ഉപയോഗിക്കാനായില്ല.'), ('V', 'V', 'അമ്മൂ, എന്തുകൊണ്ട്? ചിലർ റൂമിൽ നിന്നിട്ട് പുറത്തേക്ക് വരാൻ തയാറായില്ല.'), ('A', 'A', 'റൂം അലോക്കേഷൻ തന്നെ ചോദിച്ചാൽ ആദ്യം എങ്ങനെ നിൽക്കാം എന്ന് ക്ലിയാർ ആകും.'), ('V', 'wide', 'പെൺകുട്ടികളുടെ കൂട്ടത്തിന് ഇത് വളരെ വേണം.')],
 'റൂം ചോദിക്കൂ\nഅടുത്തതിലേക്ക് പോകൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='പെൺകുട്ടികളുടെ യാത്രയിൽ റൂം അലോക്കേഷൻ ക്ലിയാർ അല്ലായിരുന്നു. ആദ്യം ചോദിച്ചാൽ എങ്ങനെ നിൽക്കാം എന്ന് മനസ്സിലാകും. നിങ്ങളുടെ കൂട്ടത്തിനും ഇത് വേണ്ടേ?',
 cap_en='Girl trip had unclear room allocation. Asking first makes it clear how to stay. Does your group need this?',
 cap_mg='Girl trip had unclear room allocation. Asking first makes it clear how to stay. Does your group need this?')

duo('grd119', 'bachelor_trip', 'A', 'ferry', 'ബാച്ചിലർ ട്രിപ്പിൽ ആളുകൾ കൂടിയാലോ?', [('A', 'wide', 'ടോണീ, ആദ്യം 8 പേർ ആയിരുന്നു, പിന്നെ 2 പേർ കൂടി വന്നു, എന്തായാലോ?'), ('V', 'V', 'മീരേ, ബോട്ട് മാറാൻ വേണ്ടിയാണോ?'), ('A', 'A', 'ആളെണ്ണം മാറുമ്പോൾ ബോട്ടിന്റെ തരം മാറാം, അതിനാൽ മാറ്റം അറിയിക്കണം.'), ('V', 'wide', 'ലിഖിതമായി മാറ്റം അറിയിക്കൂ.')],
 'മാറ്റം അറിയിക്കൂ\nബോട്ട് മാറും', topics.CTAS['group'][0], theme='faq',
 cap_ml='ബാച്ചിലർ ട്രിപ്പിൽ ആളുകൾ കൂടിയാൽ ബോട്ട് മാറാം. മാറ്റം അറിയിച്ചാൽ മാത്രമേ ക്ലിയാർ ആകൂ. നിങ്ങളുടെ കൂട്ടത്തിനും ഇത് വേണ്ടേ?',
 cap_en='If people increase in a bachelor trip, the boat might change. Informing the change makes it clear. Does your group need this?',
 cap_mg='If people increase in a bachelor trip, the boat might change. Informing the change makes it clear. Does your group need this?')

duo('grt121', 'college_friends', 'A', 'park', '3 കാര്യം: ഗ്രൂപ്പ് യാത്രയിൽ അറിയണം', [('A', 'wide', 'അനന്തു, ഒന്ന്: ബോട്ടിന്റെ കപ്പാസിറ്റി, രണ്ട്: റൂം അലോക്കേഷൻ, മൂന്ന്: മാറ്റങ്ങൾ അറിയിക്കൽ.'), ('V', 'V', 'ഗായത്രീ, എന്തുകൊണ്ട് ഇവ പ്രധാനം?'), ('A', 'A', 'ഇവ അറിയാതെ യാത്ര ചെയ്താൽ അസ്വിധഗതം ഉണ്ടാകും.'), ('V', 'wide', 'ചോദിക്കൂ, ലിഖിതം വാങ്ങൂ, പിന്നെ യാത്ര ചെയ്യൂ.')],
 'ചോദിക്കൂ\nലിഖിതം വാങ്ങൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പ് യാത്രയിൽ 3 കാര്യം അറിയണം: കപ്പാസിറ്റി, റൂം, മാറ്റങ്ങൾ. ഇവ അറിയാതെ യാത്ര ചെയ്താൽ അസ്വിധഗതം. നിങ്ങളുടെ കൂട്ടത്തിനും ഇത് വേണ്ടേ? ഈ വീഡിയോ നിങ്ങളുടെ ഫ്രണ്ട്സിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know 3 things for group trips: capacity, rooms, changes. Traveling without these causes trouble. Send this to your friends.',
 cap_mg='Know 3 things for group trips: capacity, rooms, changes. Traveling without these causes trouble. Send this to your friends.')

