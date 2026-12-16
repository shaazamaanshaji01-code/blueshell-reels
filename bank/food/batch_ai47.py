# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd223', 'kids_food', 'A', 'kitchen', 'കുട്ടികൾക്കും അമ്മാമ്മയ്ക്കും \n എരിവ് കുറഞ്ഞ ഭക്ഷണം?', [('A', 'wide', 'രാജേഷേ, കൂടെ കുട്ടികളും മുതിർന്നവരും ഉണ്ട്, അവർക്ക് എരിവ് കുറഞ്ഞ ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, അത് ഓരോ ബോട്ട് ഓപ്പറേറ്ററുടെയും രീതി അനുസരിച്ച് മാറും.'), ('A', 'A', 'അവർക്ക് മാത്രമായി കുറച്ച് എരിവ് കുറച്ചു ഉണ്ടാക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പലപ്പോഴും സാധിക്കാറുണ്ട്, പക്ഷേ ഇത് മുൻകൂട്ടി ആവശ്യപ്പെടണം.'), ('V', 'V', 'എരിവ് കുറഞ്ഞ വിഭവങ്ങൾ വേണമെന്ന് വാട്സാപ്പിൽ മെസേജ് അയച്ചു വെക്കൂ.'), ('A', 'wide', 'അത് നല്ലതാണ്, അവർക്ക് ബുദ്ധിമുട്ടാവാതെ നോക്കാമല്ലോ.')],
 'എരിവ് കുറഞ്ഞ ഭക്ഷണം \n മുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='കുട്ടികളുമായോ മുതിർന്നവരുമായോ യാത്ര ചെയ്യുമ്പോൾ ഭക്ഷണത്തിലെ എരിവ് ഒരു പ്രശ്നമാണോ? എരിവ് കുറഞ്ഞ വിഭവങ്ങൾ മുൻകൂട്ടി ആവശ്യപ്പെട്ടാൽ പല ബോട്ടുകളിലും ലഭ്യമാകും. ഇത് അവരെ അറിയിക്കാൻ മറക്കല്ലേ.',
 cap_en='Traveling with kids or elders who prefer mild food? You can request less spicy meals on your houseboat. Always communicate this during booking to ensure a comfortable trip.',
 cap_mg='Kuttikalkkum ammachi-kkum mild food kittumo? Erivu kuranja food venamenkil booking samayathu parayanam.')

duo('fdd224', 'special_diet', 'B', 'balcony', 'അലർജിയുള്ളവർക്ക് ബോട്ടിൽ \n ഭക്ഷണം സുരക്ഷിതമാണോ?', [('A', 'wide', 'വിവേക്, എനിക്ക് ചില ഭക്ഷണങ്ങളോട് അലർജിയുണ്ട്, ബോട്ടിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'അമ്മൂ, നിങ്ങളുടെ അലർജിയെക്കുറിച്ച് ബുക്കിംഗ് സമയത്ത് തന്നെ കൃത്യമായി പറയണം.'), ('A', 'A', 'അവർ അത് ശ്രദ്ധിക്കുമോ?'), ('V', 'wide', 'അലർജിയുള്ള സാധനങ്ങൾ ഒഴിവാക്കി ഭക്ഷണം തയാറാക്കാൻ പറ്റുമോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'ഇക്കാര്യം എഴുതി നൽകുന്നതാണ് ഏറ്റവും സുരക്ഷിതമായ രീതി.'), ('A', 'wide', 'ശരിയാണ്, റിസ്ക് എടുക്കാതെ നേരത്തെ തന്നെ പറയാം.')],
 'അലർജി വിവരങ്ങൾ \n എഴുതി നൽകൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജി ഉള്ളവർ ഹൗസ്ബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ ഡയറ്റ് ആവശ്യങ്ങൾ ബുക്കിംഗ് സമയത്ത് തന്നെ ഓപ്പറേറ്ററെ അറിയിക്കുക. സുരക്ഷിതമായ യാത്രയ്ക്ക് ഇത് അത്യാവശ്യമാണ്. ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Have food allergies? Don't worry, but do inform your houseboat operator in advance. Clearly state what you need to avoid to ensure a safe dining experience on board.",
 cap_mg='Food allergy ullavar houseboat-il enthu cheyyanam? Allergy ullavar karyangal munkootti parayanam. Food ennu comment cheyyu.')

duo('fdd225', 'seafood_lover', 'B', 'beach', 'കടൽ വിഭവങ്ങൾ വേണമെന്ന് \n നിർബന്ധമുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ കടൽ വിഭവങ്ങൾ തന്നെ കഴിക്കണം എന്നുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, ഒരിക്കലുമില്ല, നിങ്ങൾക്ക് ഇഷ്ടമുള്ള ഭക്ഷണം തിരഞ്ഞെടുക്കാൻ അവസരമുണ്ട്.'), ('A', 'A', 'അപ്പോൾ നമുക്ക് ഇഷ്ടമുള്ള ഒരു ഡിഷ് ചോദിച്ചു വാങ്ങാൻ പറ്റുമോ?'), ('V', 'wide', 'പലപ്പോഴും പറ്റാറുണ്ട്, പക്ഷേ അത് നിങ്ങളുടെ ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'V', 'പ്രത്യേക ഡിഷുകൾ ഉണ്ടെങ്കിൽ അതിന് മാറ്റങ്ങൾ ഉണ്ടാകുമോ എന്നും ചോദിക്കൂ.'), ('A', 'wide', 'ഇക്കാര്യങ്ങളെല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുന്നത് തന്നെയാ നല്ലത്.')],
 'ഇഷ്ടമുള്ള ഭക്ഷണം \n ചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ സീഫുഡ് തന്നെ വേണമെന്നില്ല. നിങ്ങളുടെ താല്പര്യത്തിനനുസരിച്ചുള്ള ഭക്ഷണത്തെക്കുറിച്ച് ഓപ്പറേറ്ററോട് സംസാരിക്കൂ. ഈ വീഡിയോ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you have to eat seafood on a houseboat? Not at all! You can discuss your food preferences with the operator. Send this to someone planning a trip soon!',
 cap_mg='Houseboat-il seafood nirbandham aano? Ningalkku ishtamulla food chodikkanam. Send this to someone planning a trip!')
