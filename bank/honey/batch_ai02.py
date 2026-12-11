# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd006', 'surprise_planner', 'A', 'jetty', 'കേക്ക് വേണം. ആരാണ് കരുതുന്നതെന്ന്?', [('A', 'wide', 'അജ്മലേ, അവൾക്ക് സർപ്രൈസ് കേക്ക് വേണം. പക്ഷേ ബോട്ടിൽ അത് ഒരുക്കുമോ?'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ ബോട്ടിലും കേക്ക് സെർവ് ചെയ്യല്ല. അത് ഓരോപ്പറാറ്ററും വ്യത്യസ്തമാണ്.'), ('A', 'A', "ബുക്ക് ചെയ്യുന്നതിന് മുമ്പ് 'കേക്ക് സപ്പോർട്ട്' ഉണ്ടോ എന്ന് ചോദിക്കണം. ഉണ്ടെങ്കിൽ എഴുതി വാങ്ങണം."), ('V', 'wide', 'മുന്നൂട്ടി തീരുമാനിക്കാത്ത സർപ്രൈസ് ഫേയിൽ എളുപ്പം മാറാം.')],
 'സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ,\nഎഴുതി വാങ്ങൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂണിനിന്ന് കേക്ക് സർപ്രൈസ് ചിന്തിച്ചുണ്ടോ? എല്ലാ ബോട്ടിലും അത് ലഭ്യമല്ല. ഓപ്പറേറ്ററോട് മുമ്പ് ചോദിക്കുന്നത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ സുഹൃത്ത് ഇത് മറക്കില്ലേ?',
 cap_en='Planning a cake surprise for your honeymoon? Not every boat provides it. Asking the operator beforehand is essential. Will your friend forget this?',
 cap_mg='Honeymoon-ku cake surprise chinthichundo? Ella boat-ilum athu labhyamall. Operator-odu mumbol chodikuthu athyavasyam. Njan-nu friend-um ithu marakkille?')

duo('hnd007', 'budget_couple', 'A', 'canal', 'ബോട്ടിൽ എത്ര മണിക്കൂർ ഇരിക്കാം?', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ എത്ര സമയം ചെലവഴിക്കാം എന്ന് ഞങ്ങൾക്ക് അറിയില്ല.'), ('V', 'V', 'പ്രിയേ, അത് ഓരോ ബോട്ടിനും, ഓരോ ദിവസത്തും വ്യത്യസ്തമാണ്. സ്ഥിരമല്ല.'), ('A', 'A', 'ക്രൂസിംഗ് ഹൗഴ്സ് എന്ന് ചോദിക്കണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'സമയം അറിയാത്തതിനാൽ പ്ലാൻ മാറ്റേണ്ടി വരാതെ ചെയ്യൂ.')],
 'സമയം അറിയാൻ,\nഎഴുതി വാങ്ങൂ.', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടിൽ എത്ര സമയം ഇരിക്കാം എന്ന് പലർക്കും അറിയില്ല. അത് ഓരോ ദിവസത്തും മാറാം. ക്രൂസിംഗ് ഹൗഴ്സ് എന്ന് ചോദിച്ച് എഴുതി വാങ്ങുക. നിങ്ങളുടെ സഹോദരന് ഇത് അറിയില്ലേ?',
 cap_en="Many don't know how long they stay on the boat. It changes daily. Ask for cruising hours in writing. Does your brother know this?",
 cap_mg='Boat-il ethra samayam irikkam ennu palarkum arill. Athu oru divasathum maarum. Cruising hours ennu chodikuthu ezhuthi vanguthu. Njan-nu satharan-um ithu arilalle?')

duo('hnd008', 'anniversary_couple', 'A', 'ferry', 'ചെക്ക്-ഔട്ട് സമയം എത്ര?', [('A', 'wide', 'ടോണീ, ബോട്ടിൽ നിന്ന് എപ്പോൾ കിടത്തിക്കിട്ടാം എന്ന് അറിയില്ല.'), ('V', 'V', 'മീരേ, ചെക്ക്-ഔട്ട് സമയം ഓരോ ബോട്ടിനും വ്യത്യസ്തമാണ്. സ്ഥിരമല്ല.'), ('A', 'A', 'ബുക്കിംഗ് ചെയ്യുമ്പോൾ ചെക്ക്-ഔട്ട് സമയം ചോദിക്കണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'സമയം മറന്നാൽ, അടുത്ത പ്ലാൻ തകരും.')],
 'സമയം മറക്കരുത്,\nഎഴുതി വാങ്ങൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ബോട്ടിൽ നിന്ന് എപ്പോൾ കിടത്തിക്കിട്ടാം എന്ന് പലർക്കും അറിയില്ല. അത് ഓരോ ബോട്ടിനും വ്യത്യസ്തമാണ്. ചെക്ക്-ഔട്ട് സമയം എഴുതി വാങ്ങുക. നിങ്ങളുടെ സുഹൃത്തിനും ഇത് അറിയില്ലേ?',
 cap_en="Many don't know when to get off the boat. It varies by boat. Get the check-out time in writing. Does your friend know this?",
 cap_mg='Boat-il nirunnu eppol kidakkittam ennu palarkum arill. Athu oru boat-ku vythyshtam. Check-out samayam ezhuthi vanguthu. Njan-nu friend-um ithu arilalle?')

duo('hnd009', 'newly_married', 'B', 'homestay', 'ഏറ്റവും പുതിയ കഥ. ബോട്ടിൽ വേറെ ആളുകൾ.', [('A', 'wide', 'ജോമോനേ, ഞങ്ങൾക്ക് പ്രൈവേറ്റ് ബോട്ട് വേണം എന്ന് പറഞ്ഞു. പക്ഷേ മറ്റുള്ളവരും ഉണ്ടായിരുന്നു.'), ('V', 'V', 'ടീനേ, അത് എങ്ങനെ സംഭവിച്ചു? ബുക്കിംഗ് ചെയ്യുമ്പോൾ ചോദിച്ചില്ലേ?'), ('A', 'A', "അവർ 'പ്രൈവേറ്റ്' എന്ന് തിരിച്ചറിയില്ല. എഴുതി വാങ്ങിയില്ല. അതുകൊണ്ടാണ് സംഭവിച്ചത്."), ('V', 'wide', 'എഴുതി വാങ്ങാത്തതാണ് എല്ലാ പ്രശ്നത്തിനും കാരണം.')],
 'എഴുതി വാങ്ങാത്തത്,\nപ്രശ്നമാകും.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഒരു ജോഡി പ്രൈവേറ്റ് ബോട്ട് വേണം എന്ന് പറഞ്ഞു. പക്ഷേ മറ്റുള്ളവരും ഉണ്ടായിരുന്നു. എഴുതി വാങ്ങാത്തതാണ് കാരണം. നിങ്ങളുടെ സുഹൃത്തിനും ഇത് അറിയില്ലേ?',
 cap_en='A couple asked for a private boat. But others were there. Not getting it in writing was the cause. Does your friend know this?',
 cap_mg='Oru jodi private boat venam ennu parannu. Pakse mathullavrum undayirunna. Ezhuthi vangiyaathu karanam. Njan-nu friend-um ithu arilalle?')

duo('hnt010', 'budget_couple', 'A', 'kitchen', '3 കാര്യം ബോട്ടിൽ ചോദിക്കൂ:', [('A', 'wide', 'രാജേഷേ, ഒന്ന്: ബോട്ടിൽ വേറെ ആളുകളുണ്ടോ എന്ന് ചോദിക്കൂ.'), ('V', 'V', 'ബിന്ദൂ, രണ്ട്: ക്രൂസിംഗ് ഹൗഴ്സ് എന്ന് ചോദിക്കൂ. എഴുതി വാങ്ങൂ.'), ('A', 'A', 'മൂന്ന്: ചെക്ക്-ഔട്ട് സമയം ചോദിക്കൂ. എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'ഇവ മൂന്നും എഴുതി വാങ്ങിയാൽ, പ്രശ്നങ്ങൾ കുറയും.')],
 '3 കാര്യം ചോദിക്കൂ,\nഎഴുതി വാങ്ങൂ.', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ 3 കാര്യം ചോദിക്കുക. വേറെ ആളുകളുണ്ടോ, ക്രൂസിംഗ് ഹൗഴ്സ്, ചെക്ക്-ഔട്ട് സമയം. എല്ലാം എഴുതി വാങ്ങുക. നിങ്ങളുടെ സുഹൃത്തിനും ഇത് അറിയില്ലേ?',
 cap_en='Ask 3 things when booking a boat. Others on board, cruising hours, check-out time. Get all in writing. Does your friend know this?',
 cap_mg='Boat book cheyyumbol 3 kaaryam chodikku. Velle aalukkulundo, cruising hours, check-out samayam. Ellam ezhuthi vanguthu. Njan-nu friend-um ithu arilalle?')

