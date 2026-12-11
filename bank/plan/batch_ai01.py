# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld001', 'airport_arrival', 'A', 'railway', 'കൊച്ചി എയർപോർട്ടിൽ നിന്ന്\nആലപ്പുഴയിലേക്ക് എങ്ങനെ എത്താം?', [('A', 'wide', 'ദിനേശേ, എയർപോർട്ടിൽ ഇറങ്ങി നേരെ ആലപ്പുഴ ബോട്ട് ജെട്ടിയിലേക്ക് പോയാൽ മതിയോ?'), ('V', 'V', 'ഷീബേ, സമയം ഒരുപാട് എടുക്കും. ട്രാഫിക് അനുസരിച്ച് യാത്രാസമയം മാറും.'), ('A', 'A', 'നെഹ്റു ട്രോഫി വേദിയിലേക്ക് എയർപോർട്ടിൽ നിന്ന് ഏകദേശം 85 കിലോമീറ്ററുണ്ട്.'), ('V', 'wide', 'നേരത്തെ എത്തി എസി ട്രെയിനോ ടാക്സിയോ വഴി ആലപ്പുഴയിൽ എത്തുന്നതാണ് നല്ലത്.')],
 'എയർപോർട്ട് യാത്ര\nകൃത്യമായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='കൊച്ചി എയർപോർട്ടിൽ നിന്ന് ആലപ്പുഴ ബോട്ട് ജെട്ടിയിലേക്ക് എത്തുമ്പോൾ ട്രാഫിക് ശ്രദ്ധിക്കണം. ഏകദേശം 85 കിലോമീറ്റർ ദൂരമുള്ളതിനാൽ സമയബന്ധിതമായി യാത്ര പ്ലാൻ ചെയ്യുക. നിങ്ങളുടെ യാത്ര എങ്ങനെയാണ് പ്ലാൻ ചെയ്തിരിക്കുന്നത്?',
 cap_en='Keep traffic in mind when traveling from Cochin airport to Alappuzha jetty. As it is around 85 km away, plan your timing carefully. How are you planning your transfer?',
 cap_mg='Kochi airportil ninnu Alappuzhayilekku ethumbol traffic shraddhikkanam. 85 km dooram ullathinal samayam munkootti plan cheyyu. Ningalute yathra enganeyanu plan cheythittullath?')

duo('pld003', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ ഇറങ്ങി നേരെ\nബോട്ടിലേക്ക് കയറാമെന്നാണോ?', [('A', 'wide', 'ദിനേശേ, ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ ഇറങ്ങിയാൽ ഉടൻ ബോട്ടിൽ കയറാമോ?'), ('V', 'V', 'ഷീബേ, ചെക്ക് ഇൻ സമയത്തിന് മുമ്പ് എത്തിയാൽ കാത്തിരിക്കേണ്ടി വരും.'), ('A', 'A', 'ബോട്ടിന്റെ ചെക്ക് ഇൻ സമയം വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കണം.'), ('V', 'wide', 'സ്റ്റേഷനിൽ നിന്ന് ജെട്ടിയിലേക്കുള്ള സമയവും മുൻകൂട്ടി കൂട്ടുക.')],
 'ചെക്ക് ഇൻ സമയം\nമെസ്സേജിൽ വാങ്ങി ഉറപ്പിക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ എത്തുന്ന സമയം ബോട്ടിന്റെ ചെക്ക് ഇൻ സമയവുമായി ഒത്തുനോക്കണം. കൃത്യമായ സമയം വാട്സ്ആപ്പിൽ മെസ്സേജായി വാങ്ങി വെക്കുക. നിങ്ങളുടെ സമയം ഉറപ്പിച്ചോ?',
 cap_en='Check your train arrival time against the houseboat check-in time. Always get the exact check-in schedule written via WhatsApp message. Have you confirmed your timing?',
 cap_mg='Alappuzha railway stationil ethunna samayam boatinte check in samayamayi check cheyyanam. Krukthyamaya samayam WhatsAppil vaangi vekkuka. Ningalute samayam urappichoo?')

duo('pld004', 'multi_day_kerala', 'B', 'homestay', 'എസി സമയം മുൻകൂട്ടി\nപറഞ്ഞുറപ്പിക്കാൻ മറന്നോ?', [('A', 'wide', 'ജോമോനേ, ഹൗസ്ബോട്ടിൽ രാത്രി മുഴുവൻ എസി പ്രവർത്തിക്കുമോ?'), ('V', 'V', 'ടീനേ, എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിനും ദിവസത്തിനും വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'ഉച്ചയ്ക്ക് എസി വേണമെങ്കിൽ അത് മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് സുരക്ഷിതം.')],
 'എസി സമയങ്ങൾ\nഎഴുതി വാങ്ങി ഉറപ്പാക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകളിലെ എസി പ്രവർത്തന സമയം ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് വ്യത്യാസപ്പെടാം. മുൻകൂട്ടി ചോദിച്ച് കാര്യങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക. നിങ്ങൾ എസി സമയം ചോദിച്ചിരുന്നോ?',
 cap_en='AC operational hours in houseboats vary by boat and day. Ask in advance and get the details confirmed in writing on WhatsApp. Did you ask about AC timings?',
 cap_mg='Houseboatukalile AC samayam oro boatinum vyathyasappadam. Munkootti chodichu karyangal WhatsAppil ezhuthi vaanguka. Ningal AC samayam chodichirunno?')

duo('pld005', 'out_of_state', 'B', 'jetty', 'ലഗ്ഗേജ് മുഴുവൻ ബോട്ടിൽ\nകയറ്റാൻ ബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'അജ്മലേ, ഒരുപാട് പെട്ടികളും ലഗ്ഗേജുമായി ഹൗസ്ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, വലിയ ലഗ്ഗേജുകൾ ബോട്ടിൽ സൂക്ഷിക്കാൻ പരിമിതമായ സ്ഥലമേ ഉണ്ടാകൂ.'), ('A', 'A', 'ആവശ്യമുള്ള സാധനങ്ങൾ മാത്രം ചെറിയ ബാഗിലാക്കി എടുക്കുന്നതാണ് നല്ലത്.'), ('V', 'wide', 'ബാക്കി ലഗ്ഗേജ് ഹോട്ടലിലോ ക്ലോക്ക് റൂമിലോ സൂക്ഷിക്കാം.')],
 'ചെറിയ ബാഗുകൾ ഉപയോഗിച്ച്\nയാത്ര എളുപ്പമാക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രകളിൽ വലിയ ലഗ്ഗേജുകൾ ഒഴിവാക്കുന്നതാണ് ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാൻ നല്ലത്. ആവശ്യമുള്ളവ മാത്രം ചെറിയ ബാഗുകളിൽ കരുതുക. യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുമായി ഇത് പങ്കുവെക്കൂ.',
 cap_en='It is best to avoid heavy luggage during houseboat trips to save space. Carry only essentials in smaller bags. Share this tip with friends planning a trip.',
 cap_mg='Houseboat yathrayil valiya luggage ozhivakkunnathannu nallath. Avashyamullava mathram cheriya bagukalil karuthuka. Yathra plan cheyyunna suhruthinayachu kodukkoo.')

duo('pld006', 'out_of_state', 'A', 'sunset', 'രണ്ട് കുടുംബങ്ങൾക്ക്\nഒരു ബോട്ട് മതിയോ?', [('A', 'wide', 'ലിജോ, രണ്ട് കുടുംബങ്ങൾക്ക് ഒരു ബോട്ടിൽ ഒരുമിച്ച് യാത്ര ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, മുറികളുടെ എണ്ണവും ആൾക്കാരുടെ പരിധിയും ഓരോ ബോട്ടിനും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'മുറികളുടെ ശേഷി മുൻകൂട്ടി ചോദിച്ച് വാട്സ്ആപ്പിൽ മെസ്സേജായി ഉറപ്പാക്കണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിംഗ് യാത്ര കൂടുതൽ ആനന്ദകരമാക്കും.')],
 'ബെഡ്റൂം ശേഷി\nമെസ്സേജിൽ ഉറപ്പുവരുത്തൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടുകളിലെ ബെഡ്റൂമുകളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും ബോട്ട് അനുസരിച്ച് മാറും. ബുക്കിംഗിന് മുമ്പ് ഇവ ചോദിച്ച് മെസ്സേജിൽ ഉറപ്പാക്കുക. നിങ്ങളുടെ ഗസ്റ്റ് ലിസ്റ്റ് ഉറപ്പിച്ചോ?',
 cap_en='The number of bedrooms and guest limits vary by houseboat. Always ask and confirm these details in writing via WhatsApp before booking. Have you finalized your guest list?',
 cap_mg='Houseboatukalile bedroom ennavum guest limitum maaram. Bookinginu munpu ivayokke chodichu messageil urappakkuka. Ningalute guest list urappichoo?')

