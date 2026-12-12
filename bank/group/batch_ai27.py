# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd130', 'big_gang', 'A', 'houseboat', 'ഒരു ബോട്ടിൽ എത്ര പേർ കയറാം?', [('A', 'wide', 'ബൈജൂ, വലിയ സംഘം വരുമ്പോൾ എത്ര പേർ കയറാം?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ഓരോ ബോട്ട് അനുമാസവും മാറും.'), ('A', 'A', 'ആളുകളുടെ എണ്ണം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'രണ്ട് ബോട്ട് വേണമോ എന്ന് ഉറപ്പിക്കുക.')],
 'ആളെണ്ണം കൃത്യമായി ചോദിക്കുക\nവാട്സാപ്പിൽ ഉറപ്പുവരുത്തുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ സംഘം യാത്ര പോകുമ്പോൾ ഓരോ ബോട്ടിലെയും ആളുകളുടെ പരിധി ചോദിച്ചു മനസ്സിലാക്കണം. രണ്ട് ബോട്ട് ആവശ്യമുണ്ടോ എന്ന് മുൻകൂട്ടി ഉറപ്പാക്കുക. നിങ്ങളുടെ സംഘത്തിൽ എത്ര പേരുണ്ട്?',
 cap_en='When traveling with a big group, always check the passenger limit for each boat. Confirm if two boats are needed beforehand. How many people are in your group?',
 cap_mg='Valiya sangam yathra pokumbol oro boatileyeum aalugalude paridhi chodichu manassilakkanam. Randu boat aavasyamundo ennu munkutti urappakkuka.')

duo('grd131', 'bachelor_trip', 'A', 'jetty', 'പാട്ട് വെക്കാൻ പറ്റുമോ?', [('A', 'wide', 'അജ്മലേ, ബാച്ചിലർ യാത്രകളിൽ പാട്ട് വെക്കാമോ?'), ('V', 'V', 'ഫാത്തിമാ, നിയമങ്ങൾ ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'സംഗീത നിയമങ്ങൾ ആദ്യം തന്നെ ചോദിച്ചറിയൂ.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'പാട്ട് വെക്കുന്ന നിയമങ്ങൾ\nആദ്യം തന്നെ ചോദിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='ബാച്ചിലർ യാത്രകളിൽ പാട്ട് വെക്കുന്നതിനെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ഓരോ ബോട്ടിനും അതിന്റേതായ നിയമങ്ങൾ ഉണ്ടാകും. നിങ്ങളുടെ യാത്രയിൽ സംഗീത നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Many have doubts about playing music on bachelor trips. Each boat has its own rules regarding this. What are the music rules for your trip?',
 cap_mg='Bachelor yathrakalil paattu vekkunnathinekkurichu palarkkum sansayamundu. Oro boatinum athinteyathaya niyamangal undakum.')

duo('grd132', 'office_friends', 'B', 'office', 'യാത്രയ്ക്ക് മുൻപ് ആളെണ്ണം കൂടിയാൽ?', [('A', 'wide', 'രാഹുലേ, യാത്രയ്ക്ക് തൊട്ടുമുമ്പ് ആളെണ്ണം കൂടിയാലോ?'), ('V', 'V', 'നേഹേ, അതിന് എന്ത് ചെയ്യണം എന്ന് അറിയാമോ?'), ('A', 'A', 'ആളുകൾ മാറുമ്പോൾ ഉടൻ തന്നെ ചോദിക്കുക.'), ('V', 'wide', 'മാറ്റങ്ങൾ വാട്സാപ്പിൽ രേഖപ്പെടുത്തി വെക്കൂ.')],
 'ആളെണ്ണം മാറുമ്പോൾ\nഉടൻ ചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='യാത്രയ്ക്ക് തൊട്ടുമുമ്പ് സംഘത്തിലെ ആളെണ്ണം കൂടിയാൽ എന്താണ് ചെയ്യേണ്ടത് എന്ന് അറിയാമോ? സമയബന്ധിതമായി കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങളുടെ ഓഫീസിൽ നിന്ന് എത്ര പേരുണ്ട്?',
 cap_en='Do you know what to do if the group size increases just before the trip? Understand things in a timely manner. How many people are joining from your office?',
 cap_mg='Yathraikku thottamumbu sangathile aalennam koodiyal enthanu cheyyേണ്ടathu ennu ariyamo? Samayabandhithamayi karyangal chodichu manassilakkuka.')

duo('grt134', 'girls_trip', 'B', 'home', '3 കാര്യം: ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ', [('A', 'wide', 'അരുണേ, പെൺകുട്ടികളുടെ യാത്രയിൽ 3 കാര്യം അറിയണം.'), ('V', 'V', 'സ്നേഹേ, ആളെണ്ണവും റൂമും പാട്ടും പ്രധാനമാണ്.'), ('A', 'A', 'ഇവയെല്ലാം ബോട്ടിനനുസരിച്ച് മാറും.'), ('V', 'wide', 'എല്ലാം മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കുക.')],
 'ഗ്രൂപ്പ് യാത്രകളിൽ\nഈ 3 കാര്യം ചോദിക്കുക', topics.CTAS['group'][0], theme='tip',
 cap_ml='പെൺകുട്ടികളുടെ യാത്രകളിൽ പ്രധാനമായും മൂന്ന് കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം. ആളെണ്ണം, ബെഡ്റൂം, പിന്നെ പാട്ട് വെക്കുന്ന നിയമങ്ങൾ. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="For girls' trips, mainly three things must be checked. Group size, bedrooms, and music rules. Send this to your friends.",
 cap_mg='Pennkuttikalude yathrakalil pradhanamayum moonu karyangal chodichu manassilakkanam. Aalennam, bedroom, pinne paattu vekkunnathu. Ithu koottukarkku ayachu kodukku.')

duo('grd135', 'big_gang', 'B', 'veranda', 'രണ്ട് ബോട്ട് വേണമെങ്കിൽ?', [('A', 'wide', 'ബാലാ, വലിയ സംഘത്തിന് രണ്ട് ബോട്ട് വേണോ?'), ('V', 'V', 'ശാന്തേ, അത് എങ്ങനെ കോർഡിനേറ്റ് ചെയ്യും?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും വിവരങ്ങൾ ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാട്സാപ്പിൽ വാങ്ങുക.')],
 'രണ്ട് ബോട്ട് വേണമെങ്കിൽ\nവിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘത്തിന് രണ്ട് ബോട്ട് ആവശ്യമായി വന്നാൽ എങ്ങനെയാണ് കാര്യങ്ങൾ ക്രമീകരിക്കേണ്ടത്? ഓരോ ബോട്ടിന്റെയും വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='If a large group needs two boats, how should things be coordinated? Understand the details of each boat beforehand. Send this info to your friend starting a shop.',
 cap_mg='Valiya sangathukku randu boat aavasyamayi vannal enganeyanu karyangal kramikക്കേണ്ടathu? Oro boatileyeum vivarangal chodichu manassilakkuka. Ithu koottukarkku ayachu kodukku.')

