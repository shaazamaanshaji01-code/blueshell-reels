# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd351', 'joint_family', 'A', 'canal', 'വലിയ ഫാമിലിക്ക് ഓരോന്നിന് റൂം വേണോ?', [('A', 'wide', 'സുനിലേ, വലിയ ഫാമിലിക്ക് ഓരോന്നിന് റൂം വേണോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'പ്രിയേ, ബോട്ടിലെ ബെഡ് റൂം എണ്ണം দিন അനുസരിച്ച് മാറാം.'), ('A', 'A', 'എല്ലാവരുമെങ്ങനെ താമസിക്കും?'), ('V', 'wide', 'ആദ്യം ബെഡ് കൗണ്ട് ചോദിക്കൂ. സാധാരണയ്ക്ക് ഇത് സ്ഥിരമല്ല.'), ('V', 'V', 'സംഗതി മനസ്സിലാക്കിയാൽ മാത്രം ബുക്കിംഗ് ചെയ്യൂ. പിന്നീട് തർക്കങ്ങൾ വരാം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോഴും ചോദിക്കുന്നു.')],
 'ബെഡ് എണ്ണം.\nമുൻപ് ചോദിക്കൂ.', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബം ഭാഗ്യം സംഭവിക്കുമ്പോൾ ബെഡ് റൂം എണ്ണം അനിശ്ചിതമാണ്. ബുക്കിംഗ് മുൻപ് ഇത് വ്യക്തമാക്കൂ. നിങ്ങളുടെ ഫാമിലിക്ക് ഇത് വേണ്ടോ?',
 cap_en='For large families, bedroom counts vary. Clarify this before booking to avoid confusion. Does your family need this clarity?',
 cap_mg='Valiya family-ku bedroom count unischitam. Booking-munpu idu vyakthamakku. Neru family-ku idu vendumo?')

duo('fmd353', 'kids_small', 'B', 'homestay', 'കുട്ടികൾക്ക് മൈൽഡ് ഫുഡ് വേണോ? ചോദിക്കൂ', [('A', 'wide', 'ജോമോനേ, കുട്ടികൾക്ക് മൈൽഡ് ഫുഡ് വേണോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'ടീനേ, മെനുവേണ്ടാൻ ദിവസം അനുസരിച്ച് മാറാം. എരിവില്ലാത്തത് എഴുതിപ്പോർപ്പിക്കൂ.'), ('A', 'A', 'എരിവില്ലാത്തത് ഉണ്ടാകുമോ?'), ('V', 'wide', 'ഇത് സ്ഥിരമല്ല. ചോദിച്ചാൽ മാത്രം ലഭിക്കും. ഇത് വ്യക്തമാക്കൂ.'), ('V', 'V', 'കുട്ടികൾക്ക് ഗാസ്ട്രിക് വരാതിരിക്കാൻ മൈൽഡ് ഫുഡ് ആവശ്യമാണ്.'), ('A', 'wide', 'ഞാൻ ഇപ്പോഴും ചോദിക്കുന്നു.')],
 'മൈൽഡ് ഫുഡ്.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['family'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ കുട്ടികളുമായുള്ള യാത്രയിൽ മൈൽഡ് ഫുഡ് ആവശ്യമാണോ? ബുക്കിംഗ് മുൻപ് ഇത് എഴുതിപ്പോർപ്പിക്കൂ. ഇത് നിങ്ങളുടെ ബെസ്റ്റ് ഫ്രണ്ട്\u200cക്കയയക്കൂ, അവരും കുട്ടികളുമായ് പോകുന്നു.',
 cap_en="Need mild food for your kids' trip? Get it in writing before booking. Send this to your best friend who is traveling with kids.",
 cap_mg='Ningu kutikaludal trip-il mild food avashyama? Booking-munpu idu writing-il vangi. Idhu ningu best friend-kay ayakkoo, avanum kutikalumay pookunnu.')

duo('fmd354', 'elders_trip', 'A', 'ferry', 'പ്രായമായവർക്ക് ടോയിലറ്റ് എളുപ്പമാണോ?', [('A', 'wide', 'ടോണീ, പ്രായമായവർക്ക് ടോയിലറ്റ് എളുപ്പമാണോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'മീരേ, ബോട്ടിലെ ടോയിലറ്റ് ആക്സസ് സ്ഥിരമല്ല. കയറാൻ കടുപ്പം ചോദിക്കൂ.'), ('A', 'A', 'കടുപ്പം ഉണ്ടെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'സഹായം ചോദിക്കൂ. ഇത് എഴുതി വാങ്ങൂ.'), ('V', 'V', 'പ്രായമായവർക്ക് ബാൽൻസ് നിലനിർത്താൻ കഷ്ടമാണ്. സഹായം അത്യാവശ്യം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോഴും ചോദിക്കുന്നു.')],
 'ടോയിലറ്റ് ആക്സസ്.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['family'][0], theme='new',
 cap_ml='പ്രായമായവർക്ക് ടോയിലറ്റ് ആക്സസ് പ്രശ്നമാകാം. ബോട്ടിൽ കയറാൻ സഹായം എഴുതിപ്പോർപ്പിക്കൂ. നിങ്ങളുടെ അമ്മച്ചിക്ക് ഇത് വേണ്ടോ?',
 cap_en='Toilet access can be an issue for elders. Get boarding assistance in writing. Does your mother need this?',
 cap_mg='Prayamaavadarkku toilet access prashnamakam. Boat-il kayarna sahayam writing-il vangi. Neru ammachi-ku idu vendumo?')

