# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd157', 'birthday', 'B', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ ആഘോഷിക്കുമ്പോൾ\nകേക്ക് ആര് കൊണ്ടുവരും?', [('A', 'wide', 'ബൈജൂ, ബർത്ത്ഡേയ്ക്ക് വള്ളത്തിൽ കേക്ക് കട്ട് ചെയ്യണം. അവർ തന്നെ അത് റെഡിയാക്കി തരുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ ബോട്ട് ഓപ്പറേറ്ററും വ്യത്യസ്തമാണ്. ചിലർ എല്ലാം ഒരുക്കും, ചിലർക്ക് നമ്മൾ നൽകണം.'), ('A', 'A', 'അപ്പോൾ ഇത് മുൻകൂട്ടി ചോദിക്കണം അല്ലേ? വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഉറപ്പിക്കൂ.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങുന്നത് ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ സഹായിക്കും. അതാണ് ബുദ്ധി.')],
 'വിവരങ്ങൾ വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ബർത്ത്ഡേ ആഘോഷിക്കാൻ പ്ലാൻ ഉണ്ടോ? കേക്ക് ക്രമീകരിക്കുന്നതിനെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുക. ആഘോഷങ്ങൾ മനോഹരമാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങൾ ആഘോഷം പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Planning a birthday on an Alleppey houseboat? Ask the operator about cake arrangements in advance. Get all details in writing to avoid confusion. Have you planned a boat celebration before?',
 cap_mg='Alleppey houseboat-il birthday celebrate cheyyaan plan undo? Cake arrangement-ne kurichu munkootti chodikkuka. Ella karyangalum WhatsApp-il ezhuthi vaanguka. Ningal celebration plan cheythittundo?')

duo('ptd158', 'anniversary', 'B', 'sunset', 'സർപ്രൈസ് സൺസെറ്റ് പ്ലാൻ\nതെറ്റാതിരിക്കാൻ ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സൺസെറ്റ് സമയത്ത് ഒരു സർപ്രൈസ് വേണം. ബോട്ട് എവിടെയായിരിക്കും?'), ('V', 'V', 'രശ്മീ, ക്രൂയിസിംഗ് സമയം ഓരോ ബോട്ടിലും മാറും. കൃത്യമായി അവർ എവിടെയായിരിക്കുമെന്ന് ചോദിക്കണം.'), ('A', 'A', 'അപ്പോൾ സർപ്രൈസ് ടൈമിംഗ് അവർക്ക് മുൻപേ പറഞ്ഞു കൊടുക്കണോ? അതെ, അതാണ് നല്ലത്.'), ('V', 'wide', 'റൂട്ടും സമയവും നേരത്തെ പ്ലാൻ ചെയ്താൽ സൺസെറ്റ് സർപ്രൈസ് പാഴാകില്ല.')],
 'സമയവും റൂട്ടും\nനേരത്തെ ഉറപ്പാക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. സൺസെറ്റ് സമയത്തെ ക്രൂയിസിംഗ് റൂട്ട് മുൻകൂട്ടി ചോദിക്കുക. ഇത് നിങ്ങളുടെ സർപ്രൈസ് കൃത്യസമയത്ത് നടക്കാൻ സഹായിക്കും. ഇത് ആർക്കെങ്കിലും ഉപകാരപ്പെടുമോ?',
 cap_en='Important tips for planning an anniversary surprise on a houseboat. Check the sunset cruising route with the operator beforehand. This ensures your surprise happens at the perfect moment. Is this helpful?',
 cap_mg='Houseboat-il anniversary surprise plan cheyyumpol dhyanikkuka. Sunset samayathe route munkootti chodikkuka. Ith surprise perfect aakkan sahayikkum. Ithu aarkkenkilum upakarappadumo?')

duo('ptd159', 'proposal', 'B', 'jetty', 'ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യുമ്പോൾ\nഡെക്കറേഷൻ എങ്ങനെ ചെയ്യും?', [('A', 'wide', 'അജ്മലേ, പ്രൊപ്പോസ് ചെയ്യാൻ ബോട്ടിൽ ഡെക്കറേഷൻ വേണം. നമ്മൾ തന്നെ സാധനങ്ങൾ കൊണ്ടുവരണോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ഓപ്പറേറ്ററുടെയും രീതികൾ മാറും. അവർക്ക് ചെയ്തു തരാൻ പറ്റുമോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ഡെക്കറേഷൻ സാധനങ്ങൾ എന്തൊക്കെയാണെന്ന് വാട്സാപ്പിൽ ലിസ്റ്റ് ചോദിക്കൂ. അപ്പോൾ വ്യക്തത കിട്ടും.'), ('V', 'wide', 'സുരക്ഷയും സൗകര്യവും നോക്കി മാത്രം ഡെക്കറേഷൻ പ്ലാൻ ചെയ്യുക. അതാണ് പ്രധാനം.')],
 'ഡെക്കറേഷൻ ലിസ്റ്റ്\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിൽ ഒരു പ്രൊപ്പോസൽ പ്ലാൻ ചെയ്യുകയാണോ? ഡെക്കറേഷൻ കാര്യങ്ങൾ ബോട്ട് ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കുക. സുരക്ഷാ മാനദണ്ഡങ്ങൾ പാലിച്ച് മാത്രം പ്ലാൻ ചെയ്യുക. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a proposal in Alleppey? Ask the boat operator about decoration options and rules. Always prioritize safety while planning. Send this to a friend who is planning a surprise.',
 cap_mg='Alleppey-il oru proposal plan cheyyukayaano? Decoration karyangal boat operator-odu chodikkuka. Safety dhyanichu mathram plan cheyyuka. Ningalude suhruthinu ithu ayachu kodukkuka.')

duo('ptd160', 'reunion', 'B', 'canal', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര\nആളുകളുടെ എണ്ണം ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'സുനിലേ, പഴയ കൂട്ടുകാരെല്ലാവരും കൂടി ഒരു യാത്ര പോണം. എത്ര പേർക്ക് ബോട്ടിൽ കയറാം?'), ('V', 'V', 'പ്രിയേ, ഓരോ ബോട്ടിനും ബെഡ്റൂമുകളുടെ എണ്ണം അനുസരിച്ച് അതിഥികളുടെ പരിധി മാറും.'), ('A', 'A', 'അപ്പോൾ വലിയ ഗ്രൂപ്പ് ആണെങ്കിൽ പ്രത്യേക ബോട്ട് ചോദിക്കണം അല്ലേ? അതെ, അതാണ് നല്ലത്.'), ('V', 'wide', 'പരമാവധി എത്ര പേരെ ഉൾക്കൊള്ളുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കുക.')],
 'അതിഥികളുടെ എണ്ണം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുമായി ഒരു ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അതിഥികളുടെ എണ്ണം പ്രധാനമാണ്. ബെഡ്റൂമുകളുടെ എണ്ണവും കപ്പാസിറ്റിയും ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കുക. ഒത്തുകൂടൽ യാത്രകൾക്കായി ഇത് ശ്രദ്ധിക്കുമല്ലോ? നിങ്ങളുടെ ഗ്രൂപ്പിൽ എത്ര പേരുണ്ട്?',
 cap_en='Guest limits are crucial when planning a group reunion on a houseboat. Ask about the number of bedrooms and total capacity in advance. Keep this in mind for your next trip. How many people are in your group?',
 cap_mg='Friends-umayi houseboat yathra plan cheyyumpol guest limits pradhanamanu. Bedrooms-um capacity-um boat operator-odu chodikkuka. Group trip-ukalku ithu dhyanikkumallo? Ningalude group-il ethra perundu?')

duo('ptd161', 'baby_shower', 'A', 'veranda', 'ബോട്ടിൽ വളകാപ്പ് ചടങ്ങ്\nമുതിർന്നവർക്ക് കയറാൻ എളുപ്പമാണോ?', [('A', 'wide', 'ബാലാ, ബോട്ടിൽ വളകാപ്പ് നടത്തണം എന്നുണ്ട്. മുതിർന്നവർക്ക് കയറാൻ ബുദ്ധിമുട്ടുണ്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, ജെട്ടിയിൽ നിന്ന് ബോട്ടിലേക്ക് കയറുന്ന രീതി ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'അവർക്ക് എളുപ്പത്തിൽ കയറാൻ പറ്റുന്ന ബോട്ടാണോ എന്ന് ചോദിക്കണം. അതെ, അതാണ് പ്രധാനം.'), ('V', 'wide', 'സുരക്ഷയ്ക്കായി കുട്ടികളെയും മുതിർന്നവരെയും എപ്പോഴും ശ്രദ്ധിക്കണം. സന്തോഷകരമായ യാത്ര നേരുന്നു.')],
 'ബോർഡിംഗ് സൗകര്യം\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ ആഘോഷങ്ങൾ നടത്തുമ്പോൾ മുതിർന്നവരുടെ സുരക്ഷയ്ക്ക് മുൻഗണന നൽകുക. ബോർഡിംഗ് സൗകര്യങ്ങളെക്കുറിച്ച് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കുക. സുരക്ഷിതമായ ഒരു ആഘോഷം ഉറപ്പാക്കൂ. നിങ്ങളുടെ വീട്ടിലെ മുതിർന്നവർ യാത്രയ്ക്ക് വരുന്നുണ്ടോ?',
 cap_en='Prioritize elder safety during houseboat celebrations. Ask the operator about boarding facilities in advance. Ensure a safe and happy celebration for everyone. Are the elders in your family joining the trip?',
 cap_mg='Houseboat-il celebrations nadathumpol muthirnnavarude safety-ku munganana nalkuka. Boarding saukaryangale kurichu munkootti chodikkuka. Safe aaya celebration urappakku. Ningalude veettile muthirnnavar yathraykku varunnundo?')

duo('ptd162', 'anniversary', 'A', 'balcony', 'ആനിവേഴ്സറി യാത്ര പ്ലാൻ ചെയ്യുന്ന\nപ്രവാസിയായ സഹോദരന് ഇത് അയക്കൂ', [('A', 'wide', 'വിവേക്, നാട്ടിൽ വരുമ്പോൾ ആനിവേഴ്സറി ബോട്ടിൽ ആഘോഷിക്കണം. എന്താണ് ആദ്യം ചെയ്യേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, ആദ്യം ബോട്ട് ഓപ്പറേറ്ററെ കണ്ട് സമയം, റൂട്ട്, എസി എന്നിവ ചോദിക്കണം.'), ('A', 'A', 'വാട്സാപ്പിൽ ഇതെല്ലാം എഴുതി ചോദിച്ചാൽ നാട്ടിലെത്തുമ്പോൾ എളുപ്പമാകില്ലേ? തീർച്ചയായും.'), ('V', 'wide', 'അവധിക്ക് വരുമ്പോൾ ടെൻഷൻ ഇല്ലാതെ ആഘോഷിക്കാൻ ഇതാണ് നല്ല വഴി.')],
 'ഗൾഫിലുള്ള നിങ്ങളുടെ\nസഹോദരന് അയക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='നാട്ടിൽ വരുമ്പോൾ ആഘോഷങ്ങൾ പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾക്കായി ഈ ടിപ്സ്. ഹൗസ്ബോട്ട് വിവരങ്ങൾ നേരത്തെ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് നിങ്ങളുടെ സമയം ലാഭിക്കാൻ സഹായിക്കും. ഈ വീഡിയോ നിങ്ങളുടെ പ്രവാസിയായ സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Tips for NRIs planning celebrations back home. Get houseboat details over WhatsApp in advance to save time. This ensures a stress-free vacation. Send this video to your brother in the Gulf.',
 cap_mg='Naattil varumpol celebrations plan cheyyunna pravasikalkkayi ee tips. Houseboat vivarangal nerathe WhatsApp-il chodichu manassilakkuka. Ithu ningalude samayam labhikkan sahayikkum. Ee video ningalude pravasiyaya sahodharanu ayachu kodukku.')
