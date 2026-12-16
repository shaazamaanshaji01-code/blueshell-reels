# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd176', 'kids_small', 'B', 'kitchen', 'കുട്ടികൾക്ക് ബോട്ടിൽ എരിവ് കുറഞ്ഞ\nഭക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'രാജേഷേ, കുട്ടികളെയും കൊണ്ട് വരുമ്പോൾ അവർക്ക് എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, പൊതുവെ ഹൗസ്\u200cബോട്ടിലെ മെനു എല്ലാവർക്കും ഒരുപോലെയാണ് ഉണ്ടാക്കാറുള്ളത്.'), ('A', 'A', 'അപ്പോൾ കുട്ടികൾക്ക് വേണ്ടി പ്രത്യേകം എന്തെങ്കിലും ചെയ്യാമോ?'), ('V', 'wide', 'കുട്ടികൾക്ക് എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെന്ന് ബുക്കിങ് സമയത്ത് തന്നെ അറിയിക്കണം.'), ('V', 'V', 'മെനുവിൽ എന്തൊക്കെ മാറ്റങ്ങൾ വരുത്താമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അത് നല്ലതാണ്, നേരത്തെ പറഞ്ഞാൽ അവർക്ക് തയ്യാറാക്കാൻ എളുപ്പമാകും.')],
 'കുട്ടികൾക്കും ഭക്ഷണം\nഇഷ്ടപ്പെടണം', topics.CTAS['family'][0], theme='new',
 cap_ml='ഹൗസ്\u200cബോട്ട് യാത്രയിൽ കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ? മെനുവിനെക്കുറിച്ച് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Can you get mild food for kids on a houseboat? Note these things about the menu before your Alleppey trip.',
 cap_mg='Kuttikalkku houseboat-il spicy allaatha food kittumo? Menu-vinekkurichu ee karyangal sradhikkuka.')

duo('fmd177', 'joint_family', 'A', 'veranda', 'ഡേ ക്രൂയിസ് മതിയോ അതോ\nതാമസം വേണോ?', [('A', 'wide', 'ബാലാ, കുടുംബത്തോടൊപ്പം പോകുമ്പോൾ ഡേ ക്രൂയിസ് മതിയോ അതോ രാത്രി താമസിക്കണോ?'), ('V', 'V', 'ശാന്തേ, നിങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ച് ഇത് മാറിക്കൊണ്ടിരിക്കും.'), ('A', 'A', 'രണ്ടും തമ്മിലുള്ള പ്രധാന വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ഡേ ക്രൂയിസ് വൈകുന്നേരം തീരും, താമസം ഉണ്ടെങ്കിൽ കായൽ തീരത്ത് രാത്രി ഉറങ്ങാം.'), ('V', 'V', 'എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'എങ്കിൽ എസി സമയവും ചെക്ക് ഇൻ സമയവും വാട്സാപ്പിൽ ചോദിക്കാം.')],
 'നിങ്ങളുടെ ഇഷ്ടം നോക്കി\nയാത്ര തീരുമാനിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ ഡേ ക്രൂയിസ് മതിയോ അതോ ഹൗസ്\u200cബോട്ടിൽ താമസിക്കണോ? തീരുമാനമെടുക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Day cruise or overnight stay in Alleppey? Consider these points before making your decision.',
 cap_mg='Day cruise aano overnight stay aano nallathu? Alleppey trip plan cheyyumpol ithu sradhikkuka.')

duo('fmd178', 'non_swimmers', 'B', 'canal', 'നീന്തൽ അറിയാത്തവർക്ക്\nഹൗസ്\u200cബോട്ട് സുരക്ഷിതമാണോ?', [('A', 'wide', 'സുനിലേ, ഞങ്ങളുടെ കൂട്ടത്തിൽ ആർക്കും നീന്തൽ അറിയില്ല, ബോട്ടിൽ പേടിയുണ്ടാകുമോ?'), ('V', 'V', 'പ്രിയേ, അതിന്റെ ആവശ്യമില്ല, പക്ഷേ ലൈഫ് ജാക്കറ്റ് നിർബന്ധമായും ധരിക്കണം.'), ('A', 'A', 'എപ്പോഴും ലൈഫ് ജാക്കറ്റ് ഇട്ടു ഇരിക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'തുറസ്സായ ഡെക്കിൽ ഇരിക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ഇടുന്നതാണ് ഏറ്റവും സുരക്ഷിതം.'), ('V', 'V', 'എല്ലാ യാത്രക്കാർക്കും കൃത്യമായ അളവിലുള്ള ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷയ്ക്കാണ് നമ്മൾ മുൻഗണന നൽകേണ്ടത്.')],
 'സുരക്ഷയ്ക്കായി എപ്പോഴും\nലൈഫ് ജാക്കറ്റ്', topics.CTAS['family'][0], theme='crm',
 cap_ml='നീന്തൽ അറിയാത്തവർ ആലപ്പുഴ ഹൗസ്\u200cബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. സുരക്ഷാ മുൻകരുതലുകൾ മറക്കരുത്.',
 cap_en='Safety tips for non-swimmers on an Alleppey houseboat trip. Never ignore these safety measures.',
 cap_mg='Neenthal ariyathavar Alleppey houseboat yathrayil sradhikkenda karyangal. Safety first.')

duo('fmt179', 'joint_family', 'B', 'homestay', '3 കാര്യം: വലിയ കുടുംബമായി\nയാത്ര പോകുമ്പോൾ!', [('A', 'wide', 'ജോമോനേ, ഞങ്ങൾ ഒരു പത്തു പതിനഞ്ചു പേരുണ്ട്, ഒരുമിച്ച് യാത്ര ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ടീനേ, തീർച്ചയായും, വലിയ ബോട്ടുകൾ ലഭ്യമാണ്, പക്ഷേ ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ആദ്യം, എല്ലാവർക്കും ഇരിക്കാൻ സൗകര്യമുള്ള ബെഡ്റൂമുകളുടെ എണ്ണം ചോദിക്കണം.'), ('V', 'V', 'രണ്ടാമത്, ക്രൂയിസിങ് സമയം എത്ര മണിക്കൂർ ഉണ്ടെന്ന് വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'V', 'മൂന്നാമത്, എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പ് വരുത്തണം.'), ('A', 'wide', 'ഇതെല്ലാം നേരത്തെ ചോദിച്ചാൽ കൺഫ്യൂഷൻ ഒഴിവാക്കാം, അല്ലെ?')],
 'വലിയ കുടുംബത്തിനും\nയാത്ര ഉഷാറാക്കാം', topics.CTAS['family'][0], theme='tip',
 cap_ml='വലിയ കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്\u200cബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ.',
 cap_en='3 things to check when planning an Alleppey houseboat trip with a large family.',
 cap_mg='Valiya family-yumayi Alleppey trip plan cheyyumpol sradhikkenda 3 karyangal.')

