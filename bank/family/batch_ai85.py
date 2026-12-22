# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd345', 'non_swimmers', 'B', 'houseboat', 'നീന്തൽ അറിയില്ലെങ്കിൽ ഡെക്കിൽ\nഎപ്പോഴും ലൈഫ് ജാക്കറ്റ് വേണോ?', [('A', 'wide', 'ബൈജൂ, ആലപ്പുഴ ബോട്ടിൽ നീന്തൽ അറിയാത്തവർക്ക് യാത്ര സുരക്ഷിതമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും, പുറത്തെ ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് നിർബന്ധമായും ധരിക്കണം.'), ('A', 'A', 'കുട്ടികൾക്കും ഇത് നിർബന്ധമാണോ?'), ('V', 'wide', 'അതെ, കുട്ടികൾക്ക് ചേരുന്ന ചെറിയ സൈസ് ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'നീന്തൽ അറിയാത്തവർ തുറസ്സായ സ്ഥലങ്ങളിൽ ജാക്കറ്റ് ഇടുന്നത് തന്നെയാണ് സുരക്ഷിതം.'), ('A', 'wide', 'ജാക്കറ്റ് ഉണ്ടെങ്കിൽ പേടിയില്ലാതെ കാഴ്ചകൾ കാണാമല്ലോ.')],
 'ലൈഫ് ജാക്കറ്റ്\nനിർബന്ധമായും ധരിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='നീന്തൽ അറിയാത്തവർക്ക് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ പേടി വേണ്ട. ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ ബോട്ടിൽ ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് ചോദിച്ചോ?',
 cap_en="Non-swimmers don't need to fear an Alleppey houseboat trip. Always wear a life jacket on the deck. Have you asked if your boat provides them?",
 cap_mg='Neenthal ariyathavar Alleppey boat-il pedikkenda. Deck-il nilkkumpol life jacket dharikkuka. Ningal life jacket-ne kurichu chodichittundo?')

duo('fmd346', 'joint_family', 'A', 'home', 'ഗൾഫിൽ നിന്ന് ലീവിന് വരുമ്പോൾ\nഫാമിലിക്ക് ഏത് ദിവസമാണ് ബെസ്റ്റ്?', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്ന് നാട്ടിൽ വരുമ്പോൾ കുടുംബവുമായി പോകാൻ നല്ല ദിവസം ഏതാണ്?'), ('V', 'V', 'സ്നേഹേ, തിരക്ക് കുറഞ്ഞ പ്രവൃത്തിദിവസങ്ങൾ നോക്കി വരുന്നത് സമാധാനമായിരിക്കും.'), ('A', 'A', 'അപ്പോൾ എല്ലാ കാര്യങ്ങളും കൃത്യമായി കിട്ടുമോ?'), ('V', 'wide', 'ബോട്ട് ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ ഓരോ ദിവസവും മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് സമയം കൃത്യമായി വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'ശരിയാണ്, ലീവ് സമയത്ത് തിരക്കില്ലാതെ യാത്ര ചെയ്യാമല്ലോ.')],
 'തിരക്കില്ലാത്ത ദിവസങ്ങൾ\nതിരഞ്ഞെടുക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് ലീവിന് വരുമ്പോൾ ആലപ്പുഴ ഫാമിലി ട്രിപ്പിന് ഏത് ദിവസം തിരഞ്ഞെടുക്കണം? തിരക്ക് കുറഞ്ഞ ദിവസങ്ങൾ യാത്ര സുഖകരമാക്കും. നിങ്ങളുടെ യാത്ര ഏത് ദിവസമാണ്?',
 cap_en='Planning an Alleppey family trip during your vacation from the Gulf? Choose weekdays to avoid the rush. What day are you planning to visit?',
 cap_mg='Gulf-il ninnu leave-nu varumpol family-ye kondupokan ethu divasam nallath? Thirakku kuranja divasangal thiraniedukkuka. Ningal eppol aanu varunnath?')

duo('fmd348', 'kids_small', 'A', 'houseboat', 'കുട്ടികളുമായി പോകുമ്പോൾ അപ്പർ\nഡെക്കിൽ ഈ കാര്യം ശ്രദ്ധിക്കണേ!', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് ഹൗസ്ബോട്ടിന്റെ മുകൾ ഭാഗത്ത് കളിക്കാൻ വിടാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, എപ്പോഴും മുതിർന്നവരുടെ ശ്രദ്ധ വേണം, വശങ്ങളിൽ കമ്പികൾ ഉണ്ടെങ്കിലും സൂക്ഷിക്കണം.'), ('A', 'A', 'മുകളിൽ എപ്പോഴും ആരെങ്കിലും കൂടെ വേണോ?'), ('V', 'wide', 'അതെ, കുട്ടികൾ തനിയെ അപ്പർ ഡെക്കിൽ പോകുന്നത് ഒഴിവാക്കുന്നതാണ് നല്ലത്.'), ('V', 'V', 'ലൈഫ് ജാക്കറ്റ് ഇടുന്നതും കുട്ടികളെ എപ്പോഴും നിരീക്ഷിക്കുന്നതും സുരക്ഷിതമാണ്.'), ('A', 'wide', 'ശരിയാണ്, കുട്ടികളുടെ കാര്യത്തിൽ കൂടുതൽ ശ്രദ്ധ വേണം.')],
 'കുട്ടികളെ എപ്പോഴും\nശ്രദ്ധിക്കണേ', topics.CTAS['family'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിന്റെ അപ്പർ ഡെക്കിൽ കുട്ടികളെ വിടുമ്പോൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. സുരക്ഷയ്ക്കായി കുട്ടികളെ എപ്പോഴും നിരീക്ഷിക്കണം. ഈ വിവരം ഫാമിലിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Be careful with kids on the upper deck of an Alleppey houseboat. Constant supervision is necessary for safety. Send this to someone planning a family trip.',
 cap_mg='Alleppey houseboat upper deck-il kuttikale vidumpol ee karyangal dhyanikku. Supervision eppozhum venam. Ithu ninnude family-kku ayachu kodukkoo.')
