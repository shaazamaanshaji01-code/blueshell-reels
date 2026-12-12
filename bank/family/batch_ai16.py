# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd070', 'first_family_trip', 'B', 'houseboat', 'ആദ്യമായി കുടുംബത്തോടൊപ്പം\nയാത്ര ചെയ്യുമ്പോൾ റൂട്ട്\nമുൻകൂട്ടി അറിയാമോ?', [('A', 'wide', 'ബൈജൂ, ആദ്യ യാത്രയിൽ റൂട്ട് എപ്പോഴും ഒരേപോലെയാകില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, റൂട്ട് മാറുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കാമോ?'), ('A', 'A', 'റൂട്ടിന്റെ വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കൂ.')],
 'ആദ്യ യാത്ര.\nസന്തോഷകരമാക്കൂ.', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ റൂട്ടിനെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ആദ്യ യാത്ര സുരക്ഷിതമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='When planning your first family trip, always ask about the route in advance. Get all details confirmed in writing on WhatsApp for a smooth experience.',
 cap_mg='Aadhyamayi kudumbathodoppam trip chembod route munkootti chodikkan marakkathe. Ella vivarangalum whatsapp-il vaanguka.')

duo('fmt071', 'kids_small', 'A', 'canal', '3 കാര്യം:\nകുട്ടികളുമായി ബോട്ട് യാത്ര\nചെയ്യുമ്പോൾ ചോദിക്കേണ്ടത്!', [('A', 'wide', 'സുനിലേ, കുട്ടികളുടെ സുരക്ഷയ്ക്കായി ലൈഫ് ജാക്കറ്റ് ചോദിക്കണം.'), ('V', 'V', 'പ്രിയേ, കുട്ടികളുടെ സൈസ് കിട്ടുമോ എന്ന് ചോദിക്കുക.'), ('A', 'A', 'ഭക്ഷണത്തിന്റെ കാര്യവും മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'കുട്ടികളുടെ സുരക്ഷ\nഏറ്റവും പ്രധാനം.', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ ലൈഫ് ജാക്കറ്റ്, കുട്ടികളുടെ സൈസ്, ഭക്ഷണം എന്നിവയെക്കുറിച്ച് ചോദിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. വാട്സാപ്പിൽ ഇത് മുൻകൂട്ടി എഴുതി വാങ്ങുക.',
 cap_en='Three things to ask when traveling with kids: life jackets in child sizes, mild food, and getting everything confirmed in writing on WhatsApp.',
 cap_mg='3 karyam: kuttikalumaayi boat yatra cheyyumbol life jacket, food ennivaye patti chodikkuka. Whatsapp-il ezhuthi vaanguka.')

duo('fmd072', 'elders_trip', 'B', 'jetty', 'പ്രായമായവരെയും കൂട്ടി\nജെട്ടിയിൽ എത്തുമ്പോൾ\nഗ്യാപ് ശ്രദ്ധിക്കാറുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ജെട്ടിയും ബോബും തമ്മിലുള്ള ഗ്യാപ് പ്രയാസമാകാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, പ്രായമായവർക്ക് കയറാൻ ബുദ്ധിമുട്ടായാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'കയറുന്ന വഴിയിലെ പടവുകളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'സഹായം ഉറപ്പാക്കാൻ വാട്സാപ്പിൽ സംസാരിക്കാം.')],
 'പ്രായമായവരുടെ യാത്ര\nസുഖകരമാക്കൂ.', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവരെയും കൂട്ടി ജെട്ടിയിൽ എത്തുമ്പോൾ ബോബും ജെട്ടിയും തമ്മിലുള്ള ഗ്യാപ് ശ്രദ്ധിക്കണം. കയറാനുള്ള പടവുകളെക്കുറിച്ചും സഹായത്തെക്കുറിച്ചും മുൻകൂട്ടി ചോദിക്കുക.',
 cap_en='When elderly family members board, watch out for the gap between the jetty and the boat. Ask about steps and boarding help in advance.',
 cap_mg='Prayaamayavareyum kootti jetty-il ethumbol gapum padavukalum shradhikkuka. Sahayam munkootti whatsapp-il chodikkuka.')

duo('fmd073', 'joint_family', 'A', 'houseboat', 'വലിയ കുടുംബം ഒരേ\nബോട്ടിൽ യാത്ര\nചെയ്യാൻ ആഗ്രഹിക്കുന്നുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, വലിയ കുടുംബങ്ങൾക്ക് ഒരേ ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, അംഗങ്ങളുടെ എണ്ണം കൂടുമ്പോൾ എന്ത് ചെയ്യണം?'), ('A', 'A', 'അംഗങ്ങളുടെ പരിധി മുൻകൂട്ടി ചോദിച്ചറിയുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വലിയ കുടുംബത്തിന്\nഒരു ബോട്ട്.', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബങ്ങൾ ഒരേ ബോട്ടിൽ യാത്ര ചെയ്യുമ്പോൾ അംഗങ്ങളുടെ പരിധിയെക്കുറിച്ചും സൗകര്യങ്ങളെക്കുറിച്ചും മുൻകൂട്ടി ചോദിക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുക.',
 cap_en='Planning a trip with a large family? Always check the guest limits and facility details in advance and get them in writing on WhatsApp.',
 cap_mg='Valiya kudumbam oru boat-il trip povumbol angangalude paridhi munkootti chodichariyyuka. Whatsapp-il ezhuthi vaanguka.')

duo('fmd074', 'non_swimmers', 'A', 'houseboat', 'നീന്തൽ അറിയില്ലെങ്കിൽ\nഡെക്കിൽ ഇരിക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത് എന്താണ്?', [('A', 'wide', 'ബൈജൂ, നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ ഇരിക്കുമ്പോൾ പേടിയാകാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ലൈഫ് ജാക്കറ്റ് ഇടുന്നത് നിർബന്ധമാണോ?'), ('A', 'A', 'തുറന്ന ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കുക.'), ('V', 'wide', 'സുരക്ഷയ്ക്കായി ജാക്കറ്റ് ഉപയോഗിക്കുന്നത് ഉറപ്പാക്കൂ.')],
 'സുരക്ഷയാണ്\nഎപ്പോഴും പ്രധാനം.', topics.CTAS['family'][0], theme='faq',
 cap_ml='നീന്തൽ അറിയാത്തവർ തുറന്ന ഡെക്കിൽ ഇരിക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കണം. സുരക്ഷയ്ക്കായി ഇത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Non-swimmers should always wear life jackets on open decks for safety. Ask about safety gear availability before your trip.',
 cap_mg='Neendhal ariyathavar thuranna deck-il irikkumbol life jacket dharikkuka. Surakshakkayi ithu munkootti chodikkuka.')

duo('fmd075', 'kids_small', 'B', 'houseboat', 'കുട്ടികൾക്ക് എസി\nവേണമെങ്കിൽ സമയം\nശ്രദ്ധിക്കാറുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, എസി പ്രവർത്തിക്കുന്ന സമയം എല്ലായ്പ്പോഴും ഒരേപോലെയാകില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, കുട്ടികൾക്കായി എസി സമയം ചോദിക്കേണ്ടേ?'), ('A', 'A', 'പ്രവർത്തിക്കുന്ന സമയം മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'കുട്ടികൾക്ക് സുഖമായ്\nയാത്ര ചെയ്യാം.', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ boat അനുസരിച്ച് മാറും. ഇത് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.',
 cap_en='AC operating hours vary by boat. Check the timings in advance and get them confirmed in writing on WhatsApp when traveling with kids.',
 cap_mg='Kuttikalumaayi yatra cheyyumbol AC working hours boat anusarichu maarum. Ithu munkootti whatsapp-il chodikkuka.')

duo('fmd076', 'first_family_trip', 'A', 'houseboat', 'ആദ്യ ബോട്ട് യാത്ര\nചെയ്യുന്ന കുടുംബങ്ങൾക്ക്\nഈ വീഡിയോ അയക്കൂ!', [('A', 'wide', 'ബൈജൂ, ആദ്യമായി കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സംശയങ്ങൾ ഉണ്ടാകാം.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ കാര്യങ്ങളും മുൻകൂട്ടി എങ്ങനെ ചോദിച്ചറിയും?'), ('A', 'A', 'റൂട്ടും സമയവും സുരക്ഷയും വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'ഈ വീഡിയോ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')],
 'ആദ്യ യാത്രയ്ക്കായി\nഈ വീഡിയോ അയക്കൂ.', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിക്കാൻ ഓർമ്മിപ്പിക്കൂ.',
 cap_en='Planning a family boat trip for the first time? Send this video to your friends who need to know what to ask before they go.',
 cap_mg='Aadhyamayi family boat trip plan cheyyunna kootukarukku ee video ayachu kodukku. Route-um samayavum whatsapp-il chodikkan parayoo.')

