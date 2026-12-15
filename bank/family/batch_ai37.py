# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd162', 'joint_family', 'B', 'home', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nയാത്രയ്ക്ക് ഏത് ദിവസമാണ് നല്ലത്?', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ കുടുംബവുമായി ബോട്ട് യാത്രയ്ക്ക് ഏത് ദിവസമാണ് നല്ലത്?'), ('V', 'V', 'സ്നേഹേ, തിരക്ക് കുറവുള്ള പ്രവൃത്തി ദിവസങ്ങൾ നോക്കുന്നതാണ് എപ്പോഴും നല്ലത്.'), ('A', 'A', 'അതെന്താണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'കൂടുതൽ സമയം സമാധാനമായി കായൽ ആസ്വദിക്കാൻ അതാണ് നല്ലത്.'), ('V', 'V', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ ഓരോ ബോട്ടിലും മാറാറുണ്ട്, അത് ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ലീവ് തുടങ്ങുമ്പോൾ തന്നെ ഒരു ഡേറ്റ് ഫിക്സ് ചെയ്യാം.')],
 'ഈ വീഡിയോ\nഗൾഫിലുള്ളവർക്ക് അയക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് നാട്ടിൽ എത്തുന്നവർക്ക് കുടുംബവുമായി ആലപ്പുഴ ഹൗസ്\u200cബോട്ട് യാത്ര പ്ലാൻ ചെയ്യാൻ ഇതാ ഒരു ടിപ്പ്. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='A tip for those coming from Gulf on vacation to plan an Alleppey houseboat trip with family. Send this to them.',
 cap_mg='Gulf-il ninnu vacation-nu varunnavarkku family-umayi Alleppey houseboat yathra plan cheyyaan oru tip. Ee video avarkku ayachu kodukku.')

duo('fmd163', 'first_family_trip', 'B', 'balcony', 'ഡേ ക്രൂയിസ് ആണോ\nഓവർനൈറ്റ് ആണോ നല്ലത്?', [('A', 'wide', 'വിവേക്, കുടുംബത്തോടൊപ്പം ആദ്യ യാത്രയ്ക്ക് ഡേ ക്രൂയിസ് ആണോ അതോ താമസമുള്ളതാണോ നല്ലത്?'), ('V', 'V', 'അമ്മൂ, നിങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ച് 15 സെക്കൻഡിൽ ഇത് തീരുമാനിക്കാം.'), ('A', 'A', 'എങ്ങനെയാണ് അത് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'കായൽ ഭംഗി കണ്ട് മടങ്ങാനാണെങ്കിൽ ഡേ ക്രൂയിസും, രാത്രി താമസം വേണമെങ്കിൽ ഓവർനൈറ്റും.'), ('V', 'V', 'എസി വർക്ക് ചെയ്യുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും, അത് ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ എല്ലാവരോടും ചോദിച്ച് ഒരെണ്ണം ഉറപ്പിക്കാം.')],
 'സമയവും എസിയും\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്\u200cബോട്ട് യാത്രയിൽ ഡേ ക്രൂയിസ് വേണോ ഓവർനൈറ്റ് വേണോ? തീരുമാനിക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Day cruise or overnight in Alleppey houseboat? Keep these in mind to decide. Comment your doubts.',
 cap_mg='Alleppey houseboat yathrayil day cruise veno overnight veno? Theerumanikkaan ee karyangal sradhikku. Doubts comment cheyyu.')

duo('fmd164', 'non_swimmers', 'B', 'canal', 'നീന്തൽ അറിയില്ലെങ്കിൽ\nഡെക്കിൽ നിൽക്കുന്നത് സുരക്ഷിതമാണോ?', [('A', 'wide', 'സുനിലേ, എനിക്ക് നീന്തൽ അറിയില്ല, ഹൗസ്\u200cബോട്ട് ഡെക്കിൽ ഇരിക്കുന്നത് പേടിയാണ്.'), ('V', 'V', 'പ്രിയേ, പേടി വേണ്ട, നീന്തൽ അറിയാത്തവർ ഓപ്പൺ ഡെക്കിൽ എപ്പോഴും ലൈഫ് ജാക്കറ്റ് ധരിക്കണം.'), ('A', 'A', 'എല്ലാവരും ലൈഫ് ജാക്കറ്റ് ഇടണോ?'), ('V', 'wide', 'അതെ, സുരക്ഷയ്ക്കായി അത് നിർബന്ധമാണ്, പ്രത്യേകിച്ച് വെള്ളത്തിനടുത്ത് നിൽക്കുമ്പോൾ.'), ('V', 'V', 'ബോട്ടിൽ എല്ലാവർക്കും വേണ്ടത്ര ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ലൈഫ് ജാക്കറ്റ് ഉണ്ടെങ്കിൽ ധൈര്യമായിരിക്കാം.')],
 'ലൈഫ് ജാക്കറ്റ്\nഎപ്പോഴും ധരിക്കുക', topics.CTAS['family'][0], theme='crm',
 cap_ml='നീന്തൽ അറിയാത്തവർ ആലപ്പുഴ ഹൗസ്\u200cബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട സുരക്ഷാ കാര്യങ്ങൾ. നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='Safety tips for non-swimmers on an Alleppey houseboat trip. Share your experience.',
 cap_mg='Neenthal ariyathavar Alleppey houseboat yathrayil sradhikkenda safety karyangal. Ningalude anubhavam pankuvekku.')

