# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld216', 'out_of_state', 'B', 'railway', 'തമിഴ്\u200cനാട് കർണാടകയിൽ നിന്ന്\nവരുന്നവർ ഇതറിയാതെ വരരുത്', [('A', 'wide', 'ദിനേശേ, മറ്റു സംസ്ഥാനങ്ങളിൽ നിന്ന് വരുമ്പോൾ ആലപ്പുഴ പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഷീബേ, ആലപ്പുഴയിലേക്ക് ട്രെയിൻ സൗകര്യം ഉണ്ടെങ്കിലും സമയം കൃത്യമായി നോക്കണം.'), ('A', 'A', 'ട്രെയിൻ വൈകിയാൽ ബോട്ട് കിട്ടാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'wide', 'അതെ, മിക്ക ബോട്ടുകളും നിശ്ചിത സമയത്ത് യാത്ര തുടങ്ങേണ്ടവയാണ്.'), ('V', 'V', 'അതുകൊണ്ട് ട്രെയിൻ ഇറങ്ങി ബോട്ട് ജെട്ടിയിൽ എത്താനുള്ള സമയം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'എങ്കിൽ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ കുറച്ചു സമയം അധികം കരുതുന്നത് നല്ലതാണ്.')],
 'സമയക്രമം വാട്സാപ്പിൽ\nചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='തമിഴ്\u200cനാട്, കർണാടക എന്നിവിടങ്ങളിൽ നിന്ന് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വരുന്നവർ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ട്രെയിൻ സമയവും ബോട്ട് ചെക്ക് ഇൻ സമയവും തമ്മിലുള്ള വ്യത്യാസം കൃത്യമായി പ്ലാൻ ചെയ്യണം. ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Tips for travelers from Tamil Nadu and Karnataka planning an Alleppey houseboat trip. Always coordinate your train arrival with the boat check-in time. Share this with your travel partners.',
 cap_mg='Tamil Nadu, Karnataka ennividangalil ninnu Alleppey varunnavar ithu sradhikkanam. Train arrival time boat check-in samayavumayi match cheyyunnu ennurappakkuka. Share this video.')

duo('pld219', 'nri_family', 'B', 'home', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nബോട്ട് യാത്ര പ്ലാൻ ചെയ്യണോ?', [('A', 'wide', 'അരുണേ, നാട്ടിൽ വരുമ്പോൾ ഫാമിലിക്ക് വേണ്ടി ഒരു ബോട്ട് ബുക്ക് ചെയ്യണം, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം വേണ്ടത് എത്ര പേരുണ്ടെന്നും എത്ര ബെഡ്റൂം വേണമെന്നും തീരുമാനിക്കുക എന്നതാണ്.'), ('A', 'A', 'ഓരോ ബോട്ടിലും ഗസ്റ്റ് ലിമിറ്റ് വ്യത്യാസം ഉണ്ടാകുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോ ബോട്ടിന്റെയും കപ്പാസിറ്റി അനുസരിച്ചേ ആളുകളെ കയറ്റാൻ പറ്റു.'), ('V', 'V', 'അതുകൊണ്ട് കുട്ടികൾ ഉൾപ്പെടെ എത്ര പേരുണ്ടെന്ന് ഓപ്പറേറ്ററെ അറിയിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ വാട്സാപ്പിൽ മെസ്സേജ് അയച്ചു ചോദിക്കുന്നത് നന്നായിരിക്കും.')],
 'ഗസ്റ്റ് ലിമിറ്റ് ചോദിച്ചു\nബെഡ്റൂം ഉറപ്പാക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ആളുകളുടെ എണ്ണവും ബെഡ്റൂമും നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുക. ഈ വീഡിയോ പ്രവാസിയായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a family houseboat trip during your vacation from the Gulf? Always confirm the guest limit and number of bedrooms in writing. Send this to a friend in the Gulf.',
 cap_mg='Gulf-il ninnu varumbol family-umayi Alleppey houseboat trip plan cheyyunundo? Guest limit-um bedroom-um munkootti chodichu manassilakkuka. Ithu Gulf-ilulla ninnude suhruthinu ayakkuka.')

duo('pld220', 'out_of_state', 'A', 'balcony', 'യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ\nറൂട്ട് ചോദിക്കണോ?', [('A', 'wide', 'വിവേക്, ആലപ്പുഴയിൽ എല്ലാ ബോട്ടുകളും ഒരേ വഴിയാണോ സഞ്ചരിക്കുന്നത്?'), ('V', 'V', 'അമ്മൂ, അല്ല, ഓരോ ബോട്ടിനും സഞ്ചരിക്കുന്ന റൂട്ടും കാഴ്ചകളും വ്യത്യാസപ്പെടും.'), ('A', 'A', 'അപ്പോൾ നമുക്ക് ഇഷ്ടമുള്ള റൂട്ട് തിരഞ്ഞെടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ചില ബോട്ടുകൾക്ക് പ്രത്യേക റൂട്ടുകൾ ഉണ്ടായിരിക്കും, അത് നേരത്തെ ചോദിക്കണം.'), ('V', 'V', 'ക്രൂയിസിംഗ് സമയം എത്രയാണെന്നും ഏതൊക്കെ സ്ഥലങ്ങൾ കാണുമെന്നും ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'ഇതൊക്കെ എഴുതി വാങ്ങിയാൽ യാത്രയിൽ സർപ്രൈസുകൾ ഒഴിവാക്കാം.')],
 'റൂട്ടും സമയവും\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ റൂട്ടും ക്രൂയിസിംഗ് സമയവും വളരെ പ്രധാനമാണ്. ബുക്കിംഗിന് മുൻപ് ഇത് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാൻ ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='The route and cruising hours can vary between different houseboats in Alleppey. Always confirm these details on WhatsApp before booking. Ask your questions below.',
 cap_mg='Alleppey houseboat yathrayil route-um cruising hours-um mukkhyamanu. Booking-nu munpe ithu chodichu manassilakkuka. Kooduthal ariyan comment cheyyu.')

