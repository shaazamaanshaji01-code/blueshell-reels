# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld158', 'airport_arrival', 'B', 'hotellobby', 'കൊച്ചി എയർപോർട്ടിൽ ഇറങ്ങിയാൽ\nആലപ്പുഴ എത്തോ?', [('A', 'wide', 'ജെയ്സൺ, കൊച്ചി എയർപോർട്ടിൽ ഇറങ്ങിയാൽ ആലപ്പുഴ എങ്ങനെ എത്താൻ പറ്റും?'), ('V', 'V', 'നീതൂ, എയർപോർട്ടിൽ നിന്ന് ഏകദേശം 85 കിലോമീറ്റർ ദൂരമുണ്ട് ആലപ്പുഴയ്ക്ക്.'), ('A', 'A', 'ടാക്സി ആണോ അതോ ട്രെയിൻ സൗകര്യമുണ്ടോ?'), ('V', 'wide', 'ടാക്സി വിളിക്കാം, അല്ലെങ്കിൽ അങ്കമാലി സ്റ്റേഷനിൽ പോയി ട്രെയിനും കയറാം.'), ('V', 'V', 'റോഡ് ട്രാഫിക് അനുസരിച്ച് സമയം മാറുമെന്നത് മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം.'), ('A', 'wide', 'എന്നാൽ ബോട്ടിലെ ചെക്കിൻ സമയത്തിന് അനുസരിച്ച് വണ്ടിയെടുക്കാം.')],
 'എയർപോർട്ട് റൂട്ട് വ്യക്തമായി\nപ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='കൊച്ചി എയർപോർട്ടിൽ നിന്ന് ആലപ്പുഴ എത്തിച്ചേരാൻ ടാക്സിയോ ട്രെയിനോ ഉപയോഗിക്കാം. ഏകദേശം 85 കിലോമീറ്റർ ദൂരമുള്ളതിനാൽ ട്രാഫിക് സമയം കൂടി കണക്കാക്കി വേണം ഹൗസ്ബോട്ട് ചെക്കിൻ പ്ലാൻ ചെയ്യാൻ. നിങ്ങളുടെ യാത്ര എപ്പോഴാണ്?',
 cap_en='You can reach Alleppey from Cochin International Airport by taxi or train. Consider traffic conditions as the distance is around 85 km before fixing your houseboat check-in time. Planning a trip soon?',
 cap_mg='Kochi airport-il ninnu Alleppey ethann taxi-yo train-o use cheyyam. Traffic samayam orthu vechu venam houseboat check-in plan cheyyaan. Ningalude yaathra eppozhaannu?')

duo('pld159', 'out_of_state', 'B', 'railway', 'തമിഴ്\u200cനാട്ടിൽ നിന്ന് വരുമ്പോൾ\nഇത് ശ്രദ്ധിക്കാറുണ്ടോ?', [('A', 'wide', 'ദിനേശേ, തമിഴ്\u200cനാട്ടിൽ നിന്ന് ബസ്സിൽ വരുമ്പോൾ ബോട്ട് സമയം തെറ്റുമോ?'), ('V', 'V', 'ഷീബേ, ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷനും പ്രധാന ബസ് സ്റ്റാൻഡുമുണ്ട്.'), ('A', 'A', 'വരുന്ന ദിവസം തന്നെ ബോട്ട് കയറാൻ കഴിയുമോ?'), ('V', 'wide', 'യാത്രാ ക്ഷീണം ഒഴിവാക്കാൻ ഒരു രാത്രി സ്റ്റേ മുൻപേ പ്ലാൻ ചെയ്യുന്നതാണ് നല്ലത്.'), ('V', 'V', 'എസി സമയവും ബോട്ട് ചെക്കിൻ സമയവും വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'എന്നാൽ മുൻകൂട്ടി എല്ലാം എഴുതി വാങ്ങി കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'അയൽസംസ്ഥാന യാത്രക്കാർക്കായി\nഈ ടിപ്പ് അയക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='തമിഴ്\u200cനാട്ടിൽ നിന്നും കർണാടകയിൽ നിന്നും ആലപ്പുഴയിലേക്ക് വരുന്നവർ റെയിൽവേ സ്റ്റേഷനും ബസ് മാർഗ്ഗവും ഉപയോഗിക്കാറുണ്ട്. കായൽ യാത്രയ്ക്ക് മുൻപ് സമയം കൃത്യമായി ബോട്ട് ഓപ്പറേറ്ററോട് വാട്ട്സ്ആപ്പിൽ ഉറപ്പാക്കുക. ഈ പോസ്റ്റ് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Travelers coming from neighboring states like Tamil Nadu can reach Alappuzha by train or bus. Always confirm check-in times and AC timings on WhatsApp before starting. Send this to a friend planning a visit.',
 cap_mg='Tamil Nadu-il ninnu varunnavarkku train-o bus-o vazhi Alleppey ethaam. Boat timings WhatsApp-il choodhichu urappaakkuka. Eee info nigalude suhruthinnu ayachu kodukkoo.')

duo('pld160', 'multi_day_kerala', 'A', 'ferry', 'ഒരു ദിവസം കൊണ്ട്\nആലപ്പുഴ പ്ലാൻ ചെയ്യാം?', [('A', 'wide', 'ടോണീ, ഒരു ദിവസം മാത്രം കയ്യിലുണ്ടെങ്കിൽ ആലപ്പുഴ കണ്ടുതീർക്കാൻ പറ്റുമോ?'), ('V', 'V', 'മീരേ, ഒരു ദിവസത്തെ ഡേ ക്രൂയിസ് അല്ലെങ്കിൽ ഷിക്കാര യാത്ര തികച്ചും അനുയോജ്യമാണ്.'), ('A', 'A', 'സമയം എങ്ങനെ ക്രമീകരിക്കണം?'), ('V', 'wide', 'രാവിലെ എത്തിച്ചേർന്ന് ചെക്കിൻ സമയത്തിന് അനുസരിച്ച് യാത്ര തുടങ്ങാം.'), ('V', 'V', 'ഓരോ ബോട്ടിന്റെയും റൂട്ടും റൈഡിങ് സമയവും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'എന്നാൽ സമയം നേരത്തെ വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'ചെറിയ യാത്രയും കൃത്യമായി\nപ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഒരു ദിവസം മാത്രമുള്ള യാത്രയ്ക്ക് ഡേ ക്രൂയിസ് അല്ലെങ്കിൽ ഷിക്കാര റൈഡ് തിരഞ്ഞെടുക്കാം. ബോട്ടുകളുടെ സമയവും റൂട്ടും വ്യത്യാസപ്പെടുന്നതിനാൽ മുൻകൂട്ടി വാട്ട്സ്ആപ്പിൽ വിവരങ്ങൾ വാങ്ങി വെക്കുക. എത്ര ദിവസത്തെ യാത്രയാണ് പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='If you only have one day in Alleppey, a day cruise or shikara ride fits best. Confirm the route and timings via WhatsApp as they vary between boats. How many days is your trip?',
 cap_mg='Oru divasam maathram ullengil day cruise allekil shikara ride select cheyyam. Timings WhatsApp-il choodhichu manassilaakkuka. Ethra divasathe yaathrayaanu plan cheyyunnathe?')

duo('pld161', 'airport_arrival', 'A', 'jetty', 'ഫ്ലൈറ്റ് ഇറങ്ങി നേരെ\nബോട്ടിലേക്ക് പോകാമോ?', [('A', 'wide', 'അജ്മലേ, എയർപോർട്ടിൽ ഇറങ്ങി നേരെ ആലപ്പുഴ ബോട്ട് ജെട്ടിയിലേക്ക് വരാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, വരാം, പക്ഷെ റോഡ് ട്രാഫിക്കും ലഗ്ഗേജും പ്ലാൻ ചെയ്യുന്നത് നന്നായിരിക്കും.'), ('A', 'A', 'സമയം വൈകിയാൽ ബോട്ട് കാത്തിരിക്കുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും ചെക്കിൻ സമയവും റൂട്ടും വ്യത്യസ്തമാണ്.'), ('V', 'V', 'അതുകൊണ്ട് വണ്ടി സമയം വാട്ട്സ്ആപ്പിൽ അയച്ചു കൊടുത്തു ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'എന്നാൽ ബോട്ടുടമയോട് ചെക്കിൻ സമയം കൃത്യമായി ചോദിക്കാം.')],
 'ഫ്ലൈറ്റ് സമയത്തിനനുസരിച്ച്\nപ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='എയർപോർട്ടിൽ നിന്ന് എത്തുമ്പോൾ ലഗ്ഗേജ് കൈകാര്യം ചെയ്യാനും റോഡിലെ ട്രാഫിക്കിനും സമയം ആവശ്യമാണ്. ഹൗസ്ബോട്ട് ചെക്കിൻ സമയം തെറ്റാതിരിക്കാൻ മുൻകൂട്ടി സമയവിവരങ്ങൾ കൈമാറുക. എപ്പോഴാണ് നിങ്ങളുടെ ആലപ്പുഴ യാത്ര?',
 cap_en='Allow time for luggage handling and road traffic when coming from Cochin airport. Share your arrival details with the operator to match check-in times. When are you visiting Alleppey?',
 cap_mg='Airport-il ninnu varumpol traffic-um luggage-um plan cheyyanam. Houseboat check-in time miss aavaathirikkaan WhatsApp-il timings urappaakkuka. Eppozhaannu yaathra?')

duo('pld162', 'train_arrival', 'B', 'balcony', 'ട്രെയിനിൽ എത്തുമ്പോൾ താമസ സ്ഥലം\nഎങ്ങനെ പ്ലാൻ ചെയ്യണം?', [('A', 'wide', 'വിവേക്, ട്രെയിൻ ഇറങ്ങി ബോട്ട് കയറുന്നതിന് മുൻപ് സ്റ്റേ ആവശ്യമുണ്ടോ?'), ('V', 'V', 'അമ്മൂ, ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷൻ അടുത്തായതിനാൽ എളുപ്പത്തിൽ എത്താം.'), ('A', 'A', 'രാവിലെ തന്നെ ബോട്ട് കിട്ടുമോ?'), ('V', 'wide', 'വൈകിട്ടോ രാത്രിയിലോ എത്തുന്നതാണെങ്കിൽ ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യാം.'), ('V', 'V', 'ബോട്ടിലെ റൂമുകളുടെ എണ്ണവും ഗസ്റ്റ് ലിമിറ്റും മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'എന്നാൽ റൂമുകളുടെ വിവരങ്ങൾ വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങാം.')],
 'കൃത്യമായ വിവരങ്ങൾ ചോദിച്ചു\nമനസ്സിലാക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ട്രെയിൻ മാർഗ്ഗം എത്തുന്നവർക്ക് സമയത്തിനനുസരിച്ച് ഒരു രാത്രി മുൻപേ റൂം പ്ലാൻ ചെയ്യാം. ബോട്ടിലെ റൂമുകളുടെ ശേഷിയും ഗസ്റ്റ് ലിമിറ്റും വാട്ട്സ്ആപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക. യാത്രാ പ്ലാനിംഗിനായി PLAN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='If arriving in Alappuzha by train late, booking a stay prior to boarding is recommended. Always get room details and guest limits confirmed on WhatsApp. Comment PLAN to plan your backwater trip.',
 cap_mg='Train-il ethuvanar arrival time anusarichu stay plan cheyyuka. Room capacity-yum guest limit-um WhatsApp-il choodhichu urappaakkuka. Trip plan cheyyaan PLAN ennu comment cheyyoo.')

duo('pld163', 'out_of_state', 'A', 'home', 'മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്നും\nആലപ്പുഴയിലേക്ക് എങ്ങനെ എത്താം?', [('A', 'wide', 'അരുണേ, ബാംഗ്ലൂരിൽ നിന്നും ചെന്നൈയിൽ നിന്നും വരുന്നവർക്ക് എളുപ്പ വഴി ഏതാണ്?'), ('V', 'V', 'സ്നേഹേ, ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിലേക്ക് നേരിട്ട് ട്രെയിൻ സൗകര്യമുണ്ട്.'), ('A', 'A', 'ഫ്ലൈറ്റിൽ വരുന്നവർക്ക് ഏതാണ് അടുത്ത എയർപോർട്ട്?'), ('V', 'wide', 'കൊച്ചി അന്താരാഷ്ട്ര എയർപോർട്ടാണ് ഏറ്റവും അടുത്തുള്ളത്, 85 കിലോമീറ്റർ ദൂരമുണ്ട്.'), ('V', 'V', 'എത്തുന്ന സമയം അനുസരിച്ച് ബോട്ട് ചെക്കിൻ സമയം ബോട്ട് ഉടമയോട് ചോദിക്കണം.'), ('A', 'wide', 'എന്നാൽ വരുന്ന ദിവസം തന്നെ സമയം വാട്ട്സ്ആപ്പിൽ കൺഫേം ചെയ്യാം.')],
 'യാത്രാ വിവരം അറിയാൻ\nമെസ്സേജ് ചെയ്യൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='മറ്റു സംസ്ഥാനങ്ങളിൽ നിന്നും വരുന്നവർക്ക് ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷൻ വഴിയോ കൊച്ചി എയർപോർട്ട് വഴിയോ എത്താം. ബോട്ട് സമയവും ചെക്കിൻ വ്യവസ്ഥകളും വാട്ട്സ്ആപ്പിൽ ഉറപ്പാക്കാൻ മറക്കരുത്. കൂടുതൽ അറിയാൻ PLAN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Travelers from other states can reach via Alappuzha railway station or Cochin International Airport. Don't forget to confirm houseboat check-in times on WhatsApp. Comment PLAN to know more.",
 cap_mg='Other states-il ninnu varunnavarkku train allekil Kochi airport use cheyyam. Houseboat check-in time WhatsApp-il confirm cheyyaan marakkalle. Kooduthal ariyaan PLAN ennu comment cheyyoo.')

