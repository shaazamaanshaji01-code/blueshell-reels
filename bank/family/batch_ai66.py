# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd279', 'kids_small', 'A', 'veranda', 'കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര\nപേടിയില്ലാതെ എങ്ങനെ ചെയ്യാം?', [('A', 'wide', 'ബാലാ, കുട്ടികളുമായി ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പോകാൻ പേടിയുണ്ട്. സേഫ് ആണോ?'), ('V', 'V', 'ശാന്തേ, തീർച്ചയായും! കുട്ടികൾക്ക് ചേരുന്ന സൈസ് ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിലുണ്ടെന്ന് ഉറപ്പാക്കിയാൽ മതി.'), ('A', 'A', 'അതൊക്കെ എല്ലാ ബോട്ടിലും കാണുമോ?'), ('V', 'wide', 'ചിലപ്പോൾ വ്യത്യാസം വരാം. അതുകൊണ്ട് ബുക്കിംഗിന് മുൻപ് വാട്സാപ്പിൽ കുട്ടികളുടെ എണ്ണം പറഞ്ഞ് അത് കൺഫേം ചെയ്യണം.'), ('V', 'V', 'ബോട്ടിൽ കുട്ടികൾ ഡെക്കിലും അരികിലും നിൽക്കുമ്പോൾ മുതിർന്നവർ എപ്പോഴും കൂടെയുണ്ടാകണം.'), ('A', 'wide', 'ശരിയാണ്, ലൈഫ് ജാക്കറ്റിന്റെ കാര്യം ഞാൻ ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'കുട്ടികളുടെ ലൈഫ് ജാക്കറ്റ്\nനേരത്തെ ചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര കുട്ടികളുമായി പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ലൈഫ് ജാക്കറ്റുകളുടെ ലഭ്യത മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങളുടെ അടുത്ത യാത്രയ്ക്ക് ഇത് ഉപകരിക്കുമോ?',
 cap_en='Planning an Alleppey houseboat trip with kids? Ensure safety by confirming child-sized life jackets in advance via WhatsApp. Is safety your priority for the next trip?',
 cap_mg='Kuttikalumayi Alleppey houseboat yathra plan cheyyunno? Life jacket undennu munnukootty chodichu urappakkuka. Ee tip upakarappedumo?')

duo('fmd283', 'first_family_trip', 'B', 'balcony', 'ഡേ ക്രൂയിസ് മതിയോ അതോ\nരാത്രി താമസിക്കണോ? 15 സെക്കൻഡിൽ അറിയാം', [('A', 'wide', 'വിവേക്, ആദ്യമായി ആലപ്പുഴയിൽ പോവുകയാണ്. ഫാമിലിക്ക് ഡേ ക്രൂയിസ് ആണോ അതോ സ്റ്റേ ആണോ നല്ലത്?'), ('V', 'V', 'അമ്മൂ, കുറഞ്ഞ സമയം കൊണ്ട് കായൽ കാണണമെങ്കിൽ ഡേ ക്രൂയിസ് മതിയാകും.'), ('A', 'A', 'രാത്രി താമസിച്ചാൽ എന്താണ് ഗുണം?'), ('V', 'wide', 'കായലിലെ രാത്രിയും പുലർച്ചെയുള്ള ഭംഗിയും ആസ്വദിക്കണമെങ്കിൽ രാത്രി താമസം തന്നെ വേണം.'), ('V', 'V', 'എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യാസമുണ്ടാകും, അത് നേരത്തെ ചോദിക്കണം.'), ('A', 'wide', 'സമയം നോക്കി ഞാനൊന്ന് ആലോചിക്കട്ടെ.')],
 'നിങ്ങളുടെ സമയം അനുസരിച്ച്\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ ആദ്യമായി പോകുന്നവർക്ക് ഡേ ക്രൂയിസ് വേണോ രാത്രി താമസം വേണോ എന്ന കൺഫ്യൂഷൻ ഉണ്ടോ? നിങ്ങളുടെ താല്പര്യം അനുസരിച്ച് തിരഞ്ഞെടുക്കാം. ഏതാണ് നിങ്ങൾക്ക് കൂടുതൽ ഇഷ്ടം?',
 cap_en='Confused between a day cruise and overnight stay in Alleppey? Choose based on your time and preference. Which experience do you prefer for a family trip?',
 cap_mg='Alleppey-il day cruise aano overnight stay aano nallathu? Ningalude samayam anusarichu thiranjedukkuka. Ethaanu ningalkku ishtam?')
