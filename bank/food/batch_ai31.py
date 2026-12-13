# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd140', 'first_kerala_meal', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ ഊണുണ്ടാകും?', [('A', 'wide', 'ബൈജൂ, പലർക്കും നിശ്ചിത മെനു ഉണ്ടെന്ന് തോന്നും.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('A', 'A', 'മെനു വ്യത്യാസപ്പെടും, ചോദിച്ച് വാട്സാപ്പിൽ കിട്ടണം.'), ('V', 'wide', 'നേരത്തെ ചോദിച്ചാൽ തന്നെ മെനു ലഭിക്കും.')],
 'മെനു ചോദിക്കൂ\nവാട്സാപ്പിൽ എഴുത്ത്', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ ഉൾപ്പെടുന്ന ഊണുകൾ അറിയാൻ പ്രധാനം. ഓരോ ബോട്ടിലും മെനു വ്യത്യാസപ്പെടാം. നിങ്ങൾക്ക് ഏത് വിഭവങ്ങളാണ് വേണ്ടതെന്ന് ചോദിക്കൂ. നിങ്ങളുടെ ഇഷ്ടം ഏതാണ്?',
 cap_en='Know what meals are included on your houseboat. Menus vary by boat. Ask us your preferences in writing. What is your favourite dish?',
 cap_mg='Houseboote ulpeduthanjoonuku ariyaan pradhanam. Oro boote menu vyathyapettam. Ninge ishtham ethanay orikkoo. Ninge ishtham ethanay?')

duo('fdd142', 'veg_family', 'B', 'jetty', 'വെജ് ഫാമിലിക്ക് മെനു ഉറപ്പില്ലേ?', [('A', 'wide', 'അജ്മലേ, വെജ് ഫാമിലിക്ക് മെനു ചോദിക്കാതെ യാത്ര ചെയ്യരുത്.'), ('V', 'V', 'ഫാത്തിമാ, എന്ത് സംഭവിക്കും എന്ന് തോന്നുന്നുണ്ടോ?'), ('A', 'A', 'കൂട്ടം മെനു സാധാരണയായി ഉണ്ടാകും, പക്ഷേ ചോദിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ വെജ് എന്ന് എഴുതി അയയ്ക്കൂ.')],
 'വെജ് എന്ന് എഴുത്ത്\nഅയയ്ക്കൂ ബോട്ടിന്', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജ് ഫാമിലിക്ക് ബോട്ടിൽ യാത്ര ചെയ്യുമ്പോൾ മെനു ചോദിക്കുന്നത് അത്യാവശ്യമാണ്. മെനു വ്യത്യാസപ്പെടാം. വെജ് ആണെന്ന് എഴുതി അയയ്ക്കൂ. നിങ്ങളുടെ വെജ് ഇഷ്ടങ്ങൾ ഏതൊക്കെ?',
 cap_en="For a veg family, asking about the menu on the boat is essential. Menus can vary. Send 'Veg' in writing. What are your veg preferences?",
 cap_mg='Veg familyku boote yaar chethyumpole menu chodikkonathu athyavashyamanam. Menu vyathyapettam. Veg aney enzhuthi ayaykooo. Ninge veg ishthangal ethokke?')

duo('fdd143', 'kids_food', 'B', 'ferry', 'കുട്ടികൾക്ക് എരിവ് വേണ്ട, ബോട്ടിൽ?', [('A', 'wide', 'ടോണീ, കുട്ടികൾക്ക് എരിവ് വേണ്ട എന്ന് കരുതി വിഷമിക്കരുത്.'), ('V', 'V', 'മീരേ, എന്ത് ചെയ്യണമെന്ന് ചോദിക്കുന്നുണ്ടോ?'), ('A', 'A', 'മെനു റീക്വസ്റ്റ് ചെയ്യാം, ചോദിച്ചാൽ ചെയ്യും.'), ('V', 'wide', 'കുട്ടികൾക്കുള്ള ഭക്ഷണം ചോദിച്ച് എഴുതൂ.')],
 'കുട്ടിക്ക് വേണ്ടത്\nചോദിച്ച് എഴുതൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='കുട്ടികൾക്ക് എരിവ് വേണ്ട എന്ന് വേണമെങ്കിൽ മെനു റീക്വസ്റ്റ് ചെയ്യാം. ഓരോ ബോട്ടിലും ഇത് സാധ്യമാകില്ല. നേരത്തെ ചോദിച്ച് എഴുതി അയയ്ക്കൂ. നിങ്ങളുടെ കുട്ടികൾക്ക് എന്താണ് ഇഷ്ടം?',
 cap_en='If you need no-spice food for kids, you can request the menu. It may not be possible on every boat. Ask and send in writing early. What do your kids like?',
 cap_mg='Kuttikkalukku eriv vendu ennu venamalkile menu request cheyyaam. Oro boote ithu saadhyamaakilla. Neraathe chodichi enzhuthi ayaykooo. Ninge kuttikalukku enthanay ishtham?')

duo('fdd145', 'veg_family', 'A', 'homestay', 'വെജ് ഫാമിലിക്ക് ബോട്ടിൽ മെനു?', [('A', 'wide', 'ജോമോനേ, വെജ് ഫാമിലിക്ക് ബോട്ടിൽ മെനു ചോദിക്കാൻ മറന്നോ?'), ('V', 'V', 'ടീനേ, എന്ത് ചെയ്താൽ മതിയെന്ന് ചോദിക്കുന്നുണ്ടോ?'), ('A', 'A', 'വാട്സാപ്പിൽ വെജ് ഫാമിലി എന്ന് എഴുതൂ.'), ('V', 'wide', 'മെനു ഉറപ്പിക്കാൻ എഴുത്ത് അയയ്ക്കൂ.')],
 'വെജ് ഫാമിലി എന്ന്\nഎഴുത്ത് അയയ്ക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജ് ഫാമിലിക്ക് ബോട്ടിൽ മെനു ചോദിക്കുന്നത് അത്യാവശ്യമാണ്. വാട്സാപ്പിൽ വെജ് ഫാമിലി എന്ന് എഴുത്ത് അയയ്ക്കൂ. നിങ്ങളുടെ വെജ് ഇഷ്ടങ്ങൾ ഏതൊക്കെ?',
 cap_en="For a veg family, asking about the menu on the boat is essential. Send 'Veg Family' in writing on WhatsApp. What are your veg preferences?",
 cap_mg='Veg familyku boote menu chodikkonathu athyavashyamanam. Whatsappil veg family ennu enzhuthi ayaykoo. Ninge veg ishthangal ethokke?')

duo('fdt146', 'first_kerala_meal', 'A', 'kitchen', '3 കാര്യം: മെനു ചോദിക്കാൻ', [('A', 'wide', 'രാജേഷേ, മെനു ചോദിക്കാൻ 3 കാര്യം ശ്രദ്ധിക്കൂ.'), ('V', 'V', 'ബിന്ദൂ, എന്തൊക്കെ ചോദിക്കണമെന്ന് ചോദിക്കുന്നുണ്ടോ?'), ('A', 'A', 'വെജ്, അലർജി, ഇഷ്ടം എഴുത്ത് അയയ്ക്കൂ.'), ('V', 'wide', 'നേരത്തെ ചോദിച്ചാൽ മെനു ലഭിക്കും.')],
 '3 കാര്യം ചോദിക്കൂ\nമെനു ഉറപ്പിക്കാം', topics.CTAS['food'][0], theme='tip',
 cap_ml='ബോട്ടിൽ മെനു ചോദിക്കാൻ 3 കാര്യം ശ്രദ്ധിക്കൂ. വെജ്, അലർജി, ഇഷ്ടം എഴുത്ത് അയയ്ക്കൂ. നേരത്തെ ചോദിച്ചാൽ മെനു ലഭിക്കും. നിങ്ങൾക്ക് ഏത് വിഭവമാണ് ഇഷ്ടം?',
 cap_en='Note 3 things when asking about the menu on the boat. Send Veg, Allergy, Preference in writing. Ask early to get the menu. Which dish do you prefer?',
 cap_mg='Boote menu chodikkaan 3 kaaryam shradhikkoo. Veg, Allergy, Ishtham enzhuthi ayaykoo. Nerathe chodikkil menu labhikkum. Ninge etha vibhavanay ishtham?')

