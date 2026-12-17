# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd275', 'anniversary', 'B', 'sunset', 'ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ \nഈ തെറ്റ് ചെയ്യരുത്', [('A', 'wide', 'ലിജോ, സൺസെറ്റ് സമയത്ത് ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'രശ്മീ, സമയം വളരെ പ്രധാനമാണ്, സൺസെറ്റ് പോയിന്റിൽ എത്തുന്ന സമയം കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'റൂട്ട് മാറിയാൽ സമയം മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോ ബോട്ടിന്റെയും ക്രൂയിസിംഗ് സമയം വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'ഭക്ഷണം, റൂട്ട്, സമയം എന്നിവയെല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുക.'), ('A', 'wide', 'അപ്പോ പിന്നെ പേടിക്കാനില്ലല്ലോ, ഞാൻ ഇപ്പോ തന്നെ ചോദിക്കാം.')],
 'സമയവും റൂട്ടും \nനേരത്തെ ചോദിക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ആനിവേഴ്സറി ആഘോഷിക്കുമ്പോൾ സമയം ശ്രദ്ധിക്കണം. സർപ്രൈസ് പ്ലാനുകൾ പാളിപ്പോകാതിരിക്കാൻ എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിക്കൂ.',
 cap_en="Don't ruin your anniversary surprise on a houseboat. Confirm the sunset timing and route via WhatsApp in advance.",
 cap_mg='Houseboat-il anniversary surprise plan cheyyunundo? Samayavum routum munkootti chodichu urappikkaan marakkalle.')

duo('ptd276', 'proposal', 'B', 'jetty', 'പ്രൊപ്പോസ് ചെയ്യാൻ ഹൗസ്ബോട്ട് ആണോ \nശിക്കാര ആണോ നല്ലത്?', [('A', 'wide', 'അജ്മലേ, അലപ്പുഴയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ ഹൗസ്ബോട്ട് ആണോ അതോ ശിക്കാര ആണോ നല്ലത്?'), ('V', 'V', 'ഫാത്തിമാ, അത് നിങ്ങളുടെ താല്പര്യം പോലെയാണ്, ശിക്കാര ചെറിയ കനാലുകളിലൂടെയും പോകും.'), ('A', 'A', 'രണ്ടിന്റെയും വ്യത്യാസം എങ്ങനെ അറിയാൻ പറ്റും?'), ('V', 'wide', 'ശിക്കാരയിൽ ഭക്ഷണം ഉണ്ടാകില്ല, എന്നാൽ ചെറിയ തോടുകളിലെ കാഴ്ചകൾ കാണാം.'), ('V', 'V', 'ഹൗസ്ബോട്ട് ആണെങ്കിൽ കൂടുതൽ സൗകര്യങ്ങൾ കിട്ടും, യാത്ര തുടങ്ങുന്ന സമയം ചോദിക്കണം.'), ('A', 'wide', 'അപ്പോ നമുക്ക് വേണ്ട സൗകര്യങ്ങൾ ചോദിച്ചു നോക്കി തീരുമാനിക്കാം.')],
 'സൗകര്യങ്ങൾ നോക്കി \nയാത്ര തിരഞ്ഞെടുക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ഉണ്ടോ? ഹൗസ്ബോട്ടും ശിക്കാരയും തമ്മിലുള്ള വ്യത്യാസങ്ങൾ അറിഞ്ഞു മാത്രം ബുക്ക് ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് അയക്കൂ.',
 cap_en='Planning a proposal in Alleppey? Understand the difference between a houseboat and shikara before deciding. Send a message for details.',
 cap_mg='Alleppey-il propose cheyyan plan undo? Houseboat-um shikara-yum thammilulla vyathyasam chodichu manassilaakku.')

duo('ptd277', 'reunion', 'A', 'canal', 'കൂട്ടുകാരുടെ ഒത്തുകൂടലിന് \nബോട്ടിൽ എത്ര പേർക്ക് കയറാം?', [('A', 'wide', 'സുനിലേ, ഞങ്ങൾ ഒരു പത്തു പന്ത്രണ്ടു കൂട്ടുകാരുണ്ട്, എല്ലാവർക്കും ഒരു ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിനും അനുവദനീയമായ ആളുകളുടെ എണ്ണം വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'അതെങ്ങനെ നമുക്ക് നേരത്തെ അറിയാൻ സാധിക്കും?'), ('V', 'wide', 'ബെഡ്റൂമുകളുടെ എണ്ണവും ഗസ്റ്റ് ലിമിറ്റും ഓപ്പറേറ്ററോട് നേരിട്ട് ചോദിക്കണം.'), ('V', 'V', 'കൂടാതെ ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ഉണ്ടെന്ന് ഉറപ്പുവരുത്തുകയും വേണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷ കൂടെ നോക്കി വേണം ആളെ തീരുമാനിക്കാൻ.')],
 'സുഹൃത്തിനോട് ഈ \nവിവരങ്ങൾ ചോദിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുമായി ഒരു ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ആളുകളുടെ എണ്ണവും സുരക്ഷാ ക്രമീകരണങ്ങളും ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. ഇത് നിങ്ങളുടെ ആ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a reunion trip? Always check the guest limit and life jacket availability for everyone. Send this to that friend who is planning the trip.',
 cap_mg='Friends-umayi houseboat yathra plan cheyyunundo? Guest limit-um life jacket-um chodichu urappikkaan ee video aa koottukaaranu ayachu kodukkoo.')
