# honey: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd085', 'surprise_planner', 'A', 'balcony', 'സൂര്യൻ മറയുന്നത് കാണാൻ\nഏതാണ് നല്ല സമയം?', [('A', 'wide', 'വിവേക്, യാത്രയിൽ സൂര്യൻ മറയുന്ന കാഴ്ച കാണാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, ഏത് റൂട്ടിൽ പോകുമ്പോഴാണ് ഇത് കാണാൻ കഴിയുക?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും ബോട്ട് റൂട്ട് വ്യത്യാസപ്പെടും.'), ('V', 'wide', 'പോകുന്ന വഴി ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കുക.')],
 'സുന്ദര കാഴ്ചകൾക്ക്\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='കായലിലെ മനോഹരമായ വൈകുന്നേര കാഴ്ചകൾ കാണാൻ ഓപ്പറേറ്ററോട് റൂട്ടിനെക്കുറിച്ച് ചോദിക്കണം. കാലാവസ്ഥയും ദിവസവും അനുസരിച്ച് വഴികൾ മാറാറുണ്ട്. ഇങ്ങനെയുള്ള കാഴ്ചകൾ ഇഷ്ടമാണോ?',
 cap_en='To enjoy scenic evening views in the backwaters, ask your operator about the route beforehand. Does sunset on backwaters sound special to you?',
 cap_mg='Kayalile manoharamaaya vaikunnera kaazhchakal kaanaan operatorodu route-inekkurichu chodikkukayanu vendathu. Inganeyulla kaazhchakal ishtamaano?')

duo('hnd086', 'anniversary_couple', 'B', 'veranda', 'ബോട്ടിലെ റൂം എസി\nഎപ്പോഴാണ് ലഭിക്കുക?', [('A', 'wide', 'ബാലാ, മുറിയിൽ പകലും രാത്രിയും എസി ഉണ്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടിലും സമയം ഒരുപോലെയാണോ?'), ('A', 'A', 'എസി പ്രവർത്തിക്കുന്ന സമയം ഓപ്പറേറ്റർ നിർണ്ണയിക്കും.'), ('V', 'wide', 'സമയം വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'എസി സമയം\nഎഴുതി വാങ്ങൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടുകളിലെ എസി സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. യാത്രയ്ക്ക് മുൻപ് എസി സമയത്തെക്കുറിച്ച് ചോദിച്ച് വാട്ട്സ്ആപ്പിൽ വ്യക്തത വരുത്തുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='AC operating hours inside houseboat bedrooms vary by boat. Always clear AC timings with your operator over WhatsApp. Do you have any questions?',
 cap_mg='Boathouse roomil AC kittunna samayam oro boatilum vyathyasapattirikkum. Booking samayathu ithu chodichu manassilaakku. Ningalude samsayangal comment cheyyoo.')

duo('hnd087', 'budget_couple', 'B', 'canal', 'തിരക്കില്ലാത്ത ശാന്തമായ\nവഴികൾ എങ്ങനെ കാണാം?', [('A', 'wide', 'സുനിലേ, കായലിൽ ശാന്തമായ സ്ഥലങ്ങളിൽ പോകാൻ കഴിയുമോ?'), ('V', 'V', 'പ്രിയേ, എല്ലാ ബോട്ടും ഈ വഴിയിലൂടെയാണോ പോകുന്നത്?'), ('A', 'A', 'പോകുന്ന വഴികളും നിർത്തുന്ന സ്ഥലവും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'നിശ്ശബ്ദമായ റൂട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കുക.')],
 'ശാന്തമായ യാത്രയ്ക്ക്\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='കായൽ യാത്രയിൽ തിരക്കില്ലാത്ത ശാന്തമായ വഴികളിലൂടെ പോകാൻ ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കാം. ഓരോ ദിവസത്തെയും റൂട്ടുകൾ വ്യത്യാസപ്പെടാം. സമാധാനപരമായ യാത്രയാണോ നിങ്ങളും ആഗ്രഹിക്കുന്നത്?',
 cap_en='To enjoy peaceful backwater routes, ask your operator about quiet channels in advance. Routes can vary by day. Do you prefer quiet water routes?',
 cap_mg='Kayal yathrayil thirakkillaatha santhamaaya vazhikaliloode pokaan operatorodu munkootti chodikkuka. Samadhanaparamaaya yathrayaano ningalum aagrahikkunnathu?')
