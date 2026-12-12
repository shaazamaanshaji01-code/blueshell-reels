# family: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd095', 'elders_trip', 'A', 'jetty', 'പ്രായമായവർക്ക് ബാത്ത്റൂം\nഉപയോഗം പ്രയാസമാണോ?', [('A', 'wide', 'അജ്മലേ, മുത്തശ്ശിക്ക് ബോട്ടിലെ ബാത്ത്റൂമിൽ കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, മുറികളുടെയും ബാത്ത്റൂമിന്റെയും സൗകര്യം മുൻകൂട്ടി ചോദിച്ചില്ലേ?'), ('A', 'A', 'അതെ, പ്രായമായവർക്ക് എളുപ്പത്തിൽ കയറാവുന്ന റൂമുകൾ ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'സംശയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തത വരുത്തൂ.')],
 'പ്രായമായവരുടെ സൗകര്യം\nവാട്സാപ്പിൽ ചോദിക്കൂ!', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവരുമായി യാത്ര ചെയ്യുമ്പോൾ റൂമുകളുടെയും ബാത്ത്റൂമുകളുടെയും സൗകര്യം മുൻകൂട്ടി ചോദിക്കണം. ബോട്ട് മാറുമ്പോൾ സൗകര്യങ്ങളും മാറാം. അതിനാൽ എല്ലാം വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. കൂടുതൽ വിവരങ്ങൾക്കായി മെസ്സേജ് അയക്കൂ.',
 cap_en='Check bedroom and bathroom accessibility for elders before booking. Details vary by boat, so clarify everything on WhatsApp. Send a message for more info.',
 cap_mg='Prayamayavarumaayi yatra cheyyumbol roomukaludeyum bathroomukaludeyum saukaryam munkootti chodikkanam. Boat maarumbol saukaryangalum maaraam. Athinaal ellam WhatsAppil chodichu urappaakkuka. Kooduthal vivarangalkkaayi message ayakkoo.')

duo('fmd096', 'kids_small', 'A', 'canal', 'കുട്ടികൾ ഡെക്കിൽ\nകളിക്കുമ്പോൾ പേടിയാണോ?', [('A', 'wide', 'സുനിലേ, കുട്ടികൾ ബോട്ടിൽ ഓടിനടക്കുമ്പോൾ വെള്ളത്തിൽ വീഴുമോ എന്ന് പേടിയാണ്.'), ('V', 'V', 'പ്രിയേ, മുകൾ തട്ടിലും വശങ്ങളിലും ശ്രദ്ധിച്ചാൽ പോരെ?'), ('A', 'A', 'അതെ, കുട്ടികളെ എപ്പോഴും വലിയവർ ഒപ്പം നിന്ന് ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'സുരക്ഷിതമായ യാത്രയ്ക്ക് ശ്രദ്ധ അത്യാവശ്യമാണ്.')],
 'കുട്ടികളെ എപ്പോഴും\nശ്രദ്ധയോടെ കരുതൂ!', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ ഓപ്പൺ ഡെക്കിലും മുകൾ തട്ടിലും എപ്പോഴും മുതിർന്നവരുടെ ശ്രദ്ധ വേണം. കുട്ടികൾക്ക് അനുയോജ്യമായ ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. യാത്രയിലെ സംശയങ്ങൾക്ക് മെസ്സേജ് അയക്കൂ.',
 cap_en='Always supervise children on upper decks and near boat edges. Ensure child-sized life jackets are available. Send us a message for your travel queries.',
 cap_mg='Kuttikalumaayi yatra cheyyumbol open deckilum mukal thattilum eppozhum muthirnavarude sraddha venam. Kuttikalkku anuyoajyamaaya life jacketukal undennu urappaakkuka. Yatrayile samsayangalkku message ayakkoo.')

duo('fmt099', 'elders_trip', 'A', 'jetty', '3 കാര്യം:\nമുതിർന്നവരുടെ യാത്രയ്ക്ക്!', [('A', 'wide', 'അജ്മലേ, പ്രായമായവരുമായി ബോട്ട് യാത്ര പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, കയറുന്ന വഴിയും ബാത്ത്റൂം സൗകര്യവും നോക്കേണ്ടേ?'), ('A', 'A', 'ബോട്ടിലേക്ക് കയറുന്ന ഗാപ്പും ബാത്ത്റൂം സൗകര്യവും ലൈഫ് ജാക്കറ്റും ഉറപ്പാക്കണം.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങൂ.')],
 'മുതിർന്നവരുടെ സൗകര്യം\nമുൻകൂട്ടി ചോദിക്കൂ!', topics.CTAS['family'][0], theme='tip',
 cap_ml='പ്രായമായവരുമായി യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ: ബോട്ടിൽ കയറുമ്പോഴുള്ള ഗാപ്പ്, ബാത്ത്റൂം സൗകര്യങ്ങൾ, കൃത്യമായ ലൈഫ് ജാക്കറ്റുകൾ. ഇവയെല്ലാം വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തത വരുത്തുക. സംശയങ്ങൾ താഴെ ചോദിക്കൂ?',
 cap_en='3 things for trips with elders: check the boarding gap, bathroom access, and proper life jackets. Confirm all details on WhatsApp. Leave your questions below.',
 cap_mg='Prayamayavarumaayi yatra cheyyumbol sraddhikkenda 3 kaaryangal: boatil kayarumbolulla gap, bathroom saukaryangal, krithyamaaya life jacketukal. Ivayellam WhatsAppil chodichu vyakthatha varuthuka. Samsayangal thazhe chodikkoo?')

