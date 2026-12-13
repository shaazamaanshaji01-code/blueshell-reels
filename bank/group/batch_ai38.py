# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd184', 'big_gang', 'A', 'jetty', 'ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാം?\nമുൻകൂട്ടി ചോദിക്കാം', [('A', 'wide', 'അജ്മലേ, നമ്മുടെ വലിയ ഗ്രൂപ്പ് മുഴുവൻ ഒരു ബോട്ടിൽ തന്നെ പോകാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിന്റെയും ശേഷി വ്യത്യസ്തമാണ്. കൂടുതൽ ആളുകളുണ്ടെങ്കിൽ രണ്ടു ബോട്ട് വേണം.'), ('A', 'A', 'ആളുകളുടെ എണ്ണം അനുസരിച്ച് അനുയോജ്യമായ ബോട്ട് ഏതാണെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'നിങ്ങളുടെ യാത്ര സുഗമമാക്കാൻ അളവുകൾ വാട്ട്സ്ആപ്പിൽ മെസ്സേജായി ചോദിച്ച് വാങ്ങൂ.')],
 'ആളെണ്ണം അനുസരിച്ച്\nബോട്ട് തിരഞ്ഞെടുക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾ ഒരുമിച്ച് യാത്ര ചെയ്യുമ്പോൾ ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്ന് കൃത്യമായി ചോദിക്കണം. ആവശ്യമെങ്കിൽ രണ്ട് ബോട്ടുകൾ ബുക്ക് ചെയ്യേണ്ടി വരാം. എല്ലാ വിവരങ്ങളും വാട്ട്സ്ആപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുക. എത്ര പേരാണ് നിങ്ങളുടെ ഗ്രൂപ്പിലുള്ളത്?',
 cap_en='Check how many guests one houseboat can accommodate before booking for a large group. Depending on the size, you might need two boats. Get written confirmation on WhatsApp. How big is your group?',
 cap_mg='Oru houseboat-il ethra perkku kayaraam ennathu aadhayam chodikkaam. Aalenam kooduthal aanengil randu boat vendi varam. Ellam WhatsApp-il ezhuthi vaanguka. Ningalude group-il ethra perundu?')

duo('grd185', 'office_friends', 'A', 'balcony', 'രാത്രി പാട്ട് വെക്കാൻ പറ്റുമോ?\nനിയമം അറിഞ്ഞിരിക്കാം', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ടിൽ രാത്രി സമയത്ത് വലിയ ശബ്ദത്തിൽ പാട്ട് വെക്കാൻ കഴിയുമോ?'), ('V', 'V', 'അമ്മൂ, രാത്രിയിലെ സംഗീതത്തിനും ശബ്ദത്തിനും നിയന്ത്രണങ്ങൾ ഉള്ള ബോട്ടുകൾ ഉണ്ട്.'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും റൂട്ടും നിയമങ്ങളും വ്യത്യാസപ്പെട്ടിരിക്കുന്നു. ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'സംഗീത നിയമങ്ങളും സമയപരിധിയും വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് മെസ്സേജായി സൂക്ഷിക്കുക.')],
 'സംഗീത നിയമങ്ങൾ\nആദ്യം മനസ്സിലാക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രകളിൽ രാത്രി സമയത്ത് പാട്ട് വെക്കുന്നതിന് ചില നിബന്ധനകൾ ഉണ്ടാകാം. ബോട്ടിന്റെ റൂളുകൾ അനുസരിച്ച് മാറ്റങ്ങൾ വരാം. ബുക്കിങ്ങിന് മുൻപ് ഇക്കാര്യങ്ങൾ വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പുവരുത്തുക. യാത്രയിൽ സംഗീതം നിർബന്ധമാണോ?',
 cap_en='Music rules and night restrictions vary depending on the houseboat operator. Always inquire about audio limits before finalizing your trip. Ask and confirm all details via WhatsApp. Do you love music on trips?',
 cap_mg='Houseboat-il raathri paattu vekkaan pattumo ennathu aadhayam chodikkaam. Rules ooro boat-ലും maaraam. Ellam WhatsApp-il chodichu urappaakkuka. Ningalkku paattu ishtamaano?')

duo('grd186', 'college_friends', 'A', 'canal', 'ആളെണ്ണം പെട്ടെന്ന് മാറിയാൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'സുനിലേ, യാത്രയുടെ തൊട്ടുമുൻപ് കൂട്ടത്തിൽ ആളുകൾ കൂടിയാൽ പ്രശ്നമാകുമോ?'), ('V', 'V', 'പ്രിയേ, അതെ, ബോട്ടിലെ ബെഡ്റൂമുകളുടെ എണ്ണത്തിലും ശേഷിയിലും വ്യത്യാസം വരും.'), ('A', 'A', 'ആളെണ്ണം മാറിയാൽ എന്ത് ചെയ്യണം എന്ന് മുൻകൂട്ടി തന്നെ ചോദിക്കണം.'), ('V', 'wide', 'മാറ്റങ്ങൾ വന്നാൽ ഉണ്ടാകുന്ന കാര്യങ്ങൾ വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് വാങ്ങുക.')],
 'ആളെണ്ണത്തിലെ മാറ്റങ്ങൾ\nമുൻകൂട്ടി അറിയിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='യാത്രയ്ക്ക് തൊട്ടുമുൻപ് ആളുകളുടെ എണ്ണത്തിൽ മാറ്റം വന്നാൽ ബോട്ടിലെ മുറികളുടെ ലഭ്യത മാറിയേക്കാം. അതിനാൽ ആളെണ്ണം മാറിയാൽ എന്ത് ചെയ്യണമെന്ന് മുൻകൂട്ടി ചോദിക്കണം. വിവരങ്ങൾ വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക. യാത്ര മാറ്റിവെച്ചിട്ടുണ്ടോ?',
 cap_en='If your group size changes last minute, bedroom arrangements and boat suitability may vary. Always clarify policies regarding group size changes beforehand on WhatsApp. Has your group size ever changed last minute?',
 cap_mg='Trip-nu munpu aalenam mariyaal enthu cheyyanam ennathu aadhayam chodikkaam. Bedroom count maaraan saadhyatha undu. WhatsApp-il ezhuthi vaanguka. Ningalude trip plan maariyitto?')

duo('grd187', 'girls_trip', 'A', 'sunset', 'രണ്ട് ബോട്ട് വേണമെങ്കിൽ\nഎങ്ങനെ പ്ലാൻ ചെയ്യാം?', [('A', 'wide', 'ലിജോ, വലിയ സംഘത്തിന് ഒരൊറ്റ ബോട്ട് തികഞ്ഞില്ലെങ്കിൽ എങ്ങനെ ചെയ്യും?'), ('V', 'V', 'രശ്മീ, അങ്ങനെയെങ്കിൽ രണ്ട് ബോട്ടുകൾ ഒന്നിച്ച് യാത്ര ചെയ്യുന്ന രീതി ചോദിക്കാം.'), ('A', 'A', 'ക്രൂയിസിങ് സമയവും ഒന്നിച്ച് നിർത്തുന്നതും എങ്ങനെയാണെന്ന് ചോദിക്കണം.'), ('V', 'wide', 'രണ്ട് ബോട്ടിന്റെയും വിവരങ്ങൾ വാട്ട്സ്ആപ്പിൽ കൃത്യമായി വാങ്ങുക.')],
 'രണ്ട് ബോട്ടുകൾ\nകൃത്യമായി കോർഡിനേറ്റ് ചെയ്യൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് ഒരു ബോട്ട് തികയാതെ വരുമ്പോൾ രണ്ട് ബോട്ടുകൾ ബുക്ക് ചെയ്യാം. അവ ഒന്നിച്ച് സഞ്ചരിക്കുമോ എന്നും നിർത്തുന്ന സ്ഥലം ഒന്നാണോ എന്നും ചോദിക്കണം. എല്ലാ കാര്യങ്ങളും വാട്ട്സ്ആപ്പിൽ മെസ്സേജായി സൂക്ഷിക്കുക. നിങ്ങൾ കൂട്ടത്തോടെ യാത്ര പോകാറുണ്ടോ?',
 cap_en='When a single houseboat is not enough, two boats can be coordinated. Make sure to ask if cruising times and anchoring locations align. Confirm all details on WhatsApp. Do you travel in large groups?',
 cap_mg='Randu boat vendi വന്നാൽ avayude cruising time-um stopping place-um aadhayam chodikkaam. Details ellam WhatsApp-il vaanguka. Ningalude group trip plan eppozhaanu?')

duo('grd188', 'big_gang', 'A', 'veranda', 'ഗ്രൂപ്പ് യാത്രയിൽ റൂമുകൾ\nഎങ്ങനെ ക്രമീകരിക്കും?', [('A', 'wide', 'ബാലാ, എല്ലാവർക്കും കിടക്കാൻ ആവശ്യത്തിന് റൂമുകൾ ഉണ്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, ബോട്ടിലെ ബെഡ്റൂം എണ്ണം ഓരോ ബോട്ടിനും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'കൂടെയുള്ളവരുടെ എണ്ണത്തിന് അനുസരിച്ച് റൂമുകൾ ഉണ്ടെന്ന് ചോദിക്കണം.'), ('V', 'wide', 'റൂമുകളുടെ എണ്ണവും വിവരങ്ങളും വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങൂ.')],
 'ഈ വീഡിയോ കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ എല്ലാവർക്കും ആവശ്യമായ ബെഡ്റൂമുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കണം. ഓരോ ബോട്ടിന്റെയും മുറികളുടെ എണ്ണം വ്യത്യാസപ്പെടാം. പൂർണ്ണ വിവരങ്ങൾ വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങാൻ ഓർക്കുക. അലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure the houseboat has enough bedrooms for your entire group. Room counts vary per boat, so check options in advance. Get written details on WhatsApp. Send this video to a friend planning a trip to Alleppey.',
 cap_mg='Group trip-il ellavarkkum vendathra bedrooms undo ennathu aadhayam chodikkaam. Details ellam WhatsApp-il ezhuthi vaanguka. Alleppey trip plan cheyyunna koottukaaranu ee video ayachu kodukkoo.')

duo('grt189', 'office_friends', 'B', 'homestay', '3 കാര്യം: ഗ്രൂപ്പ് ബുക്കിങ്ങിന്\nമുൻപ് ചോദിക്കണം', [('A', 'wide', 'ജോമോനേ, ഗ്രൂപ്പായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ടീനേ, ഒന്ന് ആളുകളുടെ എണ്ണം, രണ്ട് പാട്ടിന്റെ നിയമം, മൂന്ന് റൂമുകൾ.'), ('A', 'A', 'ഈ കാര്യങ്ങൾ ബോട്ട് ഉടമയോട് മുൻകൂട്ടി ചോദിച്ച് വ്യക്തത വരുത്തണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്ട്സ്ആപ്പിൽ മെസ്സേജായി വാങ്ങി സൂക്ഷിക്കുക.')],
 'ചോദ്യങ്ങൾ ചോദിച്ച്\nയാത്ര സുരക്ഷിതമാക്കൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പ് യാത്രകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന 3 കാര്യങ്ങൾ: ആളെണ്ണം, സംഗീത നിയന്ത്രണങ്ങൾ, മുറികളുടെ ലഭ്യത. ഇവയൊക്കെ ബോട്ട് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം. വിവരങ്ങൾ വാട്ട്സ്ആപ്പിൽ സൂക്ഷിക്കുക. നിങ്ങളുടെ യാത്ര എപ്പോഴാണ്?',
 cap_en='3 crucial points to ask before booking a group houseboat: total guest limit, music policies, and bedroom availability. Always confirm these via WhatsApp message. When is your next trip planned?',
 cap_mg='Group trip plan cheyyumbol ee 3 karyanggal chodikkaam: aalenam, music rules, bedrooms. Details ellam WhatsApp-il ezhuthi vaanguka. Ningalude adutha trip eppozhaanu?')

