# route: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd001', 'lake_vs_canal', 'A', 'houseboat', 'കായലാണോ തോടാണോ\nനല്ല കാഴ്ച?', [('A', 'wide', 'ബൈജൂ, വലിയ കായലിലൂടെ പോകണോ ചെറിയ തോട്ടിലൂടെ പോകണോ?'), ('V', 'V', 'ലക്ഷ്മീ, രണ്ടിനും വ്യത്യസ്തമായ കാഴ്ചകളാണ് ഉള്ളത്.'), ('A', 'A', 'വലിയ ബോട്ടിന് ചെറിയ തോടുകളിൽ കയറാൻ പറ്റില്ല.'), ('V', 'wide', 'യാത്ര തുടങ്ങും മുൻപ് റൂട്ട് ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'റൂട്ട് മുൻകൂട്ടി\nചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആലപ്പുഴ യാത്രയിൽ വലിയ കായലാണോ ചെറിയ തോടുകളാണോ കാണാൻ സാധിക്കുക എന്ന് മുൻകൂട്ടി ചോദിക്കണം. ബോട്ടിന്റെ വലിപ്പം അനുസരിച്ച് റൂട്ടുകൾ വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ വാട്ട്സാപ്പ് സന്ദേശത്തിൽ ഇത് വ്യക്തമാക്കാൻ മറക്കരുത്. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Ask about the route before booking your trip to know if it covers the main lake or narrow canals. Routes depend on the boat size and local water levels. Always get the itinerary details in writing. Where are you traveling next?',
 cap_mg='Alappuzha yathrayil valiya kayal ano cheriya thodukalanu kanuka enn munkootti chodikkanam. Boat size anusarichu route maram. Ningalude adutha yathra eppozhanu?')

duo('rtd003', 'short_time', 'A', 'balcony', 'മഴക്കാലത്ത് റൂട്ട്\nമാറുമോ?', [('A', 'wide', 'വിവേക്, മഴയുള്ളപ്പോൾ ബോട്ട് സാധാരണ വഴിയിലൂടെ പോകുമോ?'), ('V', 'V', 'അമ്മൂ, വെള്ളപ്പൊക്കവും കാറ്റും ഉണ്ടെങ്കിൽ റൂട്ടുകളിൽ മാറ്റം വരും.'), ('A', 'A', 'വള്ളംകളി ദിവസങ്ങളിലും ചില വഴികളിൽ നിയന്ത്രണം ഉണ്ടാകും.'), ('V', 'wide', 'അതാത് ദിവസത്തെ സാഹചര്യം മുൻകൂട്ടി ചോദിക്കുക.')],
 'മാറ്റങ്ങൾ മുൻകൂട്ടി\nചോദിച്ച് അറിയൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='മഴക്കാലത്തോ വള്ളംകളി ദിവസങ്ങളിലോ പോകുമ്പോൾ റൂട്ടുകളിൽ മാറ്റങ്ങൾ വരാൻ സാധ്യതയുണ്ട്. സർക്കാരിന്റെ നിർദ്ദേശങ്ങളും വെള്ളത്തിന്റെ ഒഴുക്കും അനുസരിച്ചാണ് യാത്ര. പോകുന്ന ദിവസത്തെ റൂട്ട് വിവരങ്ങൾ വ്യക്തമായി ചോദിക്കുക. മഴക്കാല യാത്ര ഇഷ്ടമാണോ?',
 cap_en='Routes can change during monsoons or boat race days due to water levels and safety rules. Always verify the planned stops and coverage with the operator beforehand. Get details in writing. Do you enjoy monsoon trips?',
 cap_mg='Mazhakkalatho vallamkali divasangalilo pokumbol routukalil mattam varam. Pokunna divasathe route vivarangal chothichu ariyyuka. Mazhakala yathra ishtamano?')

duo('rtd004', 'village_life', 'B', 'veranda', 'നാട്ടിൻപുറം കാണാൻ\nഏത് റൂട്ടാണ് നല്ലത്?', [('A', 'wide', 'ബാലാ, ഗ്രാമ കാഴ്ചകൾ കാണാൻ ഹൗസ്ബോട്ട് വഴി സാധിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, വലിയ ബോട്ടുകൾക്ക് വീതിയുള്ള കായലിലൂടെ മാത്രമേ പോകാൻ സാധിക്കൂ.'), ('A', 'A', 'ചെറിയ തോടുകളിലെ കാഴ്ചകൾക്ക് ഷിക്കാരയാണ് കൂടുതൽ നല്ലത്.'), ('V', 'wide', 'ഏതൊക്കെ സ്ഥലങ്ങൾ കാണാൻ പറ്റുമെന്ന് മുൻകൂട്ടി ചോദിക്കണം.')],
 'നിങ്ങൾക്ക് വേണ്ട\nകാഴ്ചകൾ ചോദിക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ കാണാൻ ആഗ്രഹിക്കുന്നവർ ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കണം. വലിയ ഹൗസ്ബോട്ടുകൾക്ക് ചെറിയ തോടുകളിൽ പ്രവേശിക്കാൻ കഴിയില്ല. നിങ്ങളുടെ ആവശ്യത്തിന് അനുയോജ്യമായ വഴി ചോദിച്ചറിയുക. ഗ്രാമക്കാഴ്ചകൾ കാണാൻ താല്പര്യമുണ്ടോ?',
 cap_en='Large houseboats cannot enter narrow village canals. If you want to experience interior village life, ask about the vessel type and suitable routes in advance. Always get details over messaging. What type of view do you prefer?',
 cap_mg='Nattinpuram kanatheyulla yathra urappakkan boat thiranjetukkumbol dhyanikkuka. Valya boatukalkku cheriya thodukalil pokan kayilla. Village views ishtamano?')

duo('rtd005', 'photo_route', 'B', 'sunset', 'രാത്രി ബോട്ട്\nഎവിടെയാണ് നിർത്തുക?', [('A', 'wide', 'ലിജോ, രാത്രിയിൽ ബോട്ട് കായലിന്റെ നടുക്കാണോ നിർത്തുന്നത്?'), ('V', 'V', 'രശ്മീ, അല്ല, സുരക്ഷിതമായ കരയോട് ചേർത്താണ് രാത്രി ബോട്ട് നിർത്തുന്നത്.'), ('A', 'A', 'ഏത് ഭാഗത്താണ് ബോട്ട് നിർത്തുന്നതെന്ന് മുൻകൂട്ടി ചോദിക്കാം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്ട്സാപ്പിൽ സന്ദേശമായി വാങ്ങുക.')],
 'രാത്രി നങ്കൂരമിടുന്ന\nസ്ഥലം ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകൾ രാത്രി സമയങ്ങളിൽ കരയോട് ചേർന്നാണ് നിർത്തുന്നത്. ഏത് പ്രദേശത്താണ് ബോട്ട് രാത്രി നങ്കൂരമിടുന്നത് എന്ന് മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കുക. വാട്ട്സാപ്പിൽ ഈ വിവരങ്ങൾ ഉറപ്പാക്കുന്നത് നന്നായിരിക്കും. രാത്രിയിലെ കായൽ അന്തരീക്ഷം ഇഷ്ടമാണോ?',
 cap_en='Houseboats anchor near the shore at night for safety. Ask your operator in advance about the location for the night halt. It is best to have this documented in WhatsApp text. Have you stayed overnight on a boat?',
 cap_mg='Houseboatukal rathri samayangalil karayodu chernnanu nirthuka. Eth sthalathanu nirthunnathu enn munkootti chodikkuka. Rathriyile kayal anubhavam ishtamano?')

duo('rtd006', 'first_timer_route', 'A', 'home', 'ആലപ്പുഴ ട്രിപ്പ്\nപ്ലാൻ ചെയ്യുന്നവർക്ക്', [('A', 'wide', 'അരുണേ, ആദ്യമായി പോകുമ്പോൾ റൂട്ട് എങ്ങനെ തിരഞ്ഞെടുക്കും?'), ('V', 'V', 'സ്നേഹേ, വേമ്പനാട്ട് കായലാണോ കനാൽ വഴിയാണോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'കവറേജ് ഏരിയയും സമയവും ബോട്ടിന് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'യാത്ര തിരിക്കും മുൻപ് ഈ പോസ്റ്റ് അയച്ചു കൊടുക്കൂ.')],
 'യാത്ര പോകുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ബാക്ക്\u200cവാട്ടർ യാത്ര ആദ്യമായി പ്ലാൻ ചെയ്യുന്നവർ റൂട്ട് വിവരങ്ങൾ കൃത്യമായി ചോദിക്കണം. ഓരോ ബോട്ടിനും സമയത്തിനും അനുസരിച്ച് റൂട്ടുകൾ വ്യത്യസ്തമാണ്. ആലപ്പുഴയ്ക്ക് പോകാൻ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='First-time travelers should always clarify the route coverage with the boat operator. Routes vary depending on the trip timing and boat dimensions. Send this to a friend planning an Alappuzha trip.',
 cap_mg='Alappuzha yathra aadyamayi plan cheyyunnavar route vivarangal chodikkazhuk. Route maram. Alappuzhayikku pokan plan cheyyunna koottukaranu ithu ayachu kodukkoo.')

duo('rtt007', 'first_timer_route', 'A', 'canal', '3 കാര്യം:\nറൂട്ട് അറിയാൻ', [('A', 'wide', 'സുനിലേ, റൂട്ട് തീരുമാനിക്കും മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'പ്രിയേ, ഒന്ന്, പ്രധാന കായലാണോ ചെറിയ തോടുകളാണോ എന്ന് ചോദിക്കുക.'), ('A', 'A', 'രണ്ട്, മഴയോ മറ്റ് തടസ്സങ്ങളോ ഉണ്ടോ എന്ന് അറിയുക.'), ('V', 'wide', 'മൂന്ന്, ഈ വിവരങ്ങൾ വാട്ട്സാപ്പ് സന്ദേശമായി വാങ്ങുക.')],
 'കൃത്യമായ റൂട്ട്\nചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['route'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. വേമ്പനാട് കായൽ, ചെറിയ തോടുകൾ, രാത്രി നങ്കൂരമിടുന്ന സ്ഥലം എന്നിവ ചോദിക്കണം. എല്ലാ വിവരങ്ങളും വാട്ട്സാപ്പിൽ വാങ്ങുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Keep these 3 things in mind when inquiring about backwater routes. Ask about main lake coverage, narrow canals, and weather conditions. Always get written text confirmation. Comment your questions below.',
 cap_mg='Houseboat route thiranjetukkumbol ee 3 karyangal dhyanikkuka. Main lake, cheriya thodukal, weather enniva chodikkuka. Ningalude doubts comment cheyyoo.')

