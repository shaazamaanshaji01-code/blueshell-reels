# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd015', 'veg_family', 'A', 'houseboat', 'ഹൗസ്ബോട്ടിൽ വെജിറ്റേറിയൻ ഭക്ഷണം\nമാത്രം കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾ വെജിറ്റേറിയൻ മാത്രം കഴിക്കുന്നവരാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിൽ പ്യുവർ വെജ് ഭക്ഷണം കിട്ടുമോ?'), ('A', 'A', 'മെനു ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ വെജ് വേണമെന്ന് വാട്സ്ആപ്പിൽ പറഞ്ഞ് ഉറപ്പാക്കണം.')],
 'ഭക്ഷണ കാര്യം\nനേരത്തെ ചോദിക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകളിൽ വെജിറ്റേറിയൻ ഭക്ഷണം ലഭ്യമാണോ എന്ന് പലരും ചോദിക്കാറുണ്ട്. ഓരോ ബോട്ടിലെയും മെനു വ്യത്യസ്തമാണ്. യാത്രയ്ക്ക് മുൻപ് നിങ്ങളുടെ ഭക്ഷണ രീതി ബോട്ടുകാരോട് വാട്സ്ആപ്പിൽ എഴുതി ചോദിച്ച് ഉറപ്പാക്കുക. വെജിറ്റേറിയൻ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Many people ask if vegetarian food is available on houseboats. Menus vary by boat. Always confirm your dietary preferences with the operator on WhatsApp before booking. Send this to your vegetarian friends.',
 cap_mg='Houseboat-il veg food kittumo enn chilarkku samshayam undaakam. Menu oro boat-ilum vyathyasthamaanu. Booking-n mumbu whatsapp-il choichu urappaakkuka. Veg maathram kazhikkunna koottukaarkku ithu ayachu kodukku.')

duo('fdd016', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ എല്ലാ മെനുവിലും\nഉണ്ടാകുമോ?', [('A', 'wide', 'അജ്മലേ, കരിമീൻ ഫ്രൈ കഴിക്കാൻ വേണ്ടിയാണ് യാത്ര വന്നത്.'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ ബോട്ടിലെ മെനുവിലും കരിമീൻ കാണുമോ?'), ('A', 'A', 'മെനു ബോട്ടുകൾ അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ഇഷ്ടമുള്ള വിഭവങ്ങൾ ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.')],
 'ഇഷ്ട വിഭവം\nചോദിച്ച് അറിയുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ കഴിക്കാൻ ആഗ്രഹിക്കുന്നവർ നിരവധിയാണ്. എന്നാൽ എല്ലാ ബോട്ടുകളിലും വിഭവങ്ങൾ ഒരേപോലെ ആയിരിക്കണമെന്നില്ല. യാത്രയ്ക്ക് മുൻപ് മെനു വിവരങ്ങൾ ചോദിക്കുക. സിഫുഡ് ഇഷ്ടപ്പെടുന്നവർക്ക് ഇത് അയക്കുക.',
 cap_en='Many travel to Alappuzha wishing to taste karimeen. However, menus vary across boats. Always check the menu details before booking your trip. Send this to seafood lovers.',
 cap_mg='Karimeen kazhikkaan vendi maathram houseboat booking cheyyunnavarund. Ennaal menu ellaydathum onnalla. Yaaathrakku mumbu menu choichu manassilaakkuka. Seafood ishtamullavarkku ithu ayachu kodukku.')

duo('fdd017', 'kids_food', 'A', 'kitchen', 'കുട്ടികൾക്ക് എരിവില്ലാത്ത\nഭക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'രാജേഷേ, കുട്ടികൾക്ക് എരിവുള്ള ഭക്ഷണം കഴിക്കാൻ പാടാണ്.'), ('V', 'V', 'ബിന്ദൂ, ബോട്ടിൽ അവർക്കായി എരിവ് കുറച്ച് ഉണ്ടാക്കി തരുമോ?'), ('A', 'A', 'ആവശ്യങ്ങൾ മുൻകൂട്ടി പറഞ്ഞാൽ സഹായിക്കാൻ സാധിക്കും.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ കുട്ടികളുടെ കാര്യം വാട്സ്ആപ്പിൽ മെൻഷൻ ചെയ്യുക.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='new',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ അവരുടെ ഭക്ഷണ കാര്യം ശ്രദ്ധിക്കണം. എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെങ്കിൽ ബുക്കിംഗ് സമയത്ത് തന്നെ ചോദിക്കുക. മെനു മാറ്റങ്ങൾ ബോട്ടുകൾക്ക് അനുസരിച്ച് വ്യത്യസ്തമായിരിക്കും. ഫാമിലി ഗ്രൂപ്പുകളിലേക്ക് ഇത് അയക്കൂ.',
 cap_en='When traveling with kids, their food preferences matter. If you need less spicy food, request it while booking. Menus vary by boat. Send this to family groups.',
 cap_mg='Kuttikalumaayi yaathra cheyyumbol avarkkaayulla food karyam aadyame parayanam. Spice kuranja food venamengil booking samayath choikkuka. Menu maattangal oro boat-ilum vyathyasthamaanu. Family groups-ilekku ithu ayakku.')

duo('fdd018', 'special_diet', 'A', 'home', 'ഭക്ഷണ അലർജിയുള്ളവർ\nബോട്ടിൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അരുണേ, എനിക്ക് ചില ഭക്ഷണങ്ങളോട് അലർജിയുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ബോട്ടിലെ ഭക്ഷണം കഴിക്കാൻ പേടിയാണോ?'), ('A', 'A', 'പ്രത്യേക ഡയറ്റ് ഉണ്ടെങ്കിൽ ആ കാര്യം വ്യക്തമാക്കണം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് വാട്സ്ആപ്പിൽ നിങ്ങളുടെ ആവശ്യമറിയിച്ച് കൺഫേം ചെയ്യുക.')],
 'ഡയറ്റ് മുൻകൂട്ടി\nഅറിയിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉള്ളവർ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കണം. വിഭവങ്ങൾ ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്. നിങ്ങളുടെ ആവശ്യങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. പ്രത്യേക ഡയറ്റുള്ളവർക്ക് ഇത് അയക്കുക.',
 cap_en='People with food allergies or special diets should be careful when booking a houseboat. Menus vary per boat. Always confirm your needs via WhatsApp before the trip. Send this to someone with a special diet.',
 cap_mg='Food allergy ullavar houseboat book cheyyumbol aadyame parayanam. Visheshangal oro boat-ilum maaraam. Ningalude aavashyangal whatsapp-il choichu urappaakkuka. Special diet ullavarkku ithu ayachu kodukku.')

duo('fdd019', 'first_kerala_meal', 'A', 'canal', 'ഹൗസ്ബോട്ടിലെ ഉച്ചഭക്ഷണം\nഎന്തൊക്കെയായിരിക്കും?', [('A', 'wide', 'സുനിലേ, ആദ്യമായാണ് ഹൗസ്ബോട്ടിൽ കയറുന്നത്.'), ('V', 'V', 'പ്രിയേ, മെനുവിൽ സാധാരണ എന്തൊക്കെ വിഭവങ്ങളുണ്ടാകും?'), ('A', 'A', 'കേരള നാടൻ ഊണും മീൻ കറിയും ഉണ്ടാകാറുണ്ട്.'), ('V', 'wide', 'എന്നാലും വിഭവങ്ങൾ ബോട്ട് അനുസരിച്ച് മാറും, മുൻകൂട്ടി ചോദിക്കണം.')],
 'മെനു വിവരങ്ങൾ\nചോദിച്ച് അറിയുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ആദ്യമായി ആലപ്പുഴ ബാക്ക്\u200cവാട്ടേഴ്\u200cസ് സന്ദർശിക്കുന്നവർക്ക് ഹൗസ്ബോട്ടിലെ ഭക്ഷണത്തെക്കുറിച്ച് സംശയങ്ങൾ കാണും. സാധാരണ കേരള ഊണ് ലഭ്യമാണെങ്കിലും മെനു വ്യത്യാസപ്പെടാം. ബുക്കിംഗിന് മുൻപ് മെനു വാട്സ്ആപ്പിൽ വാങ്ങി വായിക്കുക. ആദ്യമായി വരുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയക്കൂ.',
 cap_en='First-time visitors to Alappuzha often have questions about houseboat meals. While traditional Kerala meals are common, menus vary. Check the menu on WhatsApp before booking. Send this to friends visiting for the first time.',
 cap_mg='Aadhyamaayi Alappuzha varunnavarkku houseboat food-ine kurichu samshayam undaakam. Kerala meals labhyamaanenghilum menu maaraam. Booking-n mumbu whatsapp-il choikkuka. Aadhyamaayi varunna koottukaarkku ithu ayachu kodukku.')

duo('fdt020', 'veg_family', 'A', 'veranda', '3 കാര്യം: ബോട്ടിലെ ഭക്ഷണത്തെപ്പറ്റി\nഅറിയാൻ', [('A', 'wide', 'ബാലാ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫുഡ് എങ്ങനെ നോക്കണം?'), ('V', 'V', 'ശാന്തേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമായും ശ്രദ്ധിക്കണം.'), ('A', 'A', 'മെനു, വെജ് അല്ലെങ്കിൽ നോൺ വെജ്, പ്രത്യേക ഡയറ്റ് എന്നിവ ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പ് വരുത്തുക.')],
 'ഭക്ഷണ വിവരങ്ങൾ\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണ കാര്യത്തിൽ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. മെനു, വെജ് / നോൺ വെജ് ഓപ്ഷനുകൾ, പ്രത്യേക ഡയറ്റ് എന്നിവ മുൻകൂട്ടി ചോദിക്കുക. മാറ്റങ്ങൾ വാട്സ്ആപ്പിൽ ഉറപ്പാക്കുക. യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='3 important things to check about houseboat food. Ask about the menu, veg/non-veg options, and special diet needs in advance. Confirm everything on WhatsApp. Share this with anyone planning a trip.',
 cap_mg='Houseboat trip-il food karyathil sradhikkenda 3 karyangal. Menu, veg/non-veg options, special diet aavashyangal mumbu choikkuka. Whatsapp-il urappaakkuka. Yaathra plan cheyyunnavarkku ithu share cheyyu.')

