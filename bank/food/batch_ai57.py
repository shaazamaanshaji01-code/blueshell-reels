# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd272', 'special_diet', 'B', 'veranda', 'ഭക്ഷണ അലർജി ഉണ്ടെങ്കിൽ \nബോട്ടിൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ബാലാ, എനിക്ക് ചില ഭക്ഷണങ്ങളോട് അലർജിയുണ്ട്, ഹൗസ്ബോട്ടിൽ അത് പ്രശ്നമാകുമോ?'), ('V', 'V', 'ശാന്തേ, അലർജിയുള്ള കാര്യങ്ങൾ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ വ്യക്തമായി പറയണം.'), ('A', 'A', 'അവർ നമുക്ക് വേണ്ടി മാറ്റം വരുത്തുമോ?'), ('V', 'wide', 'നിങ്ങളുടെ ഡയറ്റ് നീഡ്\u200cസ് നേരത്തെ പറഞ്ഞാൽ അവർക്ക് ശ്രദ്ധിക്കാൻ സാധിക്കും.'), ('V', 'V', 'ഏതൊക്കെ സാധനങ്ങൾ ഒഴിവാക്കണം എന്നത് വാട്സാപ്പിൽ എഴുതി നൽകുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ശരിയാണ്, സേഫ്റ്റിക്ക് വേണ്ടി അത് നേരത്തെ പറയാം.')],
 'അലർജി കാര്യങ്ങൾ \nനേരത്തെ അറിയിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജി ഉള്ളവർ ഹൗസ്ബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ ഡയറ്റ് നേരത്തെ അറിയിക്കൂ. ഈ വീഡിയോ സേവ് ചെയ്യൂ.',
 cap_en='Food allergies and houseboat trips: Here is what you need to tell the operator in advance. Save this video.',
 cap_mg='Food allergy ullavar houseboat yathrayil sradhikenda karyangal. Diet nerathe ariyikku. Ee video save cheyyu.')

duo('fdd273', 'first_kerala_meal', 'B', 'balcony', 'ഹൗസ്ബോട്ടിൽ ഏതൊക്കെ \nസമയത്താണ് ഭക്ഷണം?', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് പാക്കേജിൽ ഏതൊക്കെ നേരത്തെ ഭക്ഷണമാണ് ഉൾപ്പെടുന്നത്?'), ('V', 'V', 'അമ്മൂ, ഓരോ ബോട്ടിലും പല രീതിയിലാണ്, അത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'സാധാരണയായി എന്തൊക്കെയാണ് ഉണ്ടാകാറുള്ളത്?'), ('V', 'wide', 'ചിലതിൽ ഉച്ചഭക്ഷണവും ചായയും മാത്രം ആയിരിക്കും, ചിലതിൽ മൂന്ന് നേരവും ഉണ്ടാകും.'), ('V', 'V', 'ചെക്ക് ഇൻ ചെയ്യുന്ന സമയം അനുസരിച്ച് മെനു വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'അപ്പോൾ ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ലിസ്റ്റ് ചോദിക്കാം.')],
 'ഭക്ഷണ സമയം \nനേരത്തെ ചോദിക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ ഏതൊക്കെ നേരത്തെ ഭക്ഷണം ലഭിക്കുമെന്ന് അറിയാമോ? ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Which meals are included in your houseboat trip? Confirm the timings before booking. Message for details.',
 cap_mg='Houseboat-il enthokke food kittum? Timings booking-nu munpu chodichu urappikkaam. Kooduthal ariyan message cheyyu.')

duo('fdd274', 'seafood_lover', 'A', 'canal', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടമുള്ളവർ \nഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ കൊഞ്ചും കക്കയും ഒക്കെ മെനുവിൽ ഉണ്ടാകുമോ?'), ('V', 'V', 'പ്രിയേ, സാധാരണ മെനുവിൽ ഇവ ഉണ്ടാകില്ല, സ്പെഷ്യൽ ആയി ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'അവിടെ ചെന്ന് പറഞ്ഞാൽ കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, സീഫുഡ് ഐറ്റംസ് വേണമെങ്കിൽ ബുക്കിംഗ് സമയത്ത് തന്നെ പറയണം.'), ('V', 'V', 'എക്സ്ട്രാ ഡിഷുകൾക്ക് എന്തൊക്കെ സൗകര്യമുണ്ടെന്ന് നേരത്തെ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടമുള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'സീഫുഡ് പ്രേമിയായ \nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ സ്പെഷ്യൽ സീഫുഡ് വേണോ? മെനു നേരത്തെ പ്ലാൻ ചെയ്യാൻ മറക്കരുത്. കടൽ വിഭവം ഇഷ്ടപ്പെടുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Want special seafood on your houseboat? Don't forget to plan the menu. Send this to a seafood lover.",
 cap_mg='Houseboat-il special seafood veno? Menu nerathe plan cheyyan marakkallu. Seafood ishtapeduunnavarkku ithu ayachu kodukku.')
