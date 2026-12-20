# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd338', 'first_booking', 'A', 'home', 'ഫോട്ടോയിലെ ബോട്ട് തന്നെ കിട്ടുമോ?\nഅറിയേണ്ട കാര്യം', [('A', 'wide', 'അരുണേ, ഫോട്ടോ കണ്ട് ബുക്ക് ചെയ്താൽ ബോട്ട് അത് തന്നെ കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, പഴയ ഫോട്ടോ ആകാം, ഇപ്പോൾ ബോട്ട് നേരിട്ട് കാണാൻ വീഡിയോ ചോദിക്കണം.'), ('A', 'A', 'എങ്ങനെ ചോദിക്കണം?'), ('V', 'wide', 'അവസാനമായി എടുത്ത വ്യക്തമായ വീഡിയോ അയക്കാൻ വാട്സാപ്പിൽ പറയുക.'), ('V', 'V', 'മുറികളും ശൗചാലയവും വൃത്തിയും അതിൽ വ്യക്തമായി കാണാൻ സാധിക്കും.'), ('A', 'wide', 'മനസ്സിലായി, അഡ്വാൻസ് നൽകും മുൻപ് വീഡിയോ ചോദിക്കാം.')],
 'യാത്ര പോകുന്ന സുഹൃത്തിന്\nഇത് അയച്ചുകൊടുക്കൂ!', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ഫോട്ടോ മാത്രം കണ്ട് തീരുമാനിക്കരുത്. ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ വീഡിയോ ചോദിക്കുക. ഈ വിവരങ്ങൾ യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Planning an Alleppey houseboat trip? Never book based on photos alone. Always ask for a recent video of the boat on WhatsApp. Share this with a friend planning a trip.',
 cap_mg='Alappuzha houseboat booking plan cheyyumbol photo maathram kandu theerumaanikkaruthu. Ippozhathe avastha ariyaan video chodikkuka. Ee vivarangal yaathra plan cheyyaan ponna suhruthinu ayakkoollaa.')

duo('ckd339', 'avoid_surprises', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിൽ എസി എപ്പോഴൊക്കെ കിട്ടും?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ എസി പകൽ സമയത്തും ഉണ്ടാകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, പല ബോട്ടുകളിലും രാത്രി മാത്രമാണ് എസി പ്രവർത്തിക്കുന്നത്.'), ('A', 'A', 'അതെന്തുകൊണ്ടാണ് അങ്ങനെ?'), ('V', 'wide', 'ജനറേറ്റർ ഉപയോഗിച്ചാണ് എസി പ്രവർത്തിക്കുന്നത്, അതിനാൽ സമയം വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'ബുക്കിംഗിന് മുൻപ് എസി സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'എന്നാൽ സമയവും വിവരങ്ങളും മുൻകൂട്ടി ചോദിക്കാം.')],
 'എസി സമയം\nഎഴുതി വാങ്ങൂ!', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ എസി സമയം വളരെ പ്രധാനമാണ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എസി പ്രവർത്തിക്കുന്ന സമയം വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങൾ എസി സമയം ചോദിക്കാറുണ്ടോ?',
 cap_en='AC hours vary on different houseboats in Alleppey backwaters. Always confirm the exact AC timing on WhatsApp before paying the advance. Have you checked AC hours before booking?',
 cap_mg='Alappuzha houseboat yaathrayil AC samayam valare pradhaanam aanu. Book cheyyunnathinu munpu AC pravarthikkunna samayam vyakthamayi chodichu manassilaakkuka. Ningal AC samayam chodikkaarundo?')

duo('ckd342', 'big_group_booking', 'A', 'jetty', 'ഹൗസ്ബോട്ട് പ്രൈവറ്റ് ആണോ\nഎന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'അജ്മലേ, ഞങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമാണോ ബോട്ട് എന്ന് എങ്ങനെ ഉറപ്പിക്കാം?'), ('V', 'V', 'ഫാത്തിമാ, ബുക്കിംഗ് സമയത്ത് പ്രൈവറ്റ് ബോട്ട് ആണോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ചോദിച്ചില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'മറ്റു ആളുകൾ കൂടി ഉള്ള ഷെയർഡ് ബോട്ട് ആകാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'മുറികളുടെ എണ്ണവും ഗ്രൂപ്പ് പരിധിയും വാട്സാപ്പിൽ വാങ്ങുക.'), ('A', 'wide', 'ഇനി മുതൽ പ്രൈവറ്റ് ആണോ എന്ന് കൃത്യമായി ചോദിക്കും.')],
 'സ്വകാര്യത ഉറപ്പാക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ!', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് വലിയ ഗ്രൂപ്പുകൾക്കായി ബുക്ക് ചെയ്യുമ്പോൾ ബോട്ട് പ്രൈവറ്റ് ആണെന്ന് ഉറപ്പാക്കുക. വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി ചോദിക്കുന്നത് സർപ്രൈസുകൾ ഒഴിവാക്കും. പ്രൈവറ്റ് ബോട്ട് യാത്രയാണോ നിങ്ങൾക്ക് ഇഷ്ടം?',
 cap_en='Booking an Alleppey houseboat trip for a family or group? Always confirm whether it is a private boat just for your group. Do you prefer private or shared cruises?',
 cap_mg='Alappuzha houseboat valiya group-ukalkkaayi book cheyyumbol boat private aanennu urappaakkuka. WhatsApp-il vivarangal ezhuthi chodikkunnathu surprises ozhivaakkum. Private boat yaathra aano ningalkku ishtam?')

duo('ckd343', 'burned_before', 'B', 'veranda', 'മഴ പെയ്താൽ ഹൗസ്ബോട്ട്\nയാത്ര റദ്ദാക്കുമോ?', [('A', 'wide', 'ബാലാ, യാത്രയുടെ അന്ന് മഴ പെയ്താൽ ബുക്കിംഗ് റദ്ദാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിനും ക്യാൻസലേഷൻ നിയമങ്ങൾ വ്യത്യസ്തമാണ്.'), ('A', 'A', 'പണം തിരികെ ലഭിക്കുമോ?'), ('V', 'wide', 'മോശം കാലാവസ്ഥ വന്നാൽ എന്ത് ചെയ്യുമെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'റീഫണ്ട് നിയമങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'എന്നാൽ അഡ്വാൻസ് തരും മുൻപ് നിയമങ്ങൾ വായിക്കാം.')],
 'ക്യാൻസലേഷൻ നിയമം\nനേരത്തെ ചോദിക്കൂ!', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ യാത്രയിൽ മഴയോ മോശം കാലാവസ്ഥയോ വന്നാൽ എന്ത് സംഭവിക്കുമെന്ന് മുൻകൂട്ടി അറിയണം. ക്യാൻസലേഷൻ നിയമങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. ബുക്കിംഗിന് മുൻപ് ഈ നിയമം ചോദിക്കാറുണ്ടോ?',
 cap_en='Weather can change during Alappuzha backwater trips. Always get the cancellation and refund rules clearly in writing on WhatsApp before booking. Do you check refund policies first?',
 cap_mg='Alappuzha yaathrayil mazhayo mosham kaalaavasthayo vannaal enthu sambhavikkumennu munkootti ariyanam. Cancellation niyamangal WhatsApp-il chodichu vaanguka. Booking-nu munpu ee niyamam chodikkaarundo?')

duo('ckd344', 'far_away_booker', 'A', 'railway', 'ആലപ്പുഴയിൽ എത്തുമ്പോൾ\nഎങ്ങോട്ട് പോകണം?', [('A', 'wide', 'ദിനേശേ, ഹൗസ്ബോട്ടിൽ കയറാൻ ആലപ്പുഴയിൽ എവിടെ എത്തണം?'), ('V', 'V', 'ഷീബേ, കൃത്യമായ ബോർഡിംഗ് പോയിന്റ് ലൊക്കേഷൻ മുൻകൂട്ടി വാങ്ങണം.'), ('A', 'A', 'അവിടെ എത്തിയാൽ ആരെ കാണണം?'), ('V', 'wide', 'ആ ദിവസം ബന്ധപ്പെടേണ്ട ആളുടെ നമ്പറും പേരും വാങ്ങുക.'), ('V', 'V', 'ഇത് വഴി അവസാന നിമിഷത്തെ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം.'), ('A', 'wide', 'എന്നാൽ ലൊക്കേഷനും ഫോൺ നമ്പറും ഇപ്പോൾ തന്നെ വാങ്ങി വെക്കാം.')],
 'ലൊക്കേഷനും നമ്പറും\nമുൻകൂട്ടി വാങ്ങൂ!', topics.CTAS['check'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് കയറാൻ എത്തുമ്പോൾ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാൻ ബോർഡിംഗ് പോയിന്റ് ലൊക്കേഷൻ വാങ്ങുക. കോൺടാക്റ്റ് നമ്പറും മുൻകൂട്ടി സൂക്ഷിക്കുക. ലൊക്കേഷൻ നേരത്തെ വാങ്ങാറുണ്ടോ?',
 cap_en='Heading to Alleppey for a houseboat cruise? Get the exact boarding point location and contact details on WhatsApp in advance. Do you collect contact details before arriving?',
 cap_mg='Alappuzha-yil houseboat kayaraan ethumbol buddhimuttukal ozhivaakkaan boarding point location vaanguka. Contact number-um munkootti sookshikkuka. Location naerathe vaangaarundo?')

