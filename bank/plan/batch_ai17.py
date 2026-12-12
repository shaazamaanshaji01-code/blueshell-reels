# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld083', 'airport_arrival', 'B', 'balcony', 'എയർപോർട്ടിൽ നിന്നും നേരെ\nബോട്ട് ജെട്ടിയിലേക്ക് പോകാവോ?', [('A', 'wide', 'വിവേക്, നെടുമ്പാശ്ശേരിയിൽ ഇറങ്ങി നേരെ ആലപ്പുഴയ്ക്ക് തിരിക്കാൻ നോക്കുകയാണ്.'), ('V', 'V', 'അമ്മൂ, ട്രാഫിക്കും ചെക്ക് ഇൻ സമയവും നോക്കിയിട്ടാണോ പ്ലാൻ ചെയ്തത്?'), ('A', 'A', 'എയർപോർട്ടിൽ നിന്ന് 85 കിലോമീറ്ററോളം ദൂരമുണ്ട്. ട്രാഫിക് അനുസരിച്ച് സമയം മാറും.'), ('V', 'wide', 'സമയം മുൻകൂട്ടി കണക്കാക്കി ചെക്ക് ഇൻ സമയം വാട്സ്ആപ്പിൽ ഉറപ്പാക്കൂ.')],
 'എയർപോർട്ട് യാത്രക്കാർ\nകൃത്യമായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='നെടുമ്പാശ്ശേരി എയർപോർട്ടിൽ നിന്ന് ആലപ്പുഴയിലേക്ക് എത്തുമ്പോൾ ട്രാഫിക്കും സമയവും ശ്രദ്ധിക്കണം. ചെക്ക് ഇൻ സമയത്തിന് കൃത്യമായി എത്താൻ മുൻകൂട്ടി വിവരങ്ങൾ ചോദിച്ചറിയാം. നിങ്ങളുടെ യാത്രാ പ്ലാൻ എങ്ങനെയെന്നാണ്?',
 cap_en='Travelling from Cochin Airport to Alappuzha needs proper timing plan. Ensure to check check-in time details on WhatsApp. How are you planning your trip?',
 cap_mg='Nedumbassery airportil ninnu Alappuzha ethumbol time mindil vekanam. Check-in time clear aayi WhatsAppil choodichu manassilaakku. Ningalude travel plan enganeyaanu?')

duo('pld085', 'nri_family', 'A', 'home', 'നാട്ടിൽ എത്തുമ്പോൾ\nനേരെ ബോട്ട് യാത്രയോ?', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്നും എത്തിയ ഉടനെ കുടുംബവുമായി ആലപ്പുഴയ്ക്ക് പോകണം.'), ('V', 'V', 'സ്നേഹേ, കൂടെയുള്ള ലഗ്ഗേജും യാത്രയുടെ ക്ഷീണവും കണക്കിലെടുത്തോ?'), ('A', 'A', 'ബോട്ടിൽ കയറുന്നതിന് മുൻപ് ഒരു രാത്രി റൂം എടുക്കുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'റെസ്റ്റ് എടുത്ത ശേഷം യാത്ര തുടങ്ങിയാൽ കൂടുതൽ സന്തോഷിക്കാം.')],
 'നാട്ടിൽ എത്തുന്ന\nപ്രവാസി സുഹൃത്തിന് അയക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിലേക്ക് വരുന്ന ഗൾഫ് മലയാളി സുഹൃത്തുക്കൾ ലഗ്ഗേജും ക്ഷീണവും ഒഴിവാക്കാൻ ബോട്ട് യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് നന്നായിരിക്കും. ഇത് നാട്ടിൽ വരുന്ന നിങ്ങളുടെ പ്രവാസി സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='NRIs planning a houseboat trip straight after landing should consider taking a stay beforehand for rest and luggage handling. Send this to your friend coming from abroad.',
 cap_mg='Naattil varunna NRI friends boat yatrakku munpu oru night stay plan cheyyunnathu nalla aayirikkum. Ithu naattil varunna ninte pravasi suhruthinu ayakkoo.')

duo('pld086', 'multi_day_kerala', 'A', 'homestay', 'കേരള യാത്രയിൽ\nആലപ്പുഴ എപ്പോൾ ചേർക്കണം?', [('A', 'wide', 'ജോമോനേ, കേരളം മുഴുവൻ ചുറ്റിക്കാണുന്ന പ്ലാനിലാണ്. ബോട്ട് എന്ന് കയറണം?'), ('V', 'V', 'ടീനേ, ചെക്ക് ഇൻ ചെക്ക് ഔട്ട് സമയങ്ങൾ വ്യക്തമായി മനസ്സിലാക്കിയിട്ടുണ്ടോ?'), ('A', 'A', 'ബോട്ടുകളുടെ സമയക്രമം വ്യത്യാസപ്പെടാം. അതനുസരിച്ച് റൂട്ട് പ്ലാൻ ചെയ്യണം.'), ('V', 'wide', 'വിവരങ്ങൾ മുൻകൂട്ടി വാട്സ്ആപ്പിൽ വാങ്ങി ട്രിപ്പ് പ്ലാൻ ചെയ്യൂ.')],
 'യാത്രാ സമയം\nവ്യക്തമായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='കേരള ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ട് ചെക്ക് ഇൻ സമയത്തിന് അനുസരിച്ച് ആലപ്പുഴ സന്ദർശനം ഉൾപ്പെടുത്തുക. സമയ വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയാം. നിങ്ങളുടെ കേരള ട്രിപ്പ് പ്ലാൻ ചെയ്തോ?',
 cap_en='When planning a multi-day Kerala tour, schedule Alappuzha according to check-in times. Always ask and clarify rules beforehand. Have you set your itinerary?',
 cap_mg='Kerala trip plan cheyyumpol boat timing anusarichu Alappuzha itinerary set cheyyoo. Clear information WhatsAppil choodichu ariyo. Ningal plan cheitho?')

duo('pld087', 'train_arrival', 'B', 'veranda', 'ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ\nഇറങ്ങിയാൽ ഉടൻ പുറപ്പെടാമോ?', [('A', 'wide', 'ബാലാ, രാവിലെ ട്രെയിൻ ഇറങ്ങി നേരെ ജെട്ടിയിലേക്ക് പോകാനാണ് പ്ലാൻ.'), ('V', 'V', 'ശാന്തേ, കൂടെയുള്ള വലിയ ലഗ്ഗേജുകൾ എവിടെ വെക്കുമെന്ന് ആലോചിച്ചോ?'), ('A', 'A', 'ബോട്ട് യാത്രയ്ക്ക് മുൻപ് അല്ലെങ്കിൽ ശേഷം റൂം എടുക്കുന്നത് എളുപ്പമാകും.'), ('V', 'wide', 'ലഗ്ഗേജ് സുരക്ഷിതമാക്കി സമാധാനമായി യാത്ര ആസ്വദിക്കൂ.')],
 'ലഗ്ഗേജ് പ്ലാനിംഗ്\nതെറ്റിക്കാതെ നോക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ട്രെയിൻ മാർഗ്ഗം എത്തുന്നവർ വലിയ ലഗ്ഗേജുകൾ ഉള്ളപ്പോൾ യാത്ര എങ്ങനെ പ്ലാൻ ചെയ്യണമെന്ന് ശ്രദ്ധിക്കണം. ഒരു മുൻകൂട്ടിയുള്ള സ്റ്റേ ലഗ്ഗേജ് സൂക്ഷിക്കാൻ സഹായിക്കും. നിങ്ങൾ എങ്ങനെയാണ് പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='Arriving by train with heavy luggage? Consider booking a room before or after your cruise for easy handling. How do you plan to handle luggage?',
 cap_mg='Trainil ethumbol luggage ethu reethiyil manage cheyyum? Boat yatrakku munpo seshamo stay edukkunnathu helpful aakum. Ningal enganeyaanu plan cheyyunnathu?')
