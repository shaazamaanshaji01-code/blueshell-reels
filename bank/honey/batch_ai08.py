# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd036', 'newly_married', 'A', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ ഒരുമിച്ചുള്ള നിമിഷങ്ങൾ\nആഗ്രഹിക്കുന്നവർ അറിയാൻ.\nഇത് ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'ബൈജൂ, ഹണിമൂൺ യാത്രയിൽ വേറെ ആളുകൾ\nഉണ്ടാകുമോ എന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, മുഴുവൻ ബോട്ടും നിങ്ങൾക്ക് മാത്രമായി\nകിട്ടുമോ എന്ന് എങ്ങനെ അറിയാം?'), ('A', 'A', 'ബുകിംഗ് സമയത്ത് തന്നെ മുഴുവൻ ബോട്ട്\nആണോ എന്ന് ചോദിച്ചു ഉറപ്പിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി.\nയാത്ര കൂടുതൽ മനോഹരമാക്കൂ.')],
 'സ്വകാര്യത ഉറപ്പാക്കാൻ\nമുൻകൂട്ടി ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ വേറെ ആൾക്കാർ ഉണ്ടാകുമോ എന്ന് സംശയമുണ്ടോ? മുഴുവൻ ബോട്ട് ആണോ എന്ന് ആദ്യം തന്നെ ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുന്നത് എപ്പോഴും സുരക്ഷിതമാണ്. ഹണിമൂൺ യാത്ര കൂടുതൽ മനോഹരമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Confused about privacy on a honeymoon boat trip? Always check if the full boat is for you. Get details confirmed on WhatsApp before the trip. Share this with someone planning their trip.',
 cap_mg='ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത വേണോ? മുഴുവൻ ബോട്ട് ആണോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.')

duo('hnd037', 'surprise_planner', 'B', 'hotellobby', 'കേക്ക് മുറിക്കാൻ പ്ലാൻ\nചെയ്തിട്ടുണ്ടോ?\nഇത് അറിഞ്ഞിരിക്കുക.', [('A', 'wide', 'ജെയ്സൺ, സർപ്രൈസ് കേക്ക് ബോട്ടിൽ ലഭിക്കുമോ\nഎന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'നീതൂ, എല്ലാ ബോട്ടിലും കേക്ക് നൽകാൻ\nസാധിക്കണമെന്നില്ല.'), ('A', 'A', 'ഓപ്പറേറ്റർ കേക്ക് ഒരുക്കാറുണ്ടോ\nഎന്ന് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'വ്യക്തമായ മറുപടി\nവാട്സാപ്പിൽ വാങ്ങുക.')],
 'സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ\nമുൻകൂട്ടി ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='സർപ്രൈസ് കേക്ക് ബോട്ടിൽ ലഭിക്കുമോ എന്ന് പലരും ചോദിക്കാറുണ്ട്. എല്ലാ ബോട്ടിലും ഇത് ലഭ്യമാകണമെന്നില്ല. ഓപ്പറേറ്റർ കേക്ക് ഒരുക്കാറുണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Planning a surprise cake on the boat? Check if the operator arranges it in advance. Always get the confirmation on WhatsApp. Send this to someone planning a surprise.',
 cap_mg='സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ബോട്ടിൽ ഇത് ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.')

duo('hnd039', 'nri_couple', 'B', 'balcony', 'സൂര്യൻ മറയുന്ന കാഴ്ച\nകാണാൻ പറ്റിയ സമയം\nഎപ്പോഴാണ്?', [('A', 'wide', 'വിവേക്, വെള്ളത്തിന് മുകളിലെ സൂര്യാസ്തമയം\nകാണാൻ പലർക്കും ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'അമ്മൂ, കൃത്യം എപ്പോഴാണ് ഈ\nകാഴ്ച കാണാൻ കഴിയുക?'), ('A', 'A', 'യാത്രാ സമയക്രമം അനുസരിച്ച്\nഇത് മാറാറുണ്ട്.'), ('V', 'wide', 'സമയം ചോദിച്ച്\nഉറപ്പുവരുത്തുക.')],
 'സൂര്യൻ മറയുന്ന കാഴ്ച\nശ്രദ്ധയോടെ ആസ്വദിക്കൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='വെള്ളത്തിന് മുകളിലെ സൂര്യാസ്തമയം കാണാൻ ആഗ്രഹമില്ലാത്തവർ ആരാണ്? എന്നാൽ യാത്രാ സമയക്രമം അനുസരിച്ച് ഇത് മാറാറുണ്ട്. കൃത്യമായ സമയം ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Want to catch the sunset on the water? The timing can vary based on the cruise schedule. Always check with the operator in advance.',
 cap_mg='സൂര്യൻ മറയുന്ന കാഴ്ച കാണാൻ ആഗ്രഹമുണ്ടോ? സമയക്രമം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.')

duo('hnd042', 'surprise_planner', 'A', 'jetty', 'യാത്രയിൽ ശാന്തമായ\nനിമിഷങ്ങൾ വേണോ?\nഇത് അറിയുക.', [('A', 'wide', 'അജ്മലേ, തിരക്കില്ലാതെ ശാന്തമായി\nഇരിക്കാൻ പറ്റുുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ട് നിർത്തുന്ന സ്ഥലങ്ങൾ\nവ്യത്യസ്തമായിരിക്കാം.'), ('A', 'A', 'ശാന്തമായ സ്ഥലങ്ങളിൽ\nനിൽക്കാൻ പറ്റുുമോ?'), ('V', 'wide', 'ഇക്കാര്യം ഓപ്പറേറ്ററോട്\nചോദിക്കുക.')],
 'ശാന്തമായ നിമിഷങ്ങൾക്കായി\nമുൻകൂട്ടി ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='യാത്രയിൽ ശാന്തമായ നിമിഷങ്ങൾ ആഗ്രഹിക്കുന്നുണ്ടോ? ബോട്ട് നിർത്തുന്ന സ്ഥലങ്ങളെക്കുറിച്ച് ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ ഇപ്പോൾ തന്നെ നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Looking for quiet moments during the trip? Ask about the peaceful stops in advance. Send this reel to your friend who is planning a trip.',
 cap_mg='യാത്രയിൽ ശാന്തമായ നിമിഷങ്ങൾ വേണോ? ബോട്ട് നിർത്തുന്ന സ്ഥലങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.')

