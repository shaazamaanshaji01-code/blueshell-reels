# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld089', 'out_of_state', 'B', 'balcony', 'മറ്റ് സംസ്ഥാനങ്ങളിൽ\nനിന്ന് വരുമ്പോൾ\nഇത് ശ്രദ്ധിക്കാറുണ്ടോ?', [('A', 'wide', 'വിവേക്, ദൂരസ്ഥലങ്ങളിൽ നിന്ന് വരുമ്പോൾ ലഗ്ഗേജ് സൂക്ഷിക്കാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'അമ്മൂ, ബോട്ടിന് മുൻപോ ശേഷമോ ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് നന്നായിരിക്കും.'), ('A', 'A', 'റൂട്ട് സമയം ലഗ്ഗേജ് വിവരങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കാമല്ലോ.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ എഴുതി വാങ്ങുന്നത് യാത്ര എളുപ്പമാക്കും.')],
 'അന്യസംസ്ഥാന യാത്രക്കാർ\nസ്റ്റേ കൂടി പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='കേരളത്തിന് പുറത്തുനിന്ന് ആലപ്പുഴയിലേക്ക് വരുന്നവർ ലഗ്ഗേജും യാത്രാസമയവും മുൻകൂട്ടി പ്ലാൻ ചെയ്യുന്നത് സൗകര്യപ്രദമായിരിക്കും. ആവശ്യമെങ്കിൽ ബോട്ട് യാത്രയ്ക്ക് മുൻപോ ശേഷമോ ഒരു രാത്രി സ്റ്റേ കരുതാം. റൂട്ടും സമയവും വാട്സ്ആപ്പിൽ ചോദിച്ചറിയൂ. ഈ വിവരങ്ങൾ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു നൽകൂ.',
 cap_en="Travelers coming from other states should plan their luggage and arrival schedules in advance. Adding a night's stay before or after the cruise can make the trip stress-free. Always confirm routes and timings on WhatsApp. Send this to a friend planning a Kerala trip.",
 cap_mg='Keralathinu purathu ninnum varunnavar luggage-um travel time-um munkootti plan cheyyunnath nallathanu. Avashyamenkil boat-inu munpo sheshamo stay plan cheyyam. Details WhatsApp-il chodhichu urappaakkuk. Ee video ningalude suhruthinu ayachu nalkoo.')

duo('pld090', 'nri_family', 'B', 'home', 'ആലപ്പുഴയിൽ\nറെയിൽവേ സ്റ്റേഷൻ\nഉണ്ടോ?', [('A', 'wide', 'അരുണേ, ആലപ്പുഴയിൽ ട്രെയിൻ മാർഗ്ഗം നേരിട്ട് എത്താൻ സാധിക്കുമോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ആലപ്പുഴയിൽ സ്വന്തമായി റെയിൽവേ സ്റ്റേഷൻ ഉണ്ട്.'), ('A', 'A', 'എന്നാൽ ട്രെയിൻ ഇറങ്ങി ലഗ്ഗേജുമായി പോകുന്നത് പ്ലാൻ ചെയ്യണം.'), ('V', 'wide', 'എത്തിച്ചേരുന്ന സമയം അനുസരിച്ച് ബോട്ട് സമയം ഉറപ്പാക്കണം.')],
 'ട്രെയിൻ മാർഗ്ഗം വരുമ്പോൾ\nസമയം മുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ സ്വന്തമായി റെയിൽവേ സ്റ്റേഷൻ സൗകര്യമുണ്ട്. ട്രെയിൻ മാർഗ്ഗം എത്തുന്നവർ ചെക്ക് ഇൻ സമയവും ലഗ്ഗേജ് പ്ലാനിംഗും മുൻകൂട്ടി മനസ്സിലാക്കുന്നത് നന്നായിരിക്കും. ഓരോ ബോട്ടുകളുടെയും സമയക്രമങ്ങൾ വ്യത്യാസപ്പെടാം. ട്രെയിൻ വഴിയാണോ നിങ്ങൾ ആലപ്പുഴയിലേക്ക് വരാറുള്ളത്?',
 cap_en='Alappuzha has its own railway station making train travel convenient. However, plan your luggage and arrival timings carefully according to your houseboat schedule. Timings can vary between operators. Do you prefer traveling by train for your backwater trips?',
 cap_mg='Alappuzha-yil swanthamayi railway station und. Train vazhi varunnavar check-in samayavum luggage planning-um munkootti manassilaakkuka. Timings maran sadhyatha und. Ningal train-il aano Alappuzha-yil ethaarullath?')

duo('pld091', 'train_arrival', 'A', 'jetty', 'ചെക്ക് ഇൻ\nസമയങ്ങൾ എല്ലാ\nബോട്ടിലും ഒരുപോലെയാണോ?', [('A', 'wide', 'അജ്മലേ, എല്ലാ ഹൗസ് ബോട്ടുകളിലും ചെക്ക് ഇൻ സമയം ഒന്നാണോ?'), ('V', 'V', 'ഫാത്തിമാ, അല്ല, ചെക്ക് ഇൻ സമയവും റൂട്ടും ബോട്ടുകൾക്കനുസരിച്ച് മാറും.'), ('A', 'A', 'കൃത്യമായ വിവരങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'ലിഖിതമായി വിവരങ്ങൾ വാങ്ങുന്നത് സംശയങ്ങൾ ഒഴിവാക്കും.')],
 'സമയവും വിവരങ്ങളും\nവാട്സ്ആപ്പിൽ എഴുതി വാങ്ങൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഹൗസ് ബോട്ടുകളുടെ ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങളും ക്രൂയിസിംഗ് സമയങ്ങളും ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറാം. അതിനാൽ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ തന്നെ എല്ലാ വിവരങ്ങളും വാട്സ്ആപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക. ബോട്ട് യാത്രയ്ക്കായി മുൻകൂട്ടി വിവരങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en='Check-in, check-out, and cruising hours vary by boat and day. Never assume fixed timings for your trip. Always get clear details in writing via WhatsApp before confirming. Do you get your travel itinerary confirmed in writing?',
 cap_mg='Houseboat-ukalude check-in, check-out timings maaraarund. Athukond travel plan cheyyumbol ella details-um WhatsApp-il chodhichu manassilaakkuka. Ningal munkootti details chodhichu urappaakkaarundho?')

duo('pld092', 'multi_day_kerala', 'A', 'veranda', 'എസി പ്രവർത്തിക്കുന്ന\nസമയം എങ്ങനെ\nമനസ്സിലാക്കാം?', [('A', 'wide', 'ബാലാ, ഹൗസ് ബോട്ടിൽ എസി രാത്രി മുഴുവൻ ലഭിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എസി സമയം വാട്സ്ആപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'വിവരങ്ങൾ നേരത്തെ വ്യക്തമാക്കുന്നത് യാത്ര സുഖകരമാക്കും.')],
 'എസി സമയം\nവാട്സ്ആപ്പിൽ ചോദിച്ചറിയൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഹൗസ് ബോട്ടുകളിലെ എസി പ്രവർത്തന സമയവും ബെഡ്\u200cറൂം സൗകര്യങ്ങളും ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെട്ടിരിക്കും. അതിനാൽ നിങ്ങളുടെ ആവശ്യാനുസരണമുള്ള എസി സമയം മുൻകൂട്ടി വാട്സ്ആപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക. ഹൗസ് ബോട്ട് ബുക്കിംഗിൽ എസി സമയം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='AC hours and room amenities vary across different houseboats. Always clarify the exact AC operational hours on WhatsApp while planning your trip. Do you check the AC timings before finalizing your houseboat plan?',
 cap_mg='Houseboat-ukalile AC samayam oro boat-ilum maaraam. Athukond avashyamulla AC hours munkootti WhatsApp-il chodhichu manassilaakkuka. Ningal AC timings chodhichu manassilaakkaarundho?')

duo('pld093', 'nri_family', 'B', 'hotellobby', 'യാത്രയിൽ റൂട്ട്\nഎങ്ങനെ മുൻകൂട്ടി\nഅറിയാൻ സാധിക്കും?', [('A', 'wide', 'ജെയ്സൺ, ഹൗസ് ബോട്ടിന്റെ യാത്രാ റൂട്ട് മുൻകൂട്ടി അറിയാൻ കഴിയുമോ?'), ('V', 'V', 'നീതൂ, റൂട്ടും ക്രൂയിസിംഗ് സമയവും ഓരോ ബോട്ടിനും മാറ്റമുണ്ടാകാം.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പ് വരുത്താം.'), ('V', 'wide', 'വിവരങ്ങൾ വ്യക്തമായി അറിഞ്ഞ് യാത്ര പ്ലാൻ ചെയ്യാം.')],
 'റൂട്ടും സമയവും\nമെസ്സേജിലൂടെ ചോദിച്ചറിയൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ഹൗസ് ബോട്ട് യാത്രയിലെ റൂട്ടുകളും ക്രൂയിസിംഗ് സമയങ്ങളും ദിവസങ്ങൾക്കും ബോട്ടുകൾക്കും അനുസരിച്ച് വ്യത്യാസപ്പെടാം. വാട്സ്ആപ്പിലൂടെ വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുന്നത് കൃത്യത ഉറപ്പാക്കും. ബോട്ട് യാത്രയിലെ റൂട്ടുകളെ കുറിച്ച് മുൻകൂട്ടി അന്വേഷിക്കാറുണ്ടോ?',
 cap_en='Cruising routes and hours are not fixed and vary depending on the boat and date. Make sure to get complete route clarity in writing over WhatsApp before your trip. Do you ask about the cruising route in advance?',
 cap_mg='Houseboat-ile route-um cruising hours-um oro boat-inum maaraam. WhatsApp-il details chodhichu urappaakkunnath nallathanu. Ningal route-ine kurichu munkootti chodhikaarundho?')

duo('plt094', 'airport_arrival', 'A', 'houseboat', '3 കാര്യം:\nആലപ്പുഴ പ്ലാനിംഗിൽ\nഅറിയേണ്ടവ', [('A', 'wide', 'ബൈജൂ, ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാന 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ലക്ഷ്മീ, എയർപോർട്ട് ദൂരവും ട്രാഫിക്കും അനുസരിച്ച് സമയം പ്ലാൻ ചെയ്യുക.'), ('A', 'A', 'ചെക്ക് ഇൻ സമയവും എസി സമയവും വാട്സ്ആപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'ആവശ്യമെങ്കിൽ ബോട്ടിന് മുൻപ് ഒരു രാത്രി സ്റ്റേ കരുതുക.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nയാത്ര സന്തോഷകരമാക്കും', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഓർക്കേണ്ട 3 കാര്യങ്ങൾ: 1. എയർപോർട്ടിൽ നിന്നുള്ള ദൂരവും ട്രാഫിക്കും കണക്കാക്കി സമയം പ്ലാൻ ചെയ്യുക. 2. എസി സമയവും ചെക്ക് ഇൻ സമയവും വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. 3. യാത്രാ ക്ഷീണം ഒഴിവാക്കാൻ ഒരു രാത്രി സ്റ്റേ കരുതുക. ഈ ടിപ്പുകൾ ഉപകാരപ്പെട്ടോ?',
 cap_en="3 crucial tips for planning your Alappuzha trip: 1. Consider airport distance and traffic for timing. 2. Confirm check-in and AC hours on WhatsApp. 3. Consider a night's stay to avoid travel fatigue. Did you find these tips helpful?",
 cap_mg='Alappuzha trip plan cheyyumbol orkkendha 3 kaaryangal: 1. Airport distance-um traffic-um nokki samayam plan cheyya. 2. AC timings-um check-in-um WhatsApp-il chodhika. 3. Travel fatigue ozhivakkan stay plan cheyya. Ee tips upakaara pettudho?')

