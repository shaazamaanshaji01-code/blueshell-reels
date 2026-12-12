# family: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd081', 'kids_small', 'A', 'houseboat', 'കുട്ടികൾക്ക് എസി സമയം\nമാറുമോ? സൂക്ഷിക്കൂ!', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് പകൽ സമയത്തും എസി വേണമെന്ന് തോന്നി.'), ('V', 'V', 'ലക്ഷ്മീ, എസി പ്രവർത്തിക്കുന്ന സമയം ബോട്ടുകൾക്ക് അനുസരിച്ച് മാറും.'), ('A', 'A', 'കൃത്യമായ എസി സമയം വാട്സാപ്പിൽ ഉറപ്പുവരുത്തണം.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിച്ചാൽ കുട്ടികൾക്ക് യാത്ര സുഖകരമാകും.')],
 'എസി സമയം കൃത്യമായി\nവാട്സാപ്പിൽ ചോദിക്കൂ!', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ എസി പ്രവർത്തിക്കുന്ന സമയം മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിലും എസി സമയം വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='When traveling with kids, confirm the AC timings in advance. AC hours can vary depending on the boat. What doubts do you have?',
 cap_mg='Kuttikalumaayi yaathra cheyyumbol AC samayam munkootti chodikkanam. Ooro boattilum AC samayam vyathyaasappadam. Ningalude doubts comment cheyyoo?')

duo('fmd082', 'elders_trip', 'B', 'jetty', 'പ്രായമായവർക്ക് ബാത്ത്റൂം\nസൗകര്യം എങ്ങനെയെന്ന് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, മുത്തശ്ശിയെയും കൂട്ടി യാത്ര ചെയ്യുമ്പോൾ ആശങ്കയുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, റൂമിലേക്കും ബാത്ത്റൂമിലേക്കും എളുപ്പത്തിൽ കയറാൻ പറ്റുമോ എന്ന് നോക്കണം.'), ('A', 'A', 'ഇവയുടെ വിവരങ്ങൾ വാട്സാപ്പിൽ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'പ്രായമായവർക്ക് അനുയോജ്യമായ സൗകര്യം ഉറപ്പാക്കാം.')],
 'മുത്തശ്ശിക്കായി സൗകര്യങ്ങൾ\nനേരത്തെ ചോദിക്കൂ!', topics.CTAS['family'][0], theme='faq',
 cap_ml='പ്രായമായവർക്ക് ബാത്ത്റൂം ഉപയോഗിക്കാനും മുറികളിലേക്ക് കടക്കാനും എളുപ്പമാണോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം. ഒരോ ബോട്ടിലെയും ഘടന വ്യത്യസ്തമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് ബയോ സന്ദർശിക്കൂ.',
 cap_en='Check bathroom and bedroom accessibility for elders before booking. Room layouts vary by boat. Visit our bio for details.',
 cap_mg='Praayamaayavarkku bathroom use cheyyaan eluppamaano enn munkootti chodikkanam. Boattu anusarichu maattam undaakam. Bio vasaana info kanuu.')

duo('fmd083', 'joint_family', 'B', 'canal', 'വലിയ കുടുംബത്തിന്\nറൂമുകൾ തികയുമോ?', [('A', 'wide', 'സുനിലേ, എല്ലാവരും ഒരുമിച്ച് പോകുമ്പോൾ മുറികൾ തികയുമോ എന്ന ഭയം.'), ('V', 'V', 'പ്രിയേ, മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിലെയും മുറികളുടെ എണ്ണം വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'നേരത്തെ എഴുതി വാങ്ങിയാൽ ആശങ്ക ഒഴിവാക്കാം.')],
 'മുറികളുടെ എണ്ണം\nവാട്സാപ്പിൽ വാങ്ങൂ!', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബങ്ങൾക്ക് അനുയോജ്യമായ മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും വാട്സാപ്പിൽ ഉറപ്പാക്കണം. ഓരോ ബോട്ടും വ്യത്യസ്തമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ?',
 cap_en='Confirm bedroom count and guest limits via WhatsApp for large family trips. Facilities change with each boat. Got questions? Ask below!',
 cap_mg='Valiya kudumbangalude yaathraykk room count WhatsAppil choikkanam. Ooro boattum maari varum. Ningalude doubt comment cheyyoo?')

duo('fmd085', 'first_family_trip', 'A', 'balcony', 'നാട്ടിൽ എത്തുന്ന\nഗൾഫുകാരന് ഇത് അയക്കൂ!', [('A', 'wide', 'വിവേക്, ആദ്യമായി കുടുംബത്തോടെ യാത്ര പ്ലാൻ ചെയ്യുകയാണ്.'), ('V', 'V', 'അമ്മൂ, ചെക്ക് ഇൻ സമയവും റൂട്ടും വാട്സാപ്പിൽ മുൻകൂട്ടി വാങ്ങണം.'), ('A', 'A', 'ദിവസവും ബോട്ടും അനുസരിച്ച് സമയത്തിൽ മാറ്റമുണ്ടാകാം.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ യാത്ര സന്തോഷമുള്ളതാക്കാം.')],
 'യാത്ര പ്ലാൻ ചെയ്യുന്ന\nഗൾഫുകാരന് അയക്കൂ!', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുടുംബത്തോടൊപ്പം ആദ്യമായി യാത്ര പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ. സമയം മുൻകൂട്ടി വാട്സാപ്പിൽ ഉറപ്പാക്കണം. ഈ വീഡിയോ ഗൾഫിലുള്ള ഇക്കയ്ക്ക് അയക്കൂ.',
 cap_en='Plan your family trip right by confirming timings via WhatsApp in advance. Send this reel to a brother in the Gulf!',
 cap_mg='Kudumbathode first yaathra plan cheyyunna pravaasikalkku idhu ayachu kodukkoo. WhatsAppil timings urappaakkoo. Ee reel Gulfilulla ikkaykku ayyakku.')

duo('fmt086', 'kids_small', 'A', 'houseboat', '3 കാര്യം:\nകുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ!', [('A', 'wide', 'ബൈജൂ, കുട്ടികളുമായി പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, അളവിനനുയോജ്യമായ ലൈഫ് ജാക്കറ്റ് ഉറപ്പാക്കുക.'), ('A', 'A', 'മുകളിലെ ഡെക്കിൽ കുട്ടികളെ എപ്പോഴും ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'എരിവ് കുറഞ്ഞ ഭക്ഷണം വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'കുട്ടികളുടെ സുരക്ഷ\nമുൻകൂട്ടി ഉറപ്പാക്കൂ!', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുട്ടികളുമായി ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ലൈഫ് ജാക്കറ്റും മേൽനോട്ടവും കൃത്യമായി ഉറപ്പാക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റിൽ അറിയിക്കൂ?',
 cap_en="Keep these tips in mind when traveling with young children on boats. Always ensure kids' size life jackets. Share your doubts in the comments!",
 cap_mg='Kuttikalumaayi boattil poyal ee kaaryangal sradhikkoo. Kids size life jacket urappaakkanam. Ningalude doubts comment cheyyoo?')

