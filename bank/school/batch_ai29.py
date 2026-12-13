# school: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd122', 'school_teacher', 'A', 'classroom', 'സ്കൂൾ ട്രിപ്പിന് ലൈഫ് ജാക്കറ്റ്\nഎല്ലാവർക്കും വേണോ?', [('A', 'wide', 'ആദർശേ, സ്കൂൾ ട്രിപ്പിന് എല്ലാ കുട്ടികൾക്കും ലൈഫ് ജാക്കറ്റ് കിട്ടുമോ?'), ('V', 'V', 'നിമ്മീ, തീർച്ചയായും, ചെറിയ കുട്ടികൾക്കുള്ള സൈസും ബോട്ടിൽ ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'എണ്ണത്തിന് അനുസരിച്ച് ജാക്കറ്റ് ഉണ്ടെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങിക്കോ.'), ('V', 'wide', 'സുരക്ഷയുടെ കാര്യത്തിൽ ഒരു വിട്ടുവീഴ്ചയും പാടില്ല.')],
 'കുട്ടികളുടെ സുരക്ഷയ്ക്ക്\nലൈഫ് ജാക്കറ്റ് നിർബന്ധം', topics.CTAS['school'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ സ്കൂൾ കുട്ടികളുടെ സുരക്ഷയ്ക്ക് മുൻഗണന നൽകാം. ലൈഫ് ജാക്കറ്റുകളുടെ എണ്ണം മുൻകൂട്ടി ഉറപ്പാക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് അയക്കൂ.',
 cap_en='Prioritize student safety on Alleppey houseboat trips. Ensure life jackets for everyone. Ask for details via message.',
 cap_mg='Alappuzha houseboat yathrayil school kuttikalude suraksha urappaaku. Life jacket ennam munkootti chodikkoo. Kooduthal vivarangalkku message ayakkuka.')

duo('scd123', 'pta_planner', 'B', 'houseboat', 'സ്റ്റുഡന്റ്സിനെ ഡെക്കിൽ\nഎങ്ങനെ നോക്കണം?', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾ അപ്പർ ഡെക്കിൽ കയറുമ്പോൾ നമ്മൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, മുതിർന്നവരുടെ മേൽനോട്ടം എപ്പോഴും വേണം, വശങ്ങളിൽ നിൽക്കാൻ അനുവദിക്കരുത്.'), ('A', 'A', 'ഓരോ ഗ്രൂപ്പിനും ഓരോ അധ്യാപകർക്ക് ചുമതല നൽകുന്നത് നന്നായിരിക്കും.'), ('V', 'wide', 'ജാഗ്രത ഉണ്ടെങ്കിൽ യാത്ര സുരക്ഷിതമാക്കാം.')],
 'ഡെക്കിൽ കുട്ടികൾക്ക്\nഎപ്പോഴും ശ്രദ്ധ വേണം', topics.CTAS['school'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ കുട്ടികൾ അപ്പർ ഡെക്കിൽ കയറുമ്പോൾ പ്രത്യേകം ശ്രദ്ധിക്കുക. അധ്യാപകരുടെ മേൽനോട്ടം ഉറപ്പാക്കണം. ഈ കാര്യങ്ങൾ പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Supervise students on the upper deck of the houseboat. Ensure teacher monitoring at all times. Have you planned this?',
 cap_mg='Houseboat yathrayil kuttikal upper deck-il kayrumbol shradhikkanam. Teachers monitoring urappaakkuka. Ee karyangal plan cheythittundo?')

duo('scd124', 'tuition_centre', 'B', 'office', 'ട്യൂഷൻ ട്രിപ്പിന്\nപെർമിഷൻ ലെറ്റർ വേണോ?', [('A', 'wide', 'രാഹുലേ, ട്യൂഷൻ സെന്ററിൽ നിന്ന് പോകുമ്പോൾ ബോട്ടിൽ പെർമിഷൻ ലെറ്റർ ചോദിക്കുമോ?'), ('V', 'V', 'നേഹേ, സ്ഥാപനത്തിന്റെ നിയമം അനുസരിച്ചുള്ള ലെറ്റർ നിങ്ങളുടെ പക്കൽ കരുതുന്നത് നല്ലതാണ്.'), ('A', 'A', 'ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി മുൻകൂട്ടി ചോദിച്ച് വാങ്ങണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായാൽ യാത്ര സമാധാനമാകും.')],
 'ആവശ്യമായ രേഖകൾ\nകൈയ്യിൽ കരുതുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='ട്യൂഷൻ സെന്റർ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ സ്ഥാപനത്തിന്റെ അനുമതി പത്രം കരുതുക. ബോർഡിങ് സമയവും സ്ഥലവും മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങളുടെ പ്ലാൻ റെഡിയാണോ?',
 cap_en='Keep permission letters ready for tuition center trips. Confirm boarding time and location in advance. Is your plan ready?',
 cap_mg='Tuition centre trip plan cheyumbol permission letter karuthuka. Boarding samayavum sthalavum chodikkanam. Ningalude plan ready aano?')

duo('scd125', 'ncc_nss', 'B', 'canal', 'എൻസിസി ക്യാമ്പ് ട്രിപ്പിൽ\nഎണ്ണം മാറിയാൽ?', [('A', 'wide', 'സുനിലേ, കുട്ടികളുടെ എണ്ണത്തിൽ അവസാന നിമിഷം മാറ്റം വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'പ്രിയേ, അത് നേരത്തെ തന്നെ ബോട്ടുകാരെ അറിയിക്കണം, ഗസ്റ്റ് ലിമിറ്റ് ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടും.'), ('A', 'A', 'വാട്സാപ്പിൽ കുട്ടികളുടെ എണ്ണവും വയസ്സും കൃത്യമായി അയച്ചു കൊടുക്കുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം നൽകുന്നത് പ്രശ്നങ്ങൾ ഒഴിവാക്കും.')],
 'കുട്ടികളുടെ എണ്ണം\nനേരത്തെ അറിയിക്കുക', topics.CTAS['school'][0], theme='new',
 cap_ml='എൻസിസി ക്യാമ്പ് കഴിഞ്ഞ് ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ കുട്ടികളുടെ എണ്ണം കൃത്യമായി അറിയിക്കുക. ഗസ്റ്റ് ലിമിറ്റ് ബോട്ടിന് അനുസരിച്ച് മാറും. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Inform the exact number of students for NCC camp houseboat trips. Guest limits vary by boat. Message for more info.',
 cap_mg='NCC camp kazhinju houseboat yathra pokumbol kuttikalude ennam urappaakkuka. Guest limit boat-inu anusarichu maarum. Kooduthal ariyan message cheyyu.')

duo('scd126', 'school_teacher', 'A', 'veranda', 'സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ\nഈ റീൽ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ബാലാ, സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഭക്ഷണത്തിന്റെ കാര്യം എങ്ങനെ ചോദിക്കണം?'), ('V', 'V', 'ശാന്തേ, കുട്ടികൾക്ക് വേണ്ട സ്പെഷ്യൽ മെനു ഉണ്ടെങ്കിൽ അത് നേരത്തെ വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയവും റൂട്ടും എഴുതി വാങ്ങാൻ മറക്കരുത്.'), ('V', 'wide', 'ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ടീച്ചർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.')],
 'ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന\nടീച്ചർക്ക് ഇത് അയക്കൂ', topics.CTAS['school'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന അധ്യാപകർക്കായി ചില ടിപ്സ്. ഭക്ഷണവും സമയവും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ റീൽ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ടീച്ചർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Tips for teachers planning an Alleppey houseboat trip. Clarify food and timings in advance. Send this reel to the teacher planning the trip.',
 cap_mg='Alappuzha houseboat yathra plan cheyyunna teachers-inu ulla tips. Food-um samayavum nerathe chodikkanam. Ee reel trip plan cheyyunna teacher-ku ayachu kodukkoo.')

duo('sct127', 'pta_planner', 'B', 'park', '3 കാര്യം:\nപിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'അനന്തു, പിടിഎ ട്രിപ്പിന് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗായത്രീ, ഒന്ന്: എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്. രണ്ട്: അപ്പർ ഡെക്കിലെ സുരക്ഷ. മൂന്ന്: ഭക്ഷണ മെനു.'), ('A', 'A', 'ഇതൊക്കെ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പുവരുത്താൻ മറക്കരുത്.'), ('V', 'wide', 'പ്ലാനിംഗ് കൃത്യമായാൽ യാത്ര ഉഷാറാകും.')],
 'മുൻകൂട്ടി ചോദിക്കുക\nയാത്ര സുരക്ഷിതമാക്കുക', topics.CTAS['school'][0], theme='tip',
 cap_ml='പിടിഎ ഹൗസ്ബോട്ട് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. സുരക്ഷയും ഭക്ഷണവും നേരത്തെ ഉറപ്പാക്കുക. കൂടുതൽ ടിപ്സിനായി ഫോളോ ചെയ്യൂ.',
 cap_en='3 things to note while planning a PTA houseboat trip. Ensure safety and food details early. Follow for more tips.',
 cap_mg='PTA houseboat trip plan cheyumbol shradhikkaanda 3 karyangal. Safety-um food-um nerathe urappaakkuka. Kooduthal tips-inaayi follow cheyyu.')

