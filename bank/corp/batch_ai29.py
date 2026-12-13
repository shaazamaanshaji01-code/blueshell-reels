# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd126', 'client_hosting', 'B', 'hotellobby', 'ക്ലയന്റിനെ ഹൗസ്ബോട്ടിൽ എത്തിക്കാൻ\nബോർഡിംഗ് പോയിന്റ് അറിയാമോ?', [('A', 'wide', 'ജെയ്സൺ, ക്ലയന്റ് വരുന്ന ദിവസം ഏത് ബോർഡിംഗ് പോയിന്റിൽ എത്തണം?'), ('V', 'V', 'നീതൂ, ഓരോ ബോട്ടിനും ഓരോ സ്ഥലമായിരിക്കും, അത് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'കൃത്യമായ ലൊക്കേഷൻ വാട്സാപ്പിൽ വാങ്ങി ക്ലയന്റിന് അയച്ചു കൊടുക്കാം.'), ('V', 'wide', 'റിപ്പോർട്ടിംഗ് സമയം തെറ്റാതെ നോക്കുന്നത് വലിയ ഗുണം ചെയ്യും.')],
 'ബോർഡിംഗ് പോയിന്റ്\nനേരത്തെ ചോദിക്കണം', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ ബോർഡിംഗ് പോയിന്റ് തെറ്റാതിരിക്കാൻ പ്രത്യേകം ശ്രദ്ധിക്കുക. ഓരോ ബോട്ടിനും വ്യത്യാസമുണ്ടാകും. എന്താണ് നിങ്ങളുടെ അനുഭവം?',
 cap_en="Don't get lost while hosting a client! Always confirm the exact boarding point in Alleppey as it varies for each houseboat. What's your experience?",
 cap_mg='Client-oppamulla yathrayil boarding point thettathirikkan prathyekam sradhikku. Oro boatinu vyathyasammundakum. Enthannu ningalude anubhavam?')

duo('cpd127', 'offsite_day', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിൽ മീറ്റിംഗ് സെഷനുകൾ\nനടത്താൻ പറ്റുമോ?', [('A', 'wide', 'ബൈജൂ, ടീമിന് വേണ്ടി ചെറിയൊരു പ്രസന്റേഷൻ ബോട്ടിൽ വെച്ച് നടത്താൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ചില ബോട്ടുകളിൽ ഇതിന് സൗകര്യം ഉണ്ടാകും, മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'സെഷൻ ഉണ്ടെങ്കിൽ അത് എത്ര സമയം എടുക്കുമെന്ന് അറിയിക്കുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'ആവശ്യമായ സൗകര്യങ്ങൾ ഉണ്ടെന്ന് ഉറപ്പാക്കി യാത്ര പ്ലാൻ ചെയ്യാം.')],
 'സെഷൻ സൗകര്യങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയ്ക്കിടയിൽ മീറ്റിംഗുകൾ പ്ലാൻ ചെയ്യുന്നുണ്ടെങ്കിൽ ആവശ്യമായ സൗകര്യങ്ങൾ ഉണ്ടെന്ന് മുൻകൂട്ടി ഉറപ്പാക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a meeting session during your houseboat cruise? Check for necessary facilities before you book. Comment CORPORATE for more info.',
 cap_mg='Houseboat yathraykkidayil meetings plan cheyyunnundengil avashyamaya soukaryangal undennu munkootti urappakkuka. Kooduthal vivarangalkku comment cheyyu.')

duo('cpd128', 'award_trip', 'A', 'veranda', 'അവാർഡ് വിന്നേഴ്സിനുള്ള യാത്രയിൽ\nഭക്ഷണം എങ്ങനെയായിരിക്കും?', [('A', 'wide', 'ബാലാ, വിന്നേഴ്സിന് നൽകുന്ന യാത്രയിൽ ഭക്ഷണ കാര്യത്തിൽ മാറ്റങ്ങൾ വരുത്താമോ?'), ('V', 'V', 'ശാന്തേ, മെനു ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും, മുൻകൂട്ടി സംസാരിക്കണം.'), ('A', 'A', 'വെജിറ്റേറിയൻ വേണോ അതോ സ്പെഷ്യൽ വേണോ എന്ന് നേരത്തെ അറിയിക്കാം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി കൺഫേം ചെയ്യുക.')],
 'ഭക്ഷണ വിവരങ്ങൾ\nനേരത്തെ അറിയിക്കാം', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ഭക്ഷണ മെനു നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക. ടീമിന്റെ താൽപ്പര്യങ്ങൾ അറിയിക്കുന്നത് യാത്ര മെച്ചപ്പെടുത്തും. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en="When planning an award trip, discuss the food menu in advance. Communicating your team's preferences ensures a great experience. Any questions?",
 cap_mg='Award trippukal plan cheyyumpol bhakshana menu nerathe chodhichu manassilakkuka. Teaminte thalparyangal ariyikkunnath yathra mechappeduthum. Doubt undo?')

duo('cpt129', 'offsite_day', 'B', 'jetty', '3 കാര്യം: ടീം ഔട്ടിംഗ്\nപ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, നമ്മുടെ അടുത്ത ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, ആദ്യം ആളുകളുടെ എണ്ണവും ഡേ ക്രൂയിസ് വേണോ എന്നും തീരുമാനിക്കുക.'), ('A', 'A', 'സിംഗിൾ കോൺടാക്റ്റ് ആയി ഒരാളെ മാത്രം വെക്കുന്നത് ആശയക്കുഴപ്പം ഒഴിവാക്കും.'), ('V', 'wide', 'ബോർഡിംഗ് പോയിന്റും ഭക്ഷണ ക്രമീകരണവും എഴുതി വാങ്ങി ഉറപ്പിക്കാം.')],
 'ടീം യാത്രകൾ\nകൃത്യമായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ അടുത്ത ഓഫീസ് ടീം ഔട്ടിംഗ് ആലപ്പുഴയിൽ പ്ലാൻ ചെയ്യുകയാണോ? ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര സുഗമമാക്കാം. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Planning your next office team outing in Alleppey? Keep these 3 tips in mind for a smooth experience. Share your thoughts below.',
 cap_mg='Ningalude adutha office team outing Alleppey-il plan cheyyukayano? Ee 3 karyangal sradhichal yathra sughamamakkam. Ningalude abhiprayam parayoo.')

