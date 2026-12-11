# family: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd034', 'elders_trip', 'B', 'jetty', 'പ്രായമായവർക്ക് ബോട്ടിൽ കയറാൻ\nഎളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, മുത്തശ്ശിയെയും കൊണ്ട് ബോട്ടിൽ കയറാൻ പേടിയാണ്.'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിൽ വലിയ വിടവ് ഉണ്ടാകുമോ?'), ('A', 'A', 'കയറാൻ പടികൾ ഉണ്ടോയെന്ന് നേരത്തെ ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ഇത് കൃത്യമായി ചോദിച്ച് ഉറപ്പാക്കൂ.')],
 'മുത്തശ്ശിമാർക്ക് സുരക്ഷിതമായി\nയാത്ര ചെയ്യാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവരുമായി ബോട്ടിൽ പോകുമ്പോൾ ബോർഡിങ് രീതി വ്യക്തമായി ചോദിക്കണം. പടികളും ജെട്ടിയും തമ്മിലുള്ള വിടവും മാറ്റങ്ങളും നേരത്തെ മനസ്സിലാക്കാം. വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ വീട്ടിലെ മുത്തശ്ശിയുമായി യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='When traveling with elders, ask about the boarding facilities in advance. Clarify details about steps and gaps via WhatsApp. Are you planning a boat trip with your grandparents?',
 cap_mg='Praayamayavarumayi boatil pokumpol boarding reethi vyakthamayi chodikkanam. Vivarangal WhatsAppil vanguka. Ningalude veettile muthashiyumayi yathra plan cheyyunundo?')

duo('fmd036', 'non_swimmers', 'B', 'canal', 'നീന്തൽ അറിയില്ലെങ്കിൽ\nഡെക്കിൽ നിൽക്കാമോ?', [('A', 'wide', 'സുനിലേ, നീന്തൽ അറിയാത്തവർ ഓപ്പൺ ഡെക്കിൽ ഇറങ്ങാൻ പേടിയാണ്.'), ('V', 'V', 'പ്രിയേ, സുരക്ഷ ഉറപ്പാക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'നീന്തൽ അറിയില്ലാത്തവർ എപ്പോഴും ലൈഫ് ജാക്കറ്റ് ഇടണം.'), ('V', 'wide', 'സുരക്ഷാ മുൻകരുതലുകൾ നേരത്തെ ചോദിക്കണം.')],
 'നീന്തൽ അറിയില്ലെങ്കിലും\nധൈര്യമായി യാത്ര ചെയ്യാം', topics.CTAS['family'][0], theme='new',
 cap_ml='നീന്തൽ അറിയാത്തവർ ഓപ്പൺ ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് നിർബന്ധമായും ധരിക്കണം. സുരക്ഷാ ഉപകരണങ്ങൾ ലഭ്യമാണെന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഇതിനായി വാട്സാപ്പിൽ ബന്ധപ്പെടാം. നീന്തൽ അറിയാത്തവർ കുടുംബത്തിലുണ്ടോ?',
 cap_en='Non-swimmers must wear life jackets on open decks at all times. Confirm the availability of safety gear via WhatsApp before your trip. Is anyone in your family a non-swimmer?',
 cap_mg='Neenthal ariyoathaavar open deckil nilkkumpol life jacket nirmbandhamayum dharikkanam. Vivarangal WhatsAppil chodikkaam. Neenthal ariyathavar kudumbathilundo?')

duo('fmd037', 'joint_family', 'A', 'veranda', 'കുടുംബത്തോടൊപ്പം യാത്ര\nപ്ലാൻ ചെയ്യുന്ന ഗൾഫുകാർക്ക്!', [('A', 'wide', 'ബാലാ, നാട്ടിൽ വരുമ്പോൾ കുടുംബവുമായി ബോട്ടിൽ പോകണം.'), ('V', 'V', 'ശാന്തേ, എത്ര മുറികൾ വേണമെന്ന് എങ്ങനെ തീരുമാനിക്കും?'), ('A', 'A', 'ബെഡ്റൂം എണ്ണവും ആളുകളുടെ പരിധിയും ചോദിക്കണം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങി വെയ്ക്കാം.')],
 'ഗൾഫിലുള്ള ഇക്കയ്ക്ക്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബെഡ്റൂമുകളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും വ്യക്തമായി ചോദിക്കണം. വാട്സാപ്പിൽ കാര്യങ്ങൾ ഉറപ്പാക്കുന്നത് സൗകര്യപ്രദമാണ്. നാട്ടിൽ വരാൻ തയ്യാറെടുക്കുന്ന പ്രവാസികൾക്ക് ഇത് അയക്കൂ.',
 cap_en='When planning a family trip, check the number of bedrooms and guest limits in advance. Get all details written down on WhatsApp. Send this video to your family member in the Gulf!',
 cap_mg='Kudumbathodoppam boat yathra plan cheyyumpol bedroom eennavum guest limitum vyakthamayi chodikkanam. Naattil varan tayyaredukkunna pravasikalkku ithu ayakkoo.')

duo('fmd038', 'kids_small', 'A', 'balcony', 'മുകളിലത്തെ ഡെക്കിൽ\nകുട്ടികൾ സുരക്ഷിതരാണോ?', [('A', 'wide', 'വിവേക്, കുട്ടികൾ അപ്പർ ഡെക്കിൽ കളിക്കുമ്പോൾ പേടിയാണ്.'), ('V', 'V', 'അമ്മൂ, അവിടെ പ്രത്യേക ശ്രദ്ധ വേണമെന്നുണ്ടോ?'), ('A', 'A', 'കുട്ടികളെ എപ്പോഴും മുതിർന്നവർ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'ചെറിയ സൈസ് ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കൂ.')],
 'കുട്ടികളുടെ സുരക്ഷ\nഎപ്പോഴും ഉറപ്പാക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിന്റെ അപ്പർ ഡെക്കിലും അരികുകളിലും കുട്ടികളെ എപ്പോഴും മുതിർന്നവർ നിരീക്ഷിക്കണം. കുട്ടികൾക്കുള്ള ചെറിയ ലൈഫ് ജാക്കറ്റുകൾ ലഭ്യമാണോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കാം. കുട്ടികളുമായി യാത്ര ചെയ്യാൻ പദ്ധതിയുണ്ടോ?',
 cap_en='Ensure adults supervise children on the upper deck and edges at all times. Confirm small-sized life jackets on WhatsApp. Are you planning a trip with kids soon?',
 cap_mg='Houseboattinte upper deckil kuttikale eppozhum muthirnavar nireekshikkanam. Kuttikalkkulla life jacket vyakthamayi WhatsAppil chodikkaam. Kuttikalumayi yathra cheyyan padhathiyundo?')

duo('fmd039', 'first_family_trip', 'A', 'home', 'ആദ്യ ബോട്ട് യാത്രയിൽ\nസമയം മാറുമോ?', [('A', 'wide', 'അരുണേ, ആദ്യമായി പോകുമ്പോൾ സമയ കാര്യങ്ങളിൽ സംശയമുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, റൂട്ടും സമയവും എല്ലാവർക്കും ഒന്നുതന്നെയാണോ?'), ('A', 'A', 'റൂട്ടും സമയവും ഓരോ ദിവസവും മാറാം.'), ('V', 'wide', 'ചെക്ക് ഇൻ സമയങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'യാത്രാ സമയങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയുടെ റൂട്ടും എസി സമയവും ചെക്ക് ഇൻ ചെക്ക് ഔട്ട് സമയങ്ങളും മാറ്റങ്ങൾക്ക് വിധേയമാണ്. യാത്രക്ക് മുൻപ് ഇവ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. ആദ്യമായി ഹൗസ്ബോട്ടിൽ കയറാൻ പോവുകയാണോ?',
 cap_en='Cruising routes, AC hours, and check-in times vary. Always ask and confirm these details on WhatsApp before booking. Is this your first time taking a houseboat trip?',
 cap_mg='Houseboat yathrayude routum AC samayavum maattangalkku vidheyamannu. Yathrakku munpu ivai WhatsAppil chodichu urappaakkuka. Aadhyamayi houseboatil kayaran povukayano?')

duo('fmt040', 'elders_trip', 'B', 'veranda', '4 കാര്യം: പ്രായമായവരുമായി\nയാത്ര ചെയ്യുമ്പോൾ!', [('A', 'wide', 'ബാലാ, പ്രായമായവർക്ക് ടോയ്\u200cലറ്റ് ഉപയോഗിക്കാൻ എളുപ്പമാണോ?'), ('V', 'V', 'ശാന്തേ, ബോട്ടിലെ ബാത്ത്റൂം സൗകര്യങ്ങൾ എങ്ങനെയറിയും?'), ('A', 'A', 'മുറിയിലേക്കുള്ള വഴിയും ബാത്ത്റൂം സൗകര്യവും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കാം.')],
 'സൗകര്യങ്ങൾ ചോദിച്ച്\nയാത്ര സുരക്ഷിതമാക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='പ്രായമായവരുമായി യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ മനസ്സിലാക്കൂ. ബാത്ത്റൂം സൗകര്യങ്ങളും ബെഡ്റൂം ആക്സസും ബോർഡിങ് രീതികളും നേരത്തെ ചോദിക്കണം. വിവരങ്ങൾ വാട്സാപ്പിൽ ഉറപ്പാക്കാം. പ്രായമായവർ ഒപ്പമുണ്ടോ?',
 cap_en='Here are crucial things to check when traveling with elders. Confirm bathroom accessibility, bedroom access, and boarding help via WhatsApp. Are you traveling with elderly family members?',
 cap_mg='Praayamayavarumayi yathra cheyyumpol sredhikkeenda karyangal manassilaakku. Bathroom soukaryangalum boarding reethiyum WhatsAppil chodichu urappaakkam. Praayamayavar oppamundo?')

