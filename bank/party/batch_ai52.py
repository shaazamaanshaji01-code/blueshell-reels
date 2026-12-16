# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd227', 'proposal', 'B', 'jetty', 'പ്രൊപ്പോസ് ചെയ്യാൻ സിക്കാര മതിയോ?', [('A', 'wide', 'അജ്മലേ, പ്രൊപ്പോസ് ചെയ്യാൻ ഹൗസ്ബോട്ട് തന്നെ വേണോ അതോ സിക്കാര മതിയോ?'), ('V', 'V', 'ഫാത്തിമാ, കുറഞ്ഞ സമയത്തേക്ക് മാത്രമാണെങ്കിൽ സിക്കാര ബോട്ട് നല്ലൊരു ഓപ്ഷൻ ആണ്.'), ('A', 'A', 'അതിൽ ഡെക്കറേഷൻ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'സിക്കാരയിൽ സൗകര്യങ്ങൾ കുറവാണ്, എങ്കിലും ചെറിയ കാര്യങ്ങൾ ചെയ്യാൻ പറ്റും.'), ('V', 'V', 'എന്ത് വേണമെങ്കിലും ബോട്ട് ഉടമയോട് ചോദിച്ചു മാത്രം തീരുമാനിക്കുക.'), ('A', 'wide', 'സിമ്പിൾ ആയി ചെയ്യാൻ അതാകും നല്ലത്.')],
 'ലളിതമായ ആഘോഷത്തിന്\nസിക്കാരയും നല്ലതാണ്', topics.CTAS['party'][0], theme='new',
 cap_ml='ആലപ്പുഴയിലെ സിക്കാര ബോട്ടിൽ ലളിതമായ ആഘോഷങ്ങൾ പ്ലാൻ ചെയ്യാം. കൂടുതൽ വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങൾ സിക്കാരയിൽ പോയിട്ടുണ്ടോ?',
 cap_en='Shikara boats in Alleppey are great for simple celebrations. Always talk to the owner about your specific needs. Have you tried a Shikara trip?',
 cap_mg='Alleppey-ile Shikara boat-il simple celebrations plan cheyyam. Kooduthal karyangal chodikkanam. Ningal shikara-yil poyittundo?')

duo('ptd228', 'baby_shower', 'A', 'veranda', 'വളകാപ്പ് ചടങ്ങ്. ആളുകൾ കൂടിയാൽ?', [('A', 'wide', 'ബാലാ, ഹൗസ്ബോട്ടിൽ വളകാപ്പ് നടത്തുമ്പോൾ കൂടുതൽ ആളുകൾ വന്നാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിനും ഒരു ഗസ്റ്റ് ലിമിറ്റ് ഉണ്ട്. അത് ഒരിക്കലും മറികടക്കരുത്.'), ('A', 'A', 'സുരക്ഷാ കാര്യങ്ങൾ ശ്രദ്ധിക്കണ്ടേ?'), ('V', 'wide', 'തീർച്ചയായും, കുട്ടികളും മുതിർന്നവരും ഉള്ളപ്പോൾ കൂടുതൽ ശ്രദ്ധ വേണം.'), ('V', 'V', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം, കുട്ടികളെ തനിയെ വിടരുത്.'), ('A', 'wide', 'സുരക്ഷയാണ് ഏറ്റവും പ്രധാനം.')],
 'ഗസ്റ്റ് ലിമിറ്റും സുരക്ഷയും\nആദ്യമേ നോക്കണം', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബോട്ടിൽ വളകാപ്പ് ചടങ്ങ് നടത്തുമ്പോൾ ആളുകളുടെ എണ്ണം ശ്രദ്ധിക്കുക. ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും ഉണ്ടെന്ന് ഉറപ്പാക്കണം. ഈ വിവരം ഉപകാരപ്പെട്ടോ?',
 cap_en='When planning a baby shower on a boat, never exceed the guest limit. Ensure life jackets are available for everyone. Was this helpful?',
 cap_mg='Boat-il valakappu nadathumpol guest limit shradhikkanam. Life jacket ellavarkkum undennu urappakkanam. Ee vivaram upakarappetto?')

duo('ptd229', 'reunion', 'A', 'canal', 'കൂട്ടുകാരുടെ റീയൂണിയൻ. ഏതാണ് നല്ലത്?', [('A', 'wide', 'സുനിലേ, പഴയ കൂട്ടുകാർ ഒത്തുകൂടാൻ ഡേ ക്രൂയിസ് ആണോ അതോ സ്റ്റേ ആണോ നല്ലത്?'), ('V', 'V', 'പ്രിയേ, നിങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ച് വേണം ഇത് തീരുമാനിക്കാൻ.'), ('A', 'A', 'മെനുവിൽ മാറ്റങ്ങൾ വരുത്താൻ പറ്റുമോ?'), ('V', 'wide', 'ഭക്ഷണത്തിന്റെ കാര്യവും ബോട്ട് ഓടിക്കുന്ന സമയവും നേരത്തെ ചോദിക്കണം.'), ('V', 'V', 'വാട്സാപ്പിൽ മെനുവും മറ്റ് സൗകര്യങ്ങളും ചോദിച്ചു വാങ്ങി കൺഫേം ചെയ്യുക.'), ('A', 'wide', 'എല്ലാവരോടും ചോദിച്ചിട്ട് ഞാൻ മെസ്സേജ് അയക്കാം.')],
 'ഗ്രൂപ്പ് യാത്രകൾക്ക്\nനേരത്തെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുടെ ഒത്തുകൂടൽ ആലപ്പുഴയിൽ പ്ലാൻ ചെയ്യുമ്പോൾ ഡേ ക്രൂയിസ് ആണോ രാത്രി താമസം ആണോ വേണ്ടതെന്ന് ആദ്യം തീരുമാനിക്കൂ. നിങ്ങളുടെ ടീം റെഡിയാണോ?',
 cap_en='Decide between a day cruise or overnight stay for your reunion in Alleppey. Confirm the menu and hours on WhatsApp. Is your squad ready?',
 cap_mg='Friends reunion Alleppey-il plan cheyyumpol Day cruise aano overnight stay aano vendathennu aadyam theerumanikkanam. Ningal ready aano?')

duo('ptd230', 'anniversary', 'B', 'houseboat', 'ആനിവേഴ്സറി യാത്ര. അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ബൈജൂ, ആനിവേഴ്സറി ആഘോഷിക്കാൻ ബോട്ടിൽ എന്തൊക്കെ സർപ്രൈസ് കിട്ടും?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ഓരോ ഓപ്പറേറ്ററെയും ആശ്രയിച്ചിരിക്കും, ഫിക്സഡ് ആയി ഒന്നുമില്ല.'), ('A', 'A', 'നമുക്ക് സ്വന്തമായി എന്തെങ്കിലും ചെയ്യാമോ?'), ('V', 'wide', 'ചെയ്യാം, പക്ഷെ ബോട്ടിലെ സുരക്ഷാ നിയമങ്ങൾ പാലിക്കണം എന്ന് മാത്രം.'), ('V', 'V', 'കേക്ക്, പൂക്കൾ എന്നിവ അവർ ഒരുക്കി തരുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'ഇത് പ്ലാൻ ചെയ്യുന്ന എന്റെ സുഹൃത്തിന് ഈ വീഡിയോ അയക്കാം.')],
 'ഇത് പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുമല്ലോ. ഇത് നിങ്ങളുടെ പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important tips for those planning an anniversary boat trip. Send this to a friend who is planning one.',
 cap_mg='Anniversary yathra plan cheyyunnavar ee karyangal shradhikkanam. Ith ningalude friend-inu ayachu kodukkoo.')

duo('ptt231', 'birthday', 'B', 'jetty', '3 കാര്യം: ബോട്ടിൽ ആഘോഷിക്കുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, ബോട്ടിൽ ഒരു ആഘോഷം പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, ഒന്ന്, ഗസ്റ്റുകളുടെ എണ്ണം ബോട്ട് ലിമിറ്റിൽ കൂടുതൽ ആകരുത്.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഡെക്കറേഷനും മറ്റും അനുവദിക്കുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'മൂന്ന്, ചെറിയ കുട്ടികൾ ഉണ്ടെങ്കിൽ അവരുടെ സുരക്ഷയിൽ അതീവ ശ്രദ്ധ വേണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഞാൻ കൃത്യമായി നോക്കാം.')],
 'ആഘോഷങ്ങൾ സുരക്ഷിതമായി\nനേരത്തെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['party'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ ആഘോഷങ്ങൾ നടത്തുമ്പോൾ ഈ 3 കാര്യങ്ങൾ മറക്കരുത്. സുരക്ഷയാണ് പ്രധാനം. നിങ്ങൾ ആഘോഷിക്കാൻ റെഡിയാണോ?',
 cap_en="Don't forget these 3 things when planning a celebration on an Alleppey houseboat. Safety first. Are you ready to celebrate?",
 cap_mg='Alleppey houseboat-il celebrations nadathumpol ee 3 karyangal marakkuruthu. Safety aanu pradhanam. Ningal ready aano?')

