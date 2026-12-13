# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd142', 'short_time', 'A', 'jetty', 'അഞ്ച് മണിക്കൂർ യാത്രയിൽ\nഎന്തൊക്കെ കാണാൻ പറ്റും?', [('A', 'wide', 'അജ്മലേ, അഞ്ച് മണിക്കൂർ യാത്രയാണെങ്കിൽ റൂട്ട് എങ്ങനെയുണ്ടാകും എന്ന് എല്ലാവരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, അത്രയും സമയത്തിനുള്ളിൽ വലിയ കായലും ചെറിയ തോടുകളും കാണാൻ പറ്റുമോ?'), ('A', 'A', 'ബോട്ടും സീസണും അനുസരിച്ച് റൂട്ട് മാറും. ഏത് ഭാഗമാണ് കാണുക എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'റൂട്ട് മുൻകൂട്ടി ചോദിച്ച് കൺഫേം ചെയ്താൽ ലാസ്റ്റ് മിനിറ്റ് നിരാശ ഒഴിവാക്കാം.')],
 'റൂട്ട് ചോദിക്കാതെ\nയാത്ര തുടങ്ങരുത്', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ അഞ്ച് മണിക്കൂർ കൊണ്ട് എന്തൊക്കെ കാണാം? ഓരോ ബോട്ടും പോകുന്ന റൂട്ടുകൾ വ്യത്യസ്തമായിരിക്കും. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് റൂട്ട് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങൾ റൂട്ട് ചോദിക്കാറുണ്ടോ?',
 cap_en='What can you see in a 5-hour Alappuzha houseboat trip? Routes vary by boat and season. Always ask for the route details on WhatsApp before booking. Do you check the route before booking?',
 cap_mg='Alleppey houseboat yathrayil 5 manikkoor kondu enthokke kaanam? Oro boat-um pokunna route vary cheyyum. Booking-nu munpu route chodichu manassilaakkuka. Ningal route chodikkaarundo?')

duo('rtd144', 'village_life', 'A', 'canal', 'കടലിനേക്കാൾ താഴ്ന്ന പാടങ്ങൾ\nകുട്ടനാട്ടിൽ കാണാൻ പറ്റുമോ?', [('A', 'wide', 'സുനിലേ, സമുദ്രനിരപ്പിനേക്കാൾ താഴെയുള്ള കൃഷിയിടങ്ങൾ കാണണമെന്ന് ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'പ്രിയേ, അത് കാണാൻ സാധിക്കുന്ന പ്രത്യേക റൂട്ടുകൾ ആലപ്പുഴയിലുണ്ട്.'), ('A', 'A', 'പക്ഷെ എല്ലാ ദിവസവും ഈ കാഴ്ചകൾ കിട്ടില്ല. വെള്ളത്തിന്റെ അളവ് അനുസരിച്ച് റൂട്ട് മാറും.'), ('V', 'wide', 'റൂട്ടിൽ ഈ ഭാഗം ഉൾപ്പെടുമോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്തുക.')],
 'കുട്ടനാടൻ കാഴ്ചകൾ\nറൂട്ട് അനുസരിച്ചിരിക്കും', topics.CTAS['route'][0], theme='crm',
 cap_ml='കുട്ടനാട്ടിലെ സമുദ്രനിരപ്പിന് താഴെയുള്ള പാടശേഖരങ്ങൾ കാണാൻ പ്രത്യേക റൂട്ടുകൾ ആവശ്യമാണ്. ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ കാഴ്ചകൾ ഉണ്ടോ എന്ന് ചോദിക്കുക. നിങ്ങൾ ഇത് കണ്ടിട്ടുണ്ടോ?',
 cap_en='To see the fields below sea level in Kuttanad, specific routes are needed. Ask if these are included in your houseboat trip. Have you seen this unique sight?',
 cap_mg='Kuttanadile sea level-nu thaazheulla paadangal kaanan prathyeka route venam. Houseboat book cheyyoombool ee sight undo ennu chodikkanam. Ningal ithu kandittundo?')

duo('rtd145', 'first_timer_route', 'A', 'sunset', 'രാത്രി ഹൗസ്ബോട്ട്\nഎവിടെയാണ് നിർത്തുന്നത്?', [('A', 'wide', 'ലിജോ, രാത്രി കായലിന്റെ നടുക്കാണോ അതോ കരയിലാണോ ബോട്ട് നിർത്തുക?'), ('V', 'V', 'രശ്മീ, സുരക്ഷാ കാരണങ്ങളാൽ രാത്രി ബോട്ട് കായലിന്റെ വശങ്ങളിൽ കെട്ടിയിടുകയാണ് പതിവ്.'), ('A', 'A', 'ഓരോ ബോട്ടും നിർത്തുന്ന സ്ഥലം വ്യത്യാസപ്പെടും. അത് എവിടെയാണെന്ന് മുൻകൂട്ടി ചോദിക്കാം.'), ('V', 'wide', 'ശാന്തമായ സ്ഥലമാണോ അതോ ജെട്ടിയിലാണോ നിർത്തുന്നത് എന്ന് ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'പാർക്കിംഗ് സ്ഥലം\nനേരത്തെ ചോദിക്കണം', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് രാത്രി എവിടെയാണ് പാർക്ക് ചെയ്യുന്നത്? സുരക്ഷയ്ക്കായി കായലിന്റെ വശങ്ങളിലാണ് ബോട്ട് നിർത്തുക. പാർക്കിംഗ് ഏരിയയെ കുറിച്ച് മുൻകൂട്ടി ചോദിക്കാം. കായൽ തീരത്തെ താമസം ഇഷ്ടമാണോ?',
 cap_en='Where do houseboats park at night? For safety, they anchor on the banks. You can ask about the parking area before booking. Do you like staying by the backwaters?',
 cap_mg='Houseboat raathri evideyaanu park cheyyuka? Surakshakkayi kayal-theerathaanu nirthaarullathu. Parking area-ye kurichu munkootti chodikkanam. Kayal-theerathe thaamasam ishtamaano?')

duo('rtd147', 'lake_vs_canal', 'B', 'home', 'ദുബായിലുള്ള സഹോദരന്\nആലപ്പുഴ റൂട്ട് അറിയണോ?', [('A', 'wide', 'അരുണേ, ദുബായിൽ നിന്ന് വരുന്ന എന്റെ അനിയന് കുട്ടനാടൻ കാഴ്ചകൾ കാണാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, നാട്ടിലെ തോടുകളും കായലും ഒരുപോലെ കാണാൻ പറ്റുന്ന റൂട്ട് നോക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടും വ്യത്യസ്ത റൂട്ടാണ് പോകുക. അത് വാട്സാപ്പിൽ ചോദിച്ച് പ്ലാൻ ചെയ്യാം.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് പ്ലാൻ ഉണ്ടെങ്കിൽ അവന് ഈ അവധിക്കാലം മറക്കാനാവാത്തതാകും.')],
 'ഈ വീഡിയോ നിങ്ങളെ\nഅനിയന് അയച്ചു കൊടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് വരുന്നവർക്ക് ആലപ്പുഴയിലെ മികച്ച കാഴ്ചകൾ കാണാൻ റൂട്ട് കൃത്യമായിരിക്കണം. ഈ വിവരം നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് ഷെയർ ചെയ്യൂ. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കുമല്ലോ?',
 cap_en='For those coming from abroad, choosing the right route is key to enjoying Alleppey. Share this info with your loved ones. Send this video to them.',
 cap_mg='Gulf-il ninnu varunnavarkku Alleppey-ile nalla sights kaanan route nallathaayiirikkanam. Ee video ningalude friends-inu share cheyyoo. Send this video to them.')
