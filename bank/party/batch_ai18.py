# party: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd079', 'birthday', 'A', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ\nഡെക്കറേഷൻ ലൈറ്റുകൾ\nഅപകടമാണോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ ആഘോഷത്തിന് വലിയ ഡെക്കറേഷൻ ലൈറ്റുകൾ സെറ്റ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിലെ കറന്റും സുരക്ഷയും എങ്ങനെയാണ് നോക്കുന്നത്?'), ('A', 'A', 'ഡെക്കറേഷൻ എന്തൊക്കെ ബോട്ട് ഉടമ ചെയ്യും എന്നത് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കണം.'), ('V', 'wide', 'സുരക്ഷിതമായ അലങ്കാരങ്ങൾ മാത്രം ഡെക്കിൽ ഉപയോഗിക്കുക.')],
 'ഡെക്കറേഷൻ വിവരങ്ങൾ\nഎഴുതി വാങ്ങൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കുമ്പോൾ അലങ്കാരങ്ങൾ എങ്ങനെ വേണമെന്ന് നേരത്തെ അറിയണം. എന്തൊക്കെ ബോട്ട് ഉടമ നൽകും, എന്തൊക്കെ നമ്മൾ കൊണ്ടുവരണം എന്ന് വാട്സാപ്പിൽ ചോദിക്കുക. സുരക്ഷ മുൻനിർത്തി വേണം ആഘോഷങ്ങൾ പ്ലാൻ ചെയ്യാൻ. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Planning a birthday on a houseboat? Always confirm decoration details with the operator in writing via WhatsApp. Keep safety in mind while decorating the deck. What are your thoughts on this?',
 cap_mg='Houseboatil birthday plan cheyyumpol decoration details nerathe choichu urappaakku. Operating team enthellam tharum ennath WhatsAppil chodikkuka. Ningalude abhiprayangal enthokka aanu?')

duo('ptd080', 'anniversary', 'A', 'balcony', 'ആനിവേഴ്സറി ആഘോഷം\nസർപ്രൈസ് ഭക്ഷണം\nകിട്ടുമോ?', [('A', 'wide', 'വിവേക്, ആനിവേഴ്സറിക്ക് പ്രത്യേക ഭക്ഷണം അവർ ഒരുക്കി തരുമോ?'), ('V', 'V', 'അമ്മൂ, മെനുവും സർപ്രൈസ് ടൈമിംഗും എങ്ങനെ ശരിയാക്കും?'), ('A', 'A', 'സ്പെഷ്യൽ മെനുവും സമയവും വാട്സാപ്പിൽ ചോദിച്ചു മെസ്സേജ് ആയി വാങ്ങണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിംഗ് യാത്ര കൂടുതൽ സന്തോഷമുള്ളതാക്കും.')],
 'മെനു വിവരങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി യാത്രയിൽ പ്രത്യേക ഭക്ഷണം ആഗ്രഹിക്കുന്നുണ്ടെങ്കിൽ ബോട്ട് ഉടമയോട് നേരത്തെ ചോദിക്കണം. ഓരോ ബോട്ടിലും മെനുവും സമയവും വ്യത്യസ്തമായിരിക്കും. യാത്ര പ്ലാൻ ചെയ്യുന്ന പങ്കാളിക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a special anniversary meal on the boat? Always clarify the menu and timing with the operator beforehand on WhatsApp. Send this video to your partner planning the trip.',
 cap_mg='Anniversary yathrayil special food venamenkil operatorodu nerathe ചോദിക്കണം. Menu details WhatsAppil urappaakkuka. Ee video ningalude partnerku ayachu kodukku.')

duo('ptd081', 'proposal', 'A', 'sunset', 'പ്രൊപ്പോസൽ പ്ലാൻ\nബോട്ടിന്റെ ടൈമിംഗ്\nതെറ്റിയാൽ?', [('A', 'wide', 'ലിജോ, സൺസെറ്റ് സമയത്ത് പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ചെയ്താൽ നടക്കുമോ?'), ('V', 'V', 'രശ്മീ, യാത്രാ സമയവും നിർത്തുന്ന സമയവും എങ്ങനെ അറിയും?'), ('A', 'A', 'ക്രൂയിസിംഗ് സമയവും സർപ്രൈസ് ടൈമിംഗും വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിക്കുക.'), ('V', 'wide', 'നേരത്തെ പ്ലാൻ ചെയ്താൽ മനോഹരമായ നിമിഷം സ്വന്തമാക്കാം.')],
 'ടൈമിംഗ് വിവരങ്ങൾ\nമെസ്സേജ് ചെയ്യൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='പ്രൊപ്പോസൽ പോലുള്ള പ്രധാന നിമിഷങ്ങൾ പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ടിന്റെ യാത്രാ സമയം വ്യക്തമായി മനസ്സിലാക്കണം. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a proposal during sunset? Make sure to confirm the cruising hours and timing with the boat operator in writing. What are your doubts about boat trips?',
 cap_mg='Proposal plan cheyyumpol cruising hours nerathe choichu urappaakkuka. Ellam WhatsAppil message aayi vaanguka. Ningalude doubts comment cheyyoo.')

duo('ptd082', 'baby_shower', 'B', 'veranda', 'വളകാപ്പ് ചടങ്ങ്\nഗസ്റ്റ് ലിമിറ്റ്\nഎത്രയാണ്?', [('A', 'wide', 'ബാലാ, വളകാപ്പ് ചടങ്ങിന് കുടുംബത്തിലെ എല്ലാവരെയും കയറ്റാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, ആളുകളുടെ എണ്ണത്തിൽ പരിധിയുണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ടിലും കയറ്റാവുന്ന ആളുകളുടെ എണ്ണം വ്യത്യസ്തമാണ്, വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായ ആഘോഷത്തിന് ആളുകളുടെ എണ്ണം പ്രധാനമാണ്.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nഎഴുതി വാങ്ങൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='വളകാപ്പ് ആഘോഷങ്ങൾക്ക് ആളുകളെ ക്ഷണിക്കുമ്പോൾ ബോട്ടിന്റെ ഗസ്റ്റ് ലിമിറ്റ് കൃത്യമായി അറിയണം. പരിധി അറിയാൻ ബോട്ട് ഉടമയോട് വാട്സാപ്പിൽ മെസ്സേജ് ചെയ്യുക. യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='Planning a baby shower on a boat? Guest limits vary for each boat, so always confirm the capacity with the operator on WhatsApp. Send this to a friend planning an event.',
 cap_mg='Baby shower plan cheyyumpol boat guest limit nerathe choikkuka. WhatsAppil details urappaakkuka. Ee video ningalude koottukaarkku ayachu kodukku.')

duo('ptd083', 'reunion', 'B', 'home', 'കൂട്ടുകാരുടെ റീയൂണിയൻ\nറൂട്ട് ആര്\nതീരുമാനിക്കും?', [('A', 'wide', 'അരുണേ, റീയൂണിയൻ യാത്രയിൽ നമുക്ക് ഇഷ്ടമുള്ള വഴിയിലൂടെ പോകാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, യാത്രാ റൂട്ട് എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും ക്രൂയിസിംഗ് റൂട്ട് വ്യത്യാസപ്പെടും, വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'വ്യക്തമായ ധാരണയുണ്ടെങ്കിൽ യാത്ര കൂടുതൽ രസകരമാകും.')],
 'റൂട്ട് വിവരങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='കൂട്ടുകാരുമൊത്തുള്ള റീയൂണിയൻ യാത്രയിൽ ബോട്ടിന്റെ റൂട്ട് എങ്ങോട്ടാണെന്ന് നേരത്തെ ചോദിക്കണം. ഓരോ ദിവസവും റൂട്ടുകൾ മാറാം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a friends reunion trip? Routes vary by boat and day, so always ask the operator on WhatsApp beforehand. Drop your questions in the comments.',
 cap_mg='Reunion trip plan cheyyumpol boat route nerathe choichu മനസ്സിലാക്കുക. Details WhatsAppil urappaakkuka. Ningalude chodyangal comment cheyyoo.')

duo('ptd084', 'birthday', 'B', 'jetty', 'ബോട്ടിലെ ആഘോഷം\nകേക്ക് കേടാകാതെ\nസൂക്ഷിക്കാൻ?', [('A', 'wide', 'അജ്മലേ, കൊണ്ടുവരുന്ന കേക്ക് ബോട്ടിൽ തണുപ്പിച്ചു സൂക്ഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിൽ കേക്ക് വെക്കാൻ ഫ്രിഡ്ജ് സൗകര്യം ഉണ്ടാകുമോ?'), ('A', 'A', 'സൗകര്യങ്ങൾ ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്, ബോട്ട് ഉടമയോട് വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കിയാൽ ആഘോഷം കൂടുതൽ സന്തോഷകരമാകും.')],
 'സൗകര്യങ്ങൾ എന്തൊക്കെയെന്ന്\nമെസ്സേജ് അയക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ടിൽ കേക്ക് മുറിക്കാൻ പ്ലാൻ ചെയ്യുമ്പോൾ അത് സൂക്ഷിക്കാനുള്ള സൗകര്യങ്ങൾ ഉണ്ടോ എന്ന് നേരത്തെ അന്വേഷിക്കണം. സൗകര്യങ്ങൾ വ്യത്യാസപ്പെടാം എന്നതിനാൽ വാട്സാപ്പിൽ ചോദിക്കുക. ഗൾഫിലുള്ള സഹോദരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Bringing a cake for a boat party? Facilities vary per boat, so check with the operator on WhatsApp before you go. Send this to your brother in the Gulf planning a trip.',
 cap_mg='Boatil cake cut cheyyan plan cheyyumpol fridge facility thudangiyava nerathe choikkuka. Gulfulla sahodaranu ee video ayachu kodukku.')

duo('ptt085', 'anniversary', 'B', 'canal', '3 കാര്യം:\nബോട്ടിൽ ആഘോഷങ്ങൾ\nപ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'സുനിലേ, ആഘോഷങ്ങൾ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'പ്രിയേ, സുരക്ഷയും സൗകര്യങ്ങളും എങ്ങനെ ഉറപ്പാക്കും?'), ('A', 'A', 'അലങ്കാരങ്ങൾ, സ്പെഷ്യൽ ടൈമിംഗ്, കേക്ക് എന്നിവയെല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'സുരക്ഷിതമായ ആഘോഷങ്ങൾ എപ്പോഴും മനോഹരമായ ഓർമ്മകൾ നൽകും.')],
 'വിവരങ്ങൾ എപ്പോഴും\nവാട്സാപ്പിൽ ഉറപ്പാക്കൂ', topics.CTAS['party'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിൽ ആഘോഷങ്ങൾ സംഘടിപ്പിക്കുമ്പോൾ ഓർക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. എന്തൊക്കെ സൗകര്യങ്ങൾ കിട്ടും എന്ന് വാട്സാപ്പിൽ മെസ്സേജ് അയച്ചു ഉറപ്പാക്കുക. നിങ്ങളുടെ അനുഭവങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential tips when planning celebrations on a houseboat. Always clarify decorations, timing, and facilities on WhatsApp. Share your thoughts in the comments.',
 cap_mg='Houseboatil celebrations plan cheyyumpol 3 kaaryangal orkkuka. Details ellam WhatsAppil choichu urappaakkuka. Ningalude abhiprayangal comment cheyyoo.')

