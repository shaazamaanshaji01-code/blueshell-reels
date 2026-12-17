# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd307', 'big_gang', 'A', 'jetty', 'ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാം?\nബുക്കിംഗിന് മുൻപ് അറിയാൻ', [('A', 'wide', 'അജ്മലേ, ഞങ്ങളുടെ വലിയൊരു ഗ്രൂപ്പാണ്. എല്ലാവർക്കും കൂടി ഒരു ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിനും അനുവദിച്ചിട്ടുള്ള ആളുകളുടെ എണ്ണം വ്യത്യാസമായിരിക്കും.'), ('A', 'A', 'അപ്പൊ എല്ലാവർക്കും കൂടി ഒരൊറ്റ ബോട്ട് കിട്ടാൻ സാധ്യതയില്ലേ?'), ('V', 'wide', 'ബോട്ടിന്റെ വലിപ്പവും ബെഡ്റൂമുകളുടെ എണ്ണവും അനുസരിച്ചാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'ചിലപ്പോൾ രണ്ട് ബോട്ടുകൾ വേണ്ടി വരും. അതുകൊണ്ട് ഗസ്റ്റ് ലിമിറ്റ് കൃത്യമായി ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എണ്ണം മാറുന്നത് അനുസരിച്ച് ബോട്ട് മാറ്റേണ്ടി വരുമല്ലോ.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nനേരത്തെ ചോദിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്നത് ബോട്ടിന്റെ വലിപ്പത്തിന് അനുസരിച്ചിരിക്കും. വലിയ ഗ്രൂപ്പ് ആണെങ്കിൽ ഇത് നേരത്തെ ചോദിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en="How many people can fit in one houseboat? It depends on the boat's size and guest limit. Always confirm this before booking your group trip.",
 cap_mg='Oru boat-il ethra per kairum ennathu boat size anusarichu maarum. Group trip plan cheyyumpol ithu nerathey chodhikkuka. സംശയങ്ങൾ ചോദിക്കൂ.')

duo('grd308', 'office_friends', 'A', 'office', 'യാത്രയ്ക്കിടയിൽ ആളെണ്ണം മാറിയാൽ?\nഗ്രൂപ്പ് ബുക്കിംഗിലെ മാറ്റങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ട്രിപ്പിന് പത്ത് പേർക്കാണ് ബുക്ക് ചെയ്തത്. ഇപ്പോൾ രണ്ട് പേർ കൂടി വരുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, ആളെണ്ണം മാറുമ്പോൾ അത് ഉടനെ തന്നെ ബോട്ട് ഓപ്പറേറ്ററെ അറിയിക്കണം.'), ('A', 'A', 'അതുകൊണ്ട് എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'ബോട്ടിന്റെ കപ്പാസിറ്റി കഴിഞ്ഞാൽ പിന്നെ ആളുകളെ കയറ്റാൻ നിയമപരമായി കഴിയില്ല.'), ('V', 'V', 'അവസാന നിമിഷം പറയുന്നതിനേക്കാൾ നല്ലത് മാറ്റങ്ങൾ അപ്പോൾ തന്നെ വാട്സാപ്പിൽ അറിയിക്കുന്നതാണ്.'), ('A', 'wide', 'അത് ശരിയാണ്, ലിമിറ്റ് കഴിഞ്ഞാൽ പുതിയ ബോട്ട് നോക്കേണ്ടി വരുമല്ലോ.')],
 'ആളെണ്ണത്തിലെ മാറ്റം\nനേരത്തെ അറിയിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് യാത്രയിൽ അവസാന നിമിഷം ആളുകൾ കൂടിയാൽ അത് ബോട്ട് ബുക്കിംഗിനെ ബാധിക്കാം. മാറ്റങ്ങൾ കൃത്യമായി അറിയിക്കേണ്ടത് പ്രധാനമാണ്. നിങ്ങളുടെ ചോദ്യങ്ങൾ ചോദിക്കൂ.',
 cap_en='Changes in group size can affect your houseboat booking. Always inform the operator immediately to avoid last-minute issues. Ask us your doubts.',
 cap_mg='Group trip-il aalukal koodiyal athu boat booking-ne badhikkum. Maattangal appol thanne ariyikkuka. Any doubts? Ask us.')

duo('grd309', 'girls_trip', 'A', 'balcony', 'ഗേൾസ് ട്രിപ്പിന് പോകുമ്പോൾ\nഇതൊന്ന് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'വിവേക്, ഞങ്ങൾ പെൺകുട്ടികൾ മാത്രമാണ് ആലപ്പുഴയ്ക്ക് വരുന്നത്. എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, നിങ്ങൾ പോകുന്ന ബോട്ടിന്റെ ബെഡ്റൂം സൗകര്യങ്ങളും എസിയും കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'എസി സമയം എങ്ങനെയാണ് അറിയാൻ പറ്റുക?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും എസി വർക്ക് ചെയ്യുന്ന സമയം വ്യത്യസ്തമായിരിക്കും. അത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ഭക്ഷണത്തിന്റെ കാര്യവും മെനുവും നേരത്തെ എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാം കൃത്യമായി നേരത്തെ തന്നെ ചോദിച്ചു വെക്കാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='പെൺകുട്ടികൾ മാത്രമുള്ള ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. എസി സമയം, മെനു എന്നിവ മുൻകൂട്ടി ചോദിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning an all-girls trip to Alleppey? Make sure to confirm AC timings and the food menu on WhatsApp before you reach. DM for more info.',
 cap_mg='Girls trip plan cheyyumpol AC timing, menu okke WhatsApp-il chodhichu urappikkanam. Kooduthal ariyan comment cheyyu.')

duo('grd310', 'bachelor_trip', 'A', 'railway', 'ഈ വീഡിയോ നിന്റെ\nട്രിപ്പ് ഗാംഗിന് അയച്ചുകൊടുക്കൂ', [('A', 'wide', 'ദിനേശേ, നമ്മുടെ ഫ്രണ്ട്സ് എല്ലാവരും കൂടി ആലപ്പുഴയ്ക്ക് പോകുന്നുണ്ട്. റൂമുകൾ എങ്ങനെ സെറ്റ് ചെയ്യും?'), ('V', 'V', 'ഷീബേ, ഒരു ബോട്ടിൽ എത്ര ബെഡ്റൂം ഉണ്ടെന്നും എത്ര പേർക്ക് കിടക്കാമെന്നും ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'എല്ലാവർക്കും കൂടി ഒരു റൂമിൽ നിൽക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ഇല്ല, ഓരോ റൂമിലും കൃത്യമായ എണ്ണം ആളുകളെ മാത്രമേ അനുവദിക്കൂ.'), ('V', 'V', 'കൂടുതൽ ആളുകൾ ഉണ്ടെങ്കിൽ എക്സ്ട്രാ ബെഡ് കിട്ടുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'ഇത് ഇപ്പോഴേ നമ്മുടെ ഗ്രൂപ്പിൽ അയക്കാം, എല്ലാവരും കൂടി തീരുമാനിക്കട്ടെ.')],
 'നിന്റെ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന നിന്റെ കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. റൂമുകളുടെ എണ്ണവും സൗകര്യങ്ങളും നേരത്തെ ചോദിക്കണം. ഇത് അവർക്ക് ഉപകാരപ്പെടും.',
 cap_en="Send this to your friends who are planning an Alleppey trip! Don't forget to confirm the number of bedrooms and extra beds beforehand. Send this to them.",
 cap_mg='Alleppey trip plan cheyyunna koottukarukku ithu ayachu kodukkoo. Room details nerathey chodhikkuka. Ithu avarkku ayachu kodukkoo.')
