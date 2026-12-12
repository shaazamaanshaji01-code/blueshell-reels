# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd090', 'special_diet', 'A', 'houseboat', 'ഭക്ഷണ അലർജിയുള്ളവർ\nബോട്ടിൽ കഷ്ടപ്പെടുമോ?', [('A', 'wide', 'ബൈജൂ, എനിക്ക് ഭക്ഷണത്തിൽ അലർജിയുണ്ട്, ബോട്ടിൽ ഭക്ഷണം പ്രശ്നമാകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, നിങ്ങൾക്ക് അലർജിയുള്ള കാര്യങ്ങൾ മുൻകൂട്ടി പറയാൻ കഴിഞ്ഞില്ലേ?'), ('A', 'A', 'മെനുവിനെക്കുറിച്ച് ബോട്ട് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'വാട്ട്സ്ആപ്പിൽ മെനു വിവരങ്ങൾ എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്.')],
 'മെനു മുൻകൂട്ടി ചോദിച്ച്\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ യാത്ര ചെയ്യുമ്പോൾ ഭക്ഷണ അലർജിയുള്ളവർ പ്രത്യേക ശ്രദ്ധ നൽകണം. അലർജിയുള്ള വിഭവങ്ങൾ ഒഴിവാക്കാൻ മുൻകൂട്ടി സംസാരിക്കേണ്ടതാണ്. നിങ്ങൾക്ക് ആവശ്യമുള്ള കാര്യങ്ങൾ വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കാറുണ്ടോ?',
 cap_en='If you have food allergies, plan your houseboat meals in advance. Always confirm special diet options with the operator via WhatsApp. Do you double-check your menu options beforehand?',
 cap_mg='Houseboat-il yathra cheyyumbozh bhakshana allergy ullavar prathyekam sradhikkanam. Menu visadhamsangal WhatsApp-il ezhuthi vangaraundo?')

duo('fdd091', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ എല്ലാ ബോട്ടിലും\nനിർബന്ധമാണോ?', [('A', 'wide', 'അജ്മലേ, കരിമീൻ എല്ലാ ബോട്ടിലെ മെനുവിലും നിർബന്ധമായി ഉണ്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഇല്ല, മെനു ബോട്ടുകൾക്കും ദിവസങ്ങൾക്കും അനുസരിച്ച് മാറും.'), ('A', 'A', 'ഏതൊക്കെ വിഭവങ്ങൾ ഉൾപ്പെട്ടിട്ടുണ്ടെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'ഇഷ്ടമുള്ള വിഭവങ്ങൾ ലഭിക്കുമോ എന്ന് ഓപ്പറേറ്ററോട് ഉറപ്പാക്കുക.')],
 'മെനു ബോട്ടുകൾക്ക്\nഅനുസരിച്ച് മാറും', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകളിൽ കരിമീൻ ഉൾപ്പെടെയുള്ള വിഭവങ്ങൾ എല്ലാ ദിവസവും ഒരേപോലെ ആകണമെന്നില്ല. നിങ്ങളുടെ യാത്രയിൽ ഏതൊക്കെ ഭക്ഷണ സാധനങ്ങൾ ഉണ്ടെന്ന് മുൻകൂട്ടി ചോദിക്കുക. വാട്ട്സ്ആപ്പ് വഴി മെനു ചോദിച്ചു മനസ്സിലാക്കാറുണ്ടോ?',
 cap_en='Karimeen or seafood items are not fixed for all houseboats every day. Always ask the operator which meals are included in your trip. Do you ask for the food menu before confirming?',
 cap_mg='Karimeen ellam houseboatinum ore pole kitanam ennilla. Trip-inu mumbu menu visadhamsangal chodichu manassilaakkaraundo?')

duo('fdd093', 'veg_family', 'B', 'sunset', 'വെജിറ്റേറിയൻ കുടുംബത്തിന്\nപറ്റിയ ഭക്ഷണം ഉണ്ടോ?', [('A', 'wide', 'ലിജോ, ഞങ്ങൾ വെജിറ്റേറിയൻ ആണ്, ബോട്ടിൽ നല്ല ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'രശ്മീ, വെജ് മീൽസ് കിട്ടുമെങ്കിലും ബോട്ടുകൾ അനുസരിച്ച് മാറ്റമുണ്ടാകും.'), ('A', 'A', 'വെജിറ്റേറിയൻ മെനുവിൽ എന്തൊക്കെ ഉണ്ടെന്ന് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്ട്സ്ആപ്പിൽ വ്യക്തമായി എഴുതി വാങ്ങുക.')],
 'ഈ ഫ്രണ്ടിന്\nഇത് ഷെയർ ചെയ്യൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രം ആവശ്യമുള്ളവർ ബോട്ടിലെ മെനു മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. ഏതൊക്കെ വിഭവങ്ങൾ ഉൾപ്പെട്ടിട്ടുണ്ടെന്ന് വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും. കുടുംബവുമായി യാത്ര പോകുന്ന ഈ സുഹൃത്തിന് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Vegetarian menus vary by boat, so ask for details before your trip. Always confirm the included items on WhatsApp. Share this video with a friend who is planning a family trip.',
 cap_mg='Vegetarian bhakshanam mathram vendavar menu mumbte chodichu urappakkanam. Ee video family trip plan cheyyunna koottukaaranu share cheyyu.')

duo('fdd094', 'first_kerala_meal', 'A', 'balcony', 'കേരള ഊണ് കഴിക്കാൻ\nഎന്തൊക്കെ ചോദിക്കണം?', [('A', 'wide', 'വിവേക്, കേരള ഊണ് ബോട്ടിൽ കഴിക്കാൻ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അമ്മൂ, ഉച്ചഭക്ഷണത്തിൽ ഉൾപ്പെടുന്ന വിഭവങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിക്കുക.'), ('A', 'A', 'ആവശ്യമുള്ള വിഭവങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്ട്സ്ആപ്പ് സന്ദേശമായി വാങ്ങി സൂക്ഷിക്കുക.')],
 'വിഭവങ്ങൾ ചോദിച്ച്\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ടിൽ കേരള ഊണ് കഴിക്കാൻ ആഗ്രഹിക്കുന്നവർ ഭക്ഷണ വിവരങ്ങൾ ചോദിക്കണം. ഏതൊക്കെ വിഭവങ്ങൾ ഒപ്പമുണ്ടെന്ന് ഓപ്പറേറ്ററോട് സംശയം തീർക്കുക. യാത്രയ്ക്ക് മുൻപ് മെനു ചോദിക്കാറുണ്ടോ?',
 cap_en='Experiencing a traditional Kerala meal on a houseboat? Ask what items are included in your lunch before booking. Have you checked the menu options for your upcoming trip?',
 cap_mg='Houseboat-il Kerala oon kazhikkan agrahikkunnavar mumbte menu chodichu manassilaakkuka. Ningal yathrakku mumbu menu chodikkaundo?')

duo('fdd095', 'special_diet', 'A', 'veranda', 'പ്രത്യേക ഡിഷ് വേണോ?\nബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾക്ക് ഇഷ്ടമുള്ള പ്രത്യേക ഡിഷ് ഉണ്ടാക്കി തരാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, ചില ബോട്ടുകളിൽ ചോദിച്ചാൽ ചെയ്തു തരും, ചിലതിൽ പറ്റിയില്ലെന്ന് വരാം.'), ('A', 'A', 'പ്രത്യേക ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'wide', 'വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുന്നത് ബുദ്ധിമുട്ട് ഒഴിവാക്കും.')],
 'പ്രത്യേക ആവശ്യങ്ങൾ\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രത്യേക ഡിഷ് വേണമെന്നുണ്ടെങ്കിൽ മുൻകൂട്ടി ഓപ്പറേറ്ററോട് സംസാരിക്കണം. ഇത് ബോട്ടുകൾക്കും ദിവസങ്ങൾക്കും അനുസരിച്ച് മാറാം. യാത്രയിൽ ഇത്തരം ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയാറുണ്ടോ?',
 cap_en='Requesting a special dish on a houseboat? It depends on the boat and day, so discuss it beforehand. Do you always ask about custom meal requests in advance?',
 cap_mg='Houseboat-il prathyeka dish avashyamundengil mumbte samsarikkuka. Ningal prathyeka avashyangal mumbte parayaundo?')

duo('fdt096', 'seafood_lover', 'B', 'veranda', '3 കാര്യം:\nബോട്ടിലെ ഭക്ഷണം അറിയാൻ', [('A', 'wide', 'ബാലാ, ഹൗസ്ബോട്ടിലെ ഭക്ഷണത്തെപ്പറ്റി എന്തൊക്കെ കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം?'), ('V', 'V', 'ശാന്തേ, മെനുവും വെജ്/നോൺ-വെജ് ഓപ്ഷനുകളും ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'കുട്ടികളുടെയും അലർജിയുടെയും കാര്യങ്ങൾ വ്യക്തമാക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'ഭക്ഷണ വിവരങ്ങൾ\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഭക്ഷണത്തെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇതാ. വെജ്, നോൺ-വെജ്, കുട്ടികളുടെ ഭക്ഷണം എന്നിവ മുൻകൂട്ടി ചോദിക്കണം. ഭക്ഷണത്തെപ്പറ്റിയുള്ള വിവരങ്ങൾ നിങ്ങൾ എഴുതി വാങ്ങാറുണ്ടോ?',
 cap_en="Here are 3 tips to check food options on a houseboat trip. Always ask about menu options, special diets, and kids' food in advance. Do you confirm meal details over WhatsApp?",
 cap_mg='Houseboat bhakshanathe kurichu ariyeenda 3 karyangal ithaanu. Menu visadhamsangal mumbte chodichu urappakkaraundo?')

