# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd190', 'avoid_surprises', 'B', 'jetty', 'രാത്രിയിൽ ഹൗസ്ബോട്ട് ഓടുമോ?\nഇതാണ് യഥാർത്ഥ നിയമം', [('A', 'wide', 'അജ്മലേ, രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട് കായലിലൂടെ ഓടുമെന്നാണ് ഞാൻ കരുതിയത്.'), ('V', 'V', 'ഫാത്തിമാ, അല്ല, വൈകുന്നേരം ആകുമ്പോൾ ബോട്ട് ഒരിടത്ത് പാർക്ക് ചെയ്യണം എന്നതാണ് നിയമം.'), ('A', 'A', 'അതെന്താണ് രാത്രി യാത്ര ചെയ്യാത്തത്?'), ('V', 'wide', 'കായലിൽ മീൻപിടുത്തക്കാർ വല വിരിക്കുന്നതുകൊണ്ട് സർക്കാർ നൽകിയിട്ടുള്ള നിർദ്ദേശമാണിത്.'), ('V', 'V', 'ബോട്ട് എവിടെയാണ് രാത്രി നിർത്തുന്നത് എന്ന് ഓപ്പറേറ്ററോട് ചോദിച്ച് മനസ്സിലാക്കണം.'), ('A', 'wide', 'എന്നാൽ വൈകുന്നേരം ബോട്ട് നിർത്തിയാൽ ചെയ്യാനുള്ള കാര്യങ്ങൾ കൂടി പ്ലാൻ ചെയ്യാം.')],
 'രാത്രിയിൽ ബോട്ട്\nഓടില്ലെന്ന് ഓർക്കുക', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് രാത്രി മുഴുവൻ സഞ്ചരിക്കുമെന്ന് കരുതരുത്. മീൻപിടുത്തക്കാരുടെ വലകൾക്ക് തടസ്സമാകാതിരിക്കാൻ സർക്കാർ നിയമപ്രകാരം വൈകുന്നേരം ബോട്ട് പാർക്ക് ചെയ്യണം. യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Houseboats stop cruising in the evening due to government rules to help local fishermen. The boat will stay anchored until morning. Did you know about this night halt?',
 cap_mg='Houseboat raathri muzhuvan odilla. Meenpiduthaarkku vendi vaikunneram boat park cheyyanam ennana niyamam. Ithu munnkootti ariyamo?')

duo('ckd191', 'first_booking', 'A', 'home', 'ബോട്ട് ഫോട്ടോ പോലെ തന്നെ ആണോ?\nവീഡിയോ ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'അരുണേ, ആലപ്പുഴയിൽ ബോട്ട് ബുക്ക് ചെയ്യാൻ നോക്കുമ്പോൾ ഫോട്ടോ കണ്ടിട്ട് ഒരു വിശ്വാസം വരുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, പഴയ ഫോട്ടോകൾ കണ്ട് ബുക്ക് ചെയ്യരുത്, ബോട്ടിന്റെ ഇപ്പോഴത്തെ വീഡിയോ ചോദിക്കണം.'), ('A', 'A', 'വീഡിയോ കണ്ടാൽ മാത്രം മതിയോ?'), ('V', 'wide', 'ബോട്ടിന്റെ പേരും വൃത്തിയും ബാത്റൂം സൗകര്യവും വ്യക്തമാകുന്ന വീഡിയോ തന്നെ ചോദിക്കണം.'), ('V', 'V', 'അത് കണ്ടിട്ട് മാത്രം അഡ്വാൻസ് തുക അയക്കുന്നതാണ് എപ്പോഴും സുരക്ഷിതം.'), ('A', 'wide', 'ശരിയാണ്, ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ വീഡിയോ തന്നെ വേണം.')],
 'ബോട്ടിന്റെ പുതിയ വീഡിയോ\nചോദിച്ചു വാങ്ങൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ വെറും ഫോട്ടോ മാത്രം കണ്ട് പണം നൽകരുത്. ബോട്ടിന്റെ ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ ഒരു വീഡിയോ അയച്ചു തരാൻ ആവശ്യപ്പെടുക. നിങ്ങൾ വീഡിയോ ചോദിക്കാറുണ്ടോ?',
 cap_en="Don't book a houseboat just by looking at old photos. Always ask for a recent video of the boat and bathrooms before paying. Do you ask for a live video?",
 cap_mg='Houseboat book cheyyumbol photo maathram nokkaruth. Boatil ipozhathe video chodichu vaanganam. Ithu ningal cheyyarundo?')

duo('ckd192', 'far_away_booker', 'B', 'balcony', 'മഴ പെയ്താൽ ബുക്കിംഗ് പോകുമോ?\nക്യാൻസലേഷൻ നിയമം അറിയണം', [('A', 'wide', 'വിവേക്, യാത്ര പ്ലാൻ ചെയ്ത ദിവസം കനത്ത മഴ വന്നാൽ ബുക്കിംഗ് തുക നഷ്ടമാകുമോ?'), ('V', 'V', 'അമ്മൂ, ഓരോ ബോട്ടിനും കൃത്യമായ ക്യാൻസലേഷൻ നിയമങ്ങൾ ഉണ്ടായിരിക്കും.'), ('A', 'A', 'കാലാവസ്ഥ മോശമായാൽ പണം തിരികെ കിട്ടില്ലേ?'), ('V', 'wide', 'റീഫണ്ട് കിട്ടുമോ അതോ മറ്റൊരു ദിവസത്തേക്ക് മാറ്റാൻ പറ്റുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഈ കാര്യങ്ങൾ എഴുതി വാങ്ങുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കും.'), ('A', 'wide', 'അത് ശരിയാണ്, മഴ വന്നാൽ ഉള്ള പ്ലാൻ ബി കൂടി ചോദിക്കണം.')],
 'ക്യാൻസലേഷൻ നിയമം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ യാത്രയിൽ മഴയോ മറ്റ് കാരണങ്ങളോ വന്നാൽ ബുക്കിംഗ് എന്ത് ചെയ്യുമെന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ഓപ്പറേറ്റർക്കും വ്യത്യസ്ത നിയമങ്ങളായിരിക്കും. ഈ കാര്യങ്ങൾ നിങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en='Find out the cancellation and refund rules before booking your houseboat. Rules vary depending on weather conditions and operators. Do you check the refund policy?',
 cap_mg='Mazha vannal booking cancellation rule enthanu? Ithu munnkootti chodichu manassilaakkanam. Ningal ithu chodikkarundo?')

duo('ckd193', 'big_group_booking', 'A', 'veranda', 'ഷെയർഡ് ബോട്ട് ആണോ പ്രൈവറ്റ് ആണോ?\nബുക്കിംഗിന് മുൻപ് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ ഒരു ചെറിയ ഗ്രൂപ്പാണ്, ബോട്ട് മൊത്തമായി ഞങ്ങൾക്ക് തന്നെ കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, അത് പ്രത്യേകം ചോദിക്കണം, അല്ലെങ്കിൽ ചിലപ്പോൾ മറ്റ് ആളുകളും കൂടെ ഉണ്ടാകും.'), ('A', 'A', 'മറ്റുള്ളവർ ഉണ്ടെങ്കിൽ അത് വലിയ ബുദ്ധിമുട്ടാവില്ലേ?'), ('V', 'wide', 'അതിനെയാണ് ഷെയർഡ് ബോട്ട് എന്ന് പറയുന്നത്, പ്രൈവസി വേണമെങ്കിൽ പ്രൈവറ്റ് ബോട്ട് ചോദിക്കണം.'), ('V', 'V', 'മുഴുവൻ ബോട്ടും നിങ്ങൾക്ക് മാത്രമാണോ എന്ന് വാട്സാപ്പിൽ കൺഫേം ചെയ്യുക.'), ('A', 'wide', 'ശരിയാണ്, ഗ്രൂപ്പിന്റെ പ്രൈവസി കളയാൻ പാടില്ല.')],
 'പ്രൈവറ്റ് ബോട്ട് ആണോ എന്ന്\nഉറപ്പ് വരുത്തുക', topics.CTAS['check'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമായി ബോട്ട് വേണമെങ്കിൽ അത് പ്രൈവറ്റ് ബോട്ട് ആണെന്ന് ഉറപ്പ് വരുത്തണം. ഷെയർഡ് ബോട്ടുകളിൽ മറ്റ് യാത്രികരും ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. ഇത് നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Confirm if you are booking a private boat or a shared one. For complete privacy, ensure the entire boat is reserved for your group. Do you prefer private boats?',
 cap_mg='Shared boat aano private boat aano? Group aayi pokumbol ithu munnkootti chodichu urappu varuthanam. Ningal ithu chodikkarundo?')

duo('ckd194', 'night_halt_first_timer', 'B', 'sunset', 'ക്രൂയിസ് സമയം കുറഞ്ഞാൽ എന്ത് ചെയ്യും?\nവാട്സാപ്പിൽ സമയം വാങ്ങൂ', [('A', 'wide', 'ലിജോ, ബോട്ട് യാത്രയുടെ സമയം കുറഞ്ഞുപോയാൽ ആരോടാണ് പറയുക?'), ('V', 'V', 'രശ്മീ, ചെക്ക് ഇൻ സമയം മുതൽ ക്രൂയിസ് അവസാനിക്കുന്ന സമയം വരെ വാട്സാപ്പിൽ വാങ്ങി വെക്കണം.'), ('A', 'A', 'വാക്കാൽ പറഞ്ഞാൽ പോരേ?'), ('V', 'wide', 'പോരാ, ഭക്ഷണം, ക്രൂയിസ് സമയം, എസി സമയം എന്നിവ എഴുതി വാങ്ങുന്നതാണ് തെളിവ്.'), ('V', 'V', 'ഇത് കയ്യിലുണ്ടെങ്കിൽ പറഞ്ഞ സമയം ലഭിച്ചില്ലെങ്കിൽ നിങ്ങൾക്ക് ചോദ്യം ചെയ്യാം.'), ('A', 'wide', 'ഇനി മുതൽ എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയുടെ കൃത്യമായ സമയവും സൗകര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം. ഇത് ഭാവിയിൽ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങൾ എല്ലാം മെസ്സേജ് ആയി ചോദിക്കാറുണ്ടോ?',
 cap_en='Get all details like cruise timings and meal inclusions in writing on WhatsApp. Having it documented helps if promises are not met. Do you get your booking details in writing?',
 cap_mg='Cruise samayam kuranjaal enthu cheyyum? Ellam munnkootti WhatsApp-il ezhuthi vaanganam. Ningal ithu cheyyarundo?')

duo('ckt195', 'burned_before', 'A', 'railway', '3 കാര്യം:\nഅഡ്വാൻസ് പണം അയക്കും മുൻപ്', [('A', 'wide', 'ദിനേശേ, ആലപ്പുഴയിൽ ബോട്ട് ബുക്ക് ചെയ്യാൻ അഡ്വാൻസ് അയക്കാൻ പേടിയാകുന്നു.'), ('V', 'V', 'ഷീബേ, അഡ്വാൻസ് അയക്കുന്നതിന് മുൻപ് ഈ 3 കാര്യങ്ങൾ നിർബന്ധമായും ചെയ്യുക.'), ('A', 'A', 'എന്തൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്ന്, ബോട്ടിന്റെ പേരും വീഡിയോയും വാങ്ങുക. രണ്ട്, എല്ലാം വാട്സാപ്പിൽ കൺഫേം ചെയ്യുക.'), ('V', 'V', 'മൂന്ന്, പണം അയച്ചാൽ കൃത്യമായ റെസീപ്റ്റ് ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ഈ വീഡിയോ എന്റെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം, അവൻ അടുത്ത മാസം പോകുന്നുണ്ട്.')],
 'ആലപ്പുഴയിലേക്ക് പോകുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അഡ്വാൻസ് നൽകുന്നതിന് മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Follow these 3 tips before paying an advance for a houseboat in Alleppey. Send this to a friend who is planning a trip soon.',
 cap_mg='Advance kodukkum munpu ee 3 karyangal sradhikkanam. Trip plan cheyyunna ningalude koottukaaranu ithu ayachu kodukkuka.')

