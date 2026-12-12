# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd104', 'veg_family', 'A', 'houseboat', 'വെജ് മെനു ബോട്ടിൽ\nവേറെ ചോദിക്കണോ?', [('A', 'wide', 'ബൈജൂ, വെജിറ്റേറിയൻ ഭക്ഷണമേ ഞങ്ങൾ കഴിക്കൂ, ബോട്ടിൽ അത് കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും ഒരേ മെനു ആണോ നൽകുന്നത്?'), ('A', 'A', 'മെനു ബോട്ടുകൾ തോറും മാറും, ബുക്കിംഗിന് മുൻപ് വെജ് വേണമെന്ന് വാട്സ്ആപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യമായ മെനു വാട്സ്ആപ്പിൽ എഴുതി ചോദിച്ച് വാങ്ങുക.')],
 'വെജ് മെനു തരുമോ എന്ന്\nവാട്സ്ആപ്പിൽ ചോദിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ബോട്ടിൽ വെജിറ്റേറിയൻ ഭക്ഷണം ലഭ്യമാണോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിലെയും മെനു വ്യത്യസ്തമാണ്. വാട്സ്ആപ്പിൽ വിവരങ്ങൾ ചോദിച്ച് ഉറപ്പാക്കുക. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Check if vegetarian options are available before booking a houseboat. Menus vary across boats. Confirm all details over WhatsApp. Any questions?',
 cap_mg='Boatil vegetarian food kittumo ennu munkooti chodikkanam. Oroni botiilum menu vyathyasapattirikkum. Whatsappil choodhichu urappaakku. Samshayam undo?')

duo('fdd107', 'special_diet', 'A', 'jetty', 'അലർജിയുള്ളവർ ബോട്ടിൽ\nഎന്ത് ശ്രദ്ധിക്കണം?', [('A', 'wide', 'അജ്മലേ, ഭക്ഷണ അലർജിയുള്ളവർക്ക് ബോട്ടിൽ പ്രത്യേക ഭക്ഷണം തരുമോ?'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ ബോട്ടിലും അലർജിക്ക് അനുസരിച്ച് ഭക്ഷണം മാറ്റാൻ പറ്റുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യസ്തമാണ്, അലർജി കാര്യം മുൻകൂട്ടി പറയണം.'), ('V', 'wide', 'നിങ്ങളുടെ ഭക്ഷണ രീതികൾ വാട്സ്ആപ്പിൽ നേരത്തെ അറിയിക്കുക.')],
 'ഡയറ്റ് ആവശ്യങ്ങൾ\nമുൻകൂട്ടി അറിയിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉള്ളവർ ബോട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ തന്നെ പറയണം. ഓരോ ബോട്ടിലെയും മെനു രീതികൾ മാറും. സംശയങ്ങൾ കൂടുതൽ ഉണ്ടോ?',
 cap_en='Mention any food allergies or diet requirements before booking. Menus vary from boat to boat. Have any doubts?',
 cap_mg='Food allergy ullavar boat plan cheyyumpol thanne parayanam. Oroni boatilum food maryadhakal maarum. Samshayam undo?')

duo('fdd108', 'first_kerala_meal', 'A', 'balcony', 'ബോട്ടിലെ കേരള ഊണ്\nഎല്ലാവർക്കും ഒരേപോലെയാണോ?', [('A', 'wide', 'വിവേക്, കേരള ശൈലിയിലുള്ള ഊണ് എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ തരുത്തുന്നത്?'), ('V', 'V', 'അമ്മൂ, എന്തൊക്കെ വിഭവങ്ങൾ ഊണിൽ ഉൾപ്പെടാറുണ്ട്?'), ('A', 'A', 'ചോറും മീൻ കറിയും വെജ് വിഭവങ്ങളും ഉണ്ടാകും, പക്ഷേ ബോട്ടുകൾ തോറും മാറും.'), ('V', 'wide', 'ഏതൊക്കെ വിഭവങ്ങൾ ഉൾപ്പെട്ടിട്ടുണ്ടെന്ന് വാട്സ്ആപ്പിൽ ചോദിക്കുക.')],
 'ഉൾപ്പെട്ട വിഭവങ്ങൾ\nഎഴുതി ചോദിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ കേരള ഊണിൽ ഉൾപ്പെടുന്ന വിഭവങ്ങൾ ബോട്ട് അനുസരിച്ച് മാറാറുണ്ട്. ഏതൊക്കെ വിഭവങ്ങൾ ഉണ്ടെന്ന് മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങൾക്ക് കൂടുതൽ അറിയണമെന്നുണ്ടോ?',
 cap_en='Dishes included in the Kerala meal vary by boat. Always ask for the menu details in advance on WhatsApp. Want to know more?',
 cap_mg='Boatile Kerala meal dishes boat anusarichu maarum. Ethoke dishes undennu munkooti choondanam. Kooduthal ariyaano?')

duo('fdd109', 'seafood_lover', 'B', 'sunset', 'ഇഷ്ടമുള്ള വിഭവം ബോട്ടിൽ\nഉണ്ടാക്കാൻ പറയട്ടെയോ?', [('A', 'wide', 'ലിജോ, നമുക്ക് ഇഷ്ടമുള്ള ഡിഷ് ബോട്ടിൽ തയാറാക്കാൻ ആവശ്യപ്പെടാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, അങ്ങനെയുള്ള ആവശ്യങ്ങൾ ബോട്ടിൽ കേൾക്കുമോ?'), ('A', 'A', 'ചില ബോട്ടുകളിൽ ഇത് സാധ്യമാണ്, പക്ഷേ മുൻകൂട്ടി ചോദിക്കേണ്ടതാണ്.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുക.')],
 'ഇഷ്ട വിഭവങ്ങൾ ലഭ്യമാണോ\nഎന്ന് ചോദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='നിങ്ങൾക്ക് ഇഷ്ടമുള്ള വിഭവങ്ങൾ തയാറാക്കി തരുമോ എന്ന് ബുക്കിംഗിന് മുൻപ് ചോദിക്കാം. കാര്യങ്ങൾ വാട്സ്ആപ്പിൽ വ്യക്തമായി സംസാരിക്കുക. നിങ്ങളുടെ സംശയം എന്ത്?',
 cap_en='Check beforehand if you can request custom dishes on the boat. Discuss all details clearly via WhatsApp. What is your doubt?',
 cap_mg='Ishtamulla food undaki tharumo ennu booking munpu choondam. Karyangal whatsappil clear aayi samsarikku. Ningalude samshayam entha?')

duo('fdt110', 'veg_family', 'A', 'veranda', '3 കാര്യം:\nബോട്ടിലെ ഭക്ഷണം\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'ബാലാ, ബോട്ടിലെ ഭക്ഷണത്തെക്കുറിച്ച് എന്തൊക്കെ കാര്യങ്ങളാണ് അറിയേണ്ടത്?'), ('V', 'V', 'ശാന്തേ, എന്തൊക്കെ കാര്യങ്ങൾ നമ്മൾ ഉറപ്പുവരുത്തണം?'), ('A', 'A', 'വെജ് അല്ലാത്ത വിഭവങ്ങൾ, കുട്ടികളുടെ ഭക്ഷണം, അലർജി എന്നിവ ചോദിക്കുക.'), ('V', 'wide', 'ഭക്ഷണ മെനു വിവരങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ഭക്ഷണ വിവരങ്ങൾ\nവാട്സ്ആപ്പിൽ ചോദിക്കൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണം സംബന്ധിച്ച് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ മനസ്സിലാക്കൂ. വെജ്, കുട്ടികളുടെ ഭക്ഷണം, അലർജി എന്നിവ മുൻകൂട്ടി സംസാരിക്കണം. കൂടുതൽ അറിയണോ?',
 cap_en="Know what to check regarding food on houseboats. Discuss veg options, kids' meals, and food allergies in advance. Want to know more?",
 cap_mg='Houseboat yatrayil food garyangal sredhikanam. Veg, kuttikalude food, allergy ellam munkooti samsarikkaam. Kooduthal ariyaano?')

