# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld193', 'out_of_state', 'B', 'railway', 'തമിഴ്നാട് കർണാടകയിൽ നിന്ന്\nവരുന്നവർ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ദിനേശേ, തമിഴ്നാട്ടിൽ നിന്ന് ട്രെയിനിൽ വരികയാണ്, ആലപ്പുഴ സ്റ്റേഷനിൽ നിന്ന് ബോട്ട് അടുത്താണോ?'), ('V', 'V', 'ഷീബേ, അതെ, റെയിൽവേ സ്റ്റേഷനിൽ നിന്ന് ഹൗസ്ബോട്ട് ജെട്ടിയിലേക്ക് അധികം ദൂരമില്ല.'), ('A', 'A', 'അവിടെ എത്തുമ്പോൾ തന്നെ ബോട്ട് കിട്ടുമോ? അതോ കാത്തുനിൽക്കണോ?'), ('V', 'wide', 'ട്രെയിൻ സമയം നോക്കി വേണം പ്ലാൻ ചെയ്യാൻ, ബോട്ട് ചെക്ക് ഇൻ സമയം മാറാം.'), ('V', 'V', 'കൃത്യം എത്ര മണിക്ക് ബോട്ട് എടുക്കുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ ട്രെയിൻ ഇറങ്ങുന്ന സമയം നോക്കി പ്ലാൻ ചെയ്യാം.')],
 'ട്രെയിൻ സമയം\nമുൻകൂട്ടി പറയൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='തമിഴ്നാട് അല്ലെങ്കിൽ കർണാടകയിൽ നിന്ന് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വരുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. ട്രെയിൻ സമയവും ബോട്ട് സമയവും ഒത്തുപോകാറുണ്ടോ? നിങ്ങളുടെ അനുഭവം പറയൂ.',
 cap_en='Traveling from Tamil Nadu or Karnataka to Alleppey? Make sure your train timing aligns with the houseboat check-in. Tell us your travel date.',
 cap_mg='Tamil Nadu athava Karnataka-yil ninnu Alleppey varunnavar ee karyangal shraddhikkanam. Train timing-um boat timing-um check cheyyane. Ningal eppolanu varunne?')

duo('pld195', 'nri_family', 'B', 'office', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nയാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, നാട്ടിൽ വരുമ്പോൾ ഫാമിലി ആയി ഒരു ഹൗസ്ബോട്ട് യാത്ര പോകണം, എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, കുട്ടികൾ ഉണ്ടെങ്കിൽ സുരക്ഷയാണ് ഏറ്റവും പ്രധാനം.'), ('A', 'A', 'അതിന് പ്രത്യേകമായി എന്തെങ്കിലും ചെയ്യാനുണ്ടോ?'), ('V', 'wide', 'കുട്ടികൾക്ക് ചേരുന്ന ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് ചോദിച്ചുറപ്പാക്കണം.'), ('V', 'V', 'അതുപോലെ ബോട്ടിന്റെ മുകൾ നിലയിൽ കുട്ടികളെ തനിയെ വിടരുത്.'), ('A', 'wide', 'ഇതൊക്കെ ഗൾഫിലുള്ള എന്റെ ഇക്കാക്ക് അയച്ചു കൊടുക്കാം, പുള്ളി വരാൻ ഇരിക്കുകയാണ്.')],
 'ഇത് നാട്ടിൽ വരുന്ന\nപ്രവാസികൾക്ക് അയക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ സുരക്ഷാ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഇത് നിങ്ങളുടെ പ്രവാസി സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an Alleppey houseboat trip during your vacation from the Gulf? Safety is key, especially for kids. Send this to a friend coming home soon.',
 cap_mg='Gulf-il ninnu naattil varumpol Alleppey houseboat plan cheyyunnundo? Safety karyangal shraddhikkanam. Ithu ningalude pravasi suhruthinu ayachu kodukkoo.')

duo('pld196', 'multi_day_kerala', 'B', 'canal', 'റൂട്ട് മുൻകൂട്ടി ചോദിച്ചാൽ\nയാത്ര കൂടുതൽ മനോഹരമാക്കാം', [('A', 'wide', 'സുനിലേ, എല്ലാ ഹൗസ്ബോട്ടുകളും ഒരേ വഴിയാണോ ആലപ്പുഴയിൽ പോകുന്നത്?'), ('V', 'V', 'പ്രിയേ, അല്ല, ഓരോ ബോട്ടിനും അവരുടെ റൂട്ടുകൾ വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'നമുക്ക് ഇഷ്ടമുള്ള റൂട്ട് തിരഞ്ഞെടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'അത് ബുക്കിംഗിന് മുൻപ് തന്നെ അവരോട് ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'V', 'റൂട്ടിനെ കുറിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ റൂട്ട് കൂടി ചോദിച്ചിട്ടേ ബുക്കിംഗ് ചെയ്യുകയുള്ളൂ.')],
 'റൂട്ട് ചോദിക്കാൻ\nമറക്കരുത്', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ റൂട്ട് വളരെ പ്രധാനമാണ്. ഓരോ ബോട്ടിനും റൂട്ടുകൾ മാറാം. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en='The route is key to a beautiful Alleppey houseboat experience. Routes vary by boat, so confirm yours before booking. Have you checked the route?',
 cap_mg='Alleppey houseboat yathrayil route valare pradhanamanu. Booking-nu munpu route chodikkaarundo? Ningalude abhiprayam parayoo.')

