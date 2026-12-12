# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd087', 'first_family_trip', 'B', 'houseboat', 'ആദ്യ യാത്രയിലെ റൂട്ട് അറിയാമോ?\nചോദ്യങ്ങൾ ചോദിക്കൂ!\nവാട്സാപ്പിൽ ഉറപ്പാക്കൂ.', [('A', 'wide', 'ബൈജൂ, ആദ്യമായി പോകുമ്പോൾ റൂട്ട് എങ്ങനെയെന്ന് അറിയാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാവർക്കും ഒരേ റൂട്ട് തന്നെയാണോ ലഭിക്കുന്നത്?'), ('A', 'A', 'റൂട്ട് ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങി എഴുതിയെടുക്കൂ.')],
 'റൂട്ട് മാറിപ്പോകാതെ\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യമായി ബോട്ട് യാത്ര പോകുമ്പോൾ റൂട്ട് എങ്ങനെയെന്ന് പലർക്കും സംശയമുണ്ട്. ഓരോ ബോട്ടിനും ദിവസത്തിനും റൂട്ട് വ്യത്യാസപ്പെടാം. യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. നിങ്ങളുടെ ആദ്യ യാത്ര എങ്ങനെയുണ്ടായിരുന്നു?',
 cap_en='Wondering about the route on your first houseboat trip? It varies by boat and day. Always ask and get it in writing on WhatsApp before going. How was your first trip?',
 cap_mg='Aadhyamayi boat yathra pokumbol route enganeyennu chinthikkunnundo? It varies by boat and day. Ask on WhatsApp in advance. Ningalude aadhya yathra enganeyundayirunnu?')

duo('fmd088', 'joint_family', 'B', 'jetty', 'വലിയ കുടുംബം ഒരേ ബോട്ടിലോ?\nസൗകര്യങ്ങൾ നോക്കണം!\nചോദിച്ചു മനസ്സിലാക്കൂ.', [('A', 'wide', 'അജ്മലേ, വലിയ കുടുംബത്തോടൊപ്പം ഒരേ ബോട്ടിൽ യാത്ര ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, മുറികളും അതിഥി പരിധിയും എത്രയാണെന്ന് അറിയാമോ?'), ('A', 'A', 'ഇവയെല്ലാം ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ബോട്ടുകാരോട് ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കൂ.')],
 'വലിയ കുടുംബ യാത്രയ്ക്ക്\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='വലിയ കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ മുറികളുടെ എണ്ണവും അതിഥി പരിധിയും വളരെ പ്രധാനമാണ്. ഇത് ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. വലിയ കുടുംബത്തോടൊപ്പം യാത്ര ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Planning a trip with a large family? Room counts and guest limits vary by boat. Always check and get details in writing on WhatsApp. Have you traveled with a large group?',
 cap_mg='Valiya kudumbathoppam boat yathra cheyyumbol roomukalude ennathum limitum manassilakkanam. Ethu boat anucharichu maarum. WhatsAppil chodichu urappakkuka. Big family trip poyittundo?')

duo('fmd089', 'non_swimmers', 'B', 'canal', 'നീന്തൽ അറിയാത്തവർ ഡെക്കിലാണോ?\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ!\nസുരക്ഷ പ്രധാനം.', [('A', 'wide', 'സുനിലേ, നീന്തൽ അറിയാത്തവർ തുറന്ന ഡെക്കിൽ ഇരിക്കുമ്പോൾ ശ്രദ്ധിക്കണോ?'), ('V', 'V', 'പ്രിയേ, എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ലഭിക്കുമോ?'), ('A', 'A', 'തുറന്ന ഡെക്കിൽ ഇരിക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കണം.'), ('V', 'wide', 'സുരക്ഷയ്ക്കായി ഇത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'നീന്തൽ അറിയില്ലെങ്കിൽ\nലൈഫ് ജാക്കറ്റ് ധരിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='നീന്തൽ അറിയാത്തവർ തുറന്ന ഡെക്കിൽ ഇരിക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കുന്നത് സുരക്ഷയ്ക്ക് അത്യാവശ്യമാണ്. കുട്ടികളുടെ അളവിലുള്ളവ അടക്കം ലഭ്യമാണോ എന്ന് ചോദിക്കുക. സുരക്ഷയെക്കുറിച്ച് നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Non-swimmers on open decks should always wear life jackets. Sizes vary, so check for kids as well. How do you ensure safety on boat trips?',
 cap_mg='Neenthal ariyathavar thuranna deckil irikkumbol life jacket dharikkanam. Sizes vary, so check in advance. Ningal enganeyanu safety urappakkarullathu?')

duo('fmd090', 'kids_small', 'B', 'houseboat', 'കുട്ടികളുടെ ഭക്ഷണം ചോദിച്ചോ?\nസമയം ശ്രദ്ധിക്കണം!\nമുൻകൂട്ടി അറിയൂ.', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്കുള്ള ഭക്ഷണം യാത്രയ്ക്ക് മുൻപ് ചോദിക്കാറുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, എസി സമയവും മെനുവും എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('A', 'A', 'ഇവ ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെനുവും എസി സമയവും ചോദിച്ചു വാങ്ങുക.')],
 'കുട്ടികളുടെ ഭക്ഷണത്തിനായി\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടிகளுடன் യാത്ര ചെയ്യുമ്പോൾ അവരുടെ ഭക്ഷണവും എസി സമയവും വളരെ പ്രധാനമാണ്. ഇവ ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. കുട്ടികളുമായി യാത്ര ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഈ വിവരം പങ്കുവെയ്ക്കൂ.',
 cap_en='Traveling with kids? Food and AC hours vary by boat and day. Always ask for the menu and timings on WhatsApp. Share this with parents planning a trip.',
 cap_mg='Kuttikalude bhakshanam, AC samayam ethokke boat anucharichu maarum. WhatsAppil chodichu urappakkuka. Share this with parents who need it.')

duo('fmt091', 'elders_trip', 'A', 'jetty', '3 കാര്യം: പ്രായമായവർക്കായി!\nബോട്ടിൽ കയറുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'അജ്മലേ, പ്രായമായവരെ കൂട്ടി ബോട്ടിൽ കയറുമ്പോൾ ബുദ്ധിമുട്ട് തോന്നാറുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടുമായുള്ള ഗ്യാപ്പ് ശ്രദ്ധിച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'പടികളും ഗ്യാപ്പും കടന്ന് കയറാൻ സഹായിക്കുന്നതെങ്ങനെ?'), ('V', 'wide', 'ബാത്ത്റൂം സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'പ്രായമായവരുടെ യാത്രയ്ക്ക്\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='പ്രായമായവരെ കൂട്ടി യാത്ര ചെയ്യുമ്പോൾ ജെട്ടിയും ബോട്ടുമായുള്ള ഗ്യാപ്പും പടികളും ശ്രദ്ധിക്കണം. ബാത്ത്റൂം സൗകര്യങ്ങളും മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വിവരം പ്രായമായ മാതാപിതാക്കളുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Traveling with elders? Check boarding steps, the gap between the jetty and boat, and bathroom access. Send this to someone planning a family trip.',
 cap_mg='Prayamullavare kooti yathra cheyyumbol jetty-um boat-um thammilulla gapum padikalum manassilakkanam. Send this to someone who needs it.')

duo('fmd092', 'joint_family', 'B', 'houseboat', 'എസി സമയം മാറുമോ?\nകുടുംബ യാത്രയിൽ\nശ്രദ്ധിക്കുക.', [('A', 'wide', 'ബൈജൂ, ബോട്ടിലെ എസി പ്രവർത്തിക്കുന്ന സമയം എല്ലായിടത്തും ഒരേപോലെയാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറുമോ?'), ('A', 'A', 'എസി സമയവും മറ്റ് ക്രമീകരണങ്ങളും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പുവരുത്തുക.')],
 'എസി സമയം അറിയാൻ\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ബോട്ടിലെ എസി പ്രവർത്തിക്കുന്ന സമയം എല്ലാ ദിവസവും ഒരുപോലെ ആയിരിക്കില്ല. ഓരോ ബോട്ടിനും ഇത് വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC operating hours on boats vary by operator and day. Always check the exact hours on WhatsApp before your trip. Send this to a friend who needs it.',
 cap_mg='AC working hours boat anucharichu maarum. WhatsAppil chodichu urappakkuka. Send this to your friend.')

duo('fmd093', 'first_family_trip', 'B', 'balcony', 'ആദ്യ യാത്ര പോകുന്നുവോ?\nഈ അബദ്ധം\nപാടില്ല.', [('A', 'wide', 'വിവേക്, ആദ്യമായി കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര പോകുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, റൂട്ടും ക്രൂസിംഗ് സമയവും എല്ലാവർക്കും ഒരേപോലെയാണോ?'), ('A', 'A', 'ഇവ ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങി യാത്ര ചെയ്യുക.')],
 'ആദ്യ യാത്രയ്ക്കായി\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര പോകുന്നവർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. റൂട്ടും ക്രൂസിംഗ് സമയവും ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. ആദ്യ യാത്ര പോകുന്ന ആ സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='Send this video to your friend starting their first family boat trip. Routes and cruising hours vary by boat. Always ask on WhatsApp. Send this to that friend.',
 cap_mg='Aadhyamayi boat yathra pokunna koottukarkku ee video anachu kodukku. Routeum cruising hoursum boat anucharichu maarum. Send this to that friend.')

