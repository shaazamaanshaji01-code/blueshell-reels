# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd076', 'veg_family', 'B', 'houseboat', 'വെജ് ഫുഡ് മാത്രമാണോ വേണ്ടത്?\nമെനു മുൻകൂട്ടി ചോദിച്ചില്ലെങ്കിൽ\nയാത്ര കഴിഞ്ഞ് വിഷമിക്കേണ്ടി വരും', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾ വെജിറ്റേറിയൻ മാത്രമാണ് കഴിക്കുന്നത്.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിൽ എന്ത് ഭക്ഷണമാണ് നൽകുന്നത്?'), ('A', 'A', 'മെനു ഏതാണെന്ന് ചോദിച്ചു വാട്സാപ്പിൽ ഉറപ്പാക്കൂ.'), ('V', 'wide', 'വെജ് ഭക്ഷണം ചോദിച്ചു വാങ്ങുക')],
 'വെജ് മെനു\nചോദിച്ചു വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജ് ഭക്ഷണം മാത്രമാണ് കഴിക്കുന്നതെങ്കിൽ യാത്രയ്ക്ക് മുൻപ് മെനു ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്. നിങ്ങളുടെ വെജ് യാത്രയെപ്പറ്റി താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='If you prefer vegetarian food, always ask for the menu in advance. Get it confirmed on WhatsApp to avoid any confusion later. Do you prefer vegetarian meals on trips?',
 cap_mg='Veg food mathramanu kazhikkunnathenkil yathrakku munpu menu chodichu manassilakkuka. Ithu WhatsAppil ezhuthi vangunnathu nallatanu. Ningalude veg yathrayeppatti thazhe comment cheyyu.')

duo('fdd077', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ എല്ലാ ബോട്ടിലും ഉണ്ടോ?\nഇത് മുൻകൂട്ടി ചോദിച്ചില്ലെങ്കിൽ\nആഗ്രഹം നടക്കില്ല സുഹൃത്തേ', [('A', 'wide', 'അജ്മലേ, കരിമീൻ ഫ്രൈ കിട്ടുമെന്ന് കരുതിയാണ് വന്നത്.'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ ബോട്ടിലും ഇത് ഉണ്ടാകുമോ?'), ('A', 'A', 'മെനു ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'കരിമീൻ വേണമെങ്കിൽ മുൻകൂട്ടി ചോദിക്കുക')],
 'കരിമീൻ മെനു\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['food'][0], theme='new',
 cap_ml='കരിമീൻ പോലുള്ള വിഭവങ്ങൾ എല്ലാ ബോട്ടിലും ഒരേപോലെ ലഭിക്കണമെന്നില്ല. ബോട്ട് എടുക്കുന്നതിന് മുൻപ് മെനു ചോദിച്ചു മനസ്സിലാക്കുക. ഫൂഡ് ഇഷ്ടപ്പെടുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Karimeen and other local dishes may not be available on every boat. Always check the menu beforehand. Share this with seafood lovers.',
 cap_mg='Karimeen poleulla vibhangal ella bottilum orepole labhikkamenennilla. Boat edukkunnatinu munpu menu chodichu manassilakkuka. Food ishtappeduva suhruthukalkku ithu ayachu kodukku.')

duo('fdd078', 'kids_food', 'B', 'canal', 'കുട്ടിക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണം\nബോട്ടിൽ ഇത് കിട്ടുമോ എന്ന്\nആരും ചോദിക്കാറില്ലേ?', [('A', 'wide', 'സുനിലേ, കുട്ടിക്ക് എരിവുള്ള കറി കഴിക്കാൻ പറ്റില്ല.'), ('V', 'V', 'പ്രിയേ, ബോട്ടിൽ പ്രത്യേക ഭക്ഷണം കിട്ടുമോ?'), ('A', 'A', 'കുട്ടികളുടെ ഭക്ഷണത്തെപ്പറ്റി മുൻകൂട്ടി സംസാരിക്കാം.'), ('V', 'wide', 'എരിവില്ലാത്ത ഭക്ഷണം ഉറപ്പാക്കുക')],
 'കുട്ടികളുടെ ഭക്ഷണം\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ അവരുടെ ഭക്ഷണ കാര്യത്തിൽ പ്രത്യേക ശ്രദ്ധ വേണം. എരിവില്ലാത്ത ഭക്ഷണങ്ങൾ നൽകാൻ സാധിക്കുമോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. കുട്ടികളുള്ള കുടുംബങ്ങൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When traveling with kids, pay special attention to their food requirements. Ask in advance if mild food can be prepared. Send this to families with kids.',
 cap_mg='Kuttikalumayi yatra cheyyumbol avarude bhojana karyathil prathyeka shraddha venam. Erivillatha bhojanangal nalkan sadhikkumo ennu chodichu manassilakkuka. Kuttikalulla kudumbangalkku ithu ayachu kodukku.')

duo('fdd079', 'special_diet', 'A', 'homestay', 'ഭക്ഷണ അലർജിയുള്ളവർ ശ്രദ്ധിക്കുക\nബോട്ടിലെ മെനു പരിശോധിച്ചില്ലെങ്കിൽ\nയാത്ര പ്രയാസമാകും', [('A', 'wide', 'ജോമോനേ, എനിക്ക് ചില ഭക്ഷണങ്ങൾ അലർജിയാണ്.'), ('V', 'V', 'ടീനേ, ബോട്ടിൽ ഇത് മാറ്റാൻ പറ്റുമോ?'), ('A', 'A', 'നിങ്ങളുടെ ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയുക.'), ('V', 'wide', 'അലർജി വിവരം കൃത്യമായി അറിയിക്കുക')],
 'അലർജി വിവരം\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഭക്ഷണ അലർജിയോ പ്രത്യേക ഡീറ്റോ ഉള്ളവർ ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ അത് അറിയിക്കണം. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്. ഇത് മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Those with food allergies or special diets should inform in advance before booking. Getting it in writing on WhatsApp is safe. Share this with others.',
 cap_mg='Bhojana allergyo prathyeka dieto ullavar boat book cheyyunnatinu munpu thanne atu ariyikkanam. WhatsAppil ithu ezhuthi vangunnathu surakshithamanu. Ithu mattullavarilekku ethikku.')

duo('fdd080', 'first_kerala_meal', 'A', 'balcony', 'കേരള ഊണ് ആദ്യമായി കഴിക്കുന്നു?\nബോട്ടിലെ ഭക്ഷണം എങ്ങനെയെന്ന്\nഅറിയാൻ ഇത് കാണുക', [('A', 'wide', 'വിവേക്, ആദ്യമായാണ് കേരള ഊണ് കഴിക്കുന്നത്.'), ('V', 'V', 'അമ്മൂ, എന്തൊക്കെ വിഭവങ്ങൾ കാണും?'), ('A', 'A', 'ചോറും കറികളും ബോട്ടുകളിൽ സാധാരണ ഉണ്ടാകും.'), ('V', 'wide', 'മെനു ഓരോ ബോട്ടിലും മാറും')],
 'കേരള ഊണ്\nമെനു ചോദിക്കുക', topics.CTAS['food'][0], theme='new',
 cap_ml='കേരളത്തിലെ പരമ്പരാഗത ഊണ് ഹൗസ്ബോട്ടുകളിൽ സാധാരണയായി നൽകാറുണ്ട്. എന്നാൽ വിഭവങ്ങൾ ഓരോ ബോട്ട് അനുസരിച്ച് മാറും. കേരള ഫുഡ് ഇഷ്ടപ്പെടുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Traditional Kerala meals are commonly served on houseboats, but dishes vary by boat. Share this with anyone wanting to try local food.',
 cap_mg='Keralathile paramparyada oon houseboatukalil sadharanyayi nalka nundaru. Ennal vibhangal oru boat anusarichu marum. Kerala food ishtappeduvarukku ithu ayachu kodukku.')

duo('fdd081', 'veg_family', 'B', 'home', 'വെജ് ആണെന്ന് കരുതി ബോട്ട് എടുത്തു\nപക്ഷേ മെനു വേറെയായിരുന്നു\nഈ അമളി പറ്റാതിരിക്കാൻ', [('A', 'wide', 'അരുണേ, ഞങ്ങൾ വെജ് ആണെന്ന് പറയാൻ മറന്നു.'), ('V', 'V', 'സ്നേഹേ, ബോട്ടിൽ നോൺ വെജ് മാത്രമായിരുന്നു.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് മെനു ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി യാത്ര ചെയ്യുക')],
 'വെജ് മെനു\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമാണ് ആവശ്യമെങ്കിൽ അത് മുൻകൂട്ടി പറഞ്ഞ് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. അല്ലാത്തപക്ഷം യാത്രയിൽ ബുദ്ധിമുട്ടേണ്ടി വരും. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='If you need only vegetarian food, inform in advance and get it in writing on WhatsApp. Otherwise, you may face trouble during the trip. Send this to friends.',
 cap_mg='Vegetarian bhojanam mathramanu avashyamenkil atu munpu paranju WhatsAppil ezhuthi vanguka. Allathappaksham yathrayil buddhimuthendi varum. Ee vivaram suhruthukalkku ayachu kodukku.')

duo('fdt082', 'seafood_lover', 'A', 'railway', '3 കാര്യം: ബോട്ടിലെ ഭക്ഷണം\nശ്രദ്ധിക്കാൻ അറിഞ്ഞിരിക്കേണ്ട\nപ്രധാന കാര്യങ്ങൾ', [('A', 'wide', 'ദിനേശേ, ബോട്ടിലെ ഭക്ഷണത്തെപ്പറ്റി പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'ഷീബേ, ഇതിൽ ഏതൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'മെനു, അലർജി, കുട്ടികളുടെ ഭക്ഷണം എന്നിവ ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി യാത്ര ചെയ്യുക')],
 'ഭക്ഷണ കാര്യങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രകളിൽ ഭക്ഷണവുമായി ബന്ധപ്പെട്ട് ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങളാണ് ഇത്. മെനുവും പ്രത്യേക ആവശ്യങ്ങളും മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കുക. ഈ ടിപ്പ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Here are 3 important things to know about food on houseboat trips. Always ask about the menu and special requirements in advance. Send this tip to friends.',
 cap_mg='Houseboat yathrakalil bhojanamayi bandhappettu shraddhenda 3 pradhana karyangalanu ithu. Menuvum prathyeka avashyangalum munpu chodichu urappakkuka. Ee tip kuttukalkku ayachu kodukku.')

