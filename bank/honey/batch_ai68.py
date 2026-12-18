# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd318', 'surprise_planner', 'B', 'home', 'ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ\nകിട്ടുമോ എന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ടിൽ സർപ്രൈസ് ആയി കേക്കും ഡെക്കറേഷനും ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, പല ബോട്ടുകളിലും ഇത്തരം സൗകര്യങ്ങൾ നൽകാറുണ്ട്.'), ('A', 'A', 'അവർ തന്നെയാണോ ഇത് ഒരുക്കി തരുന്നത്?'), ('V', 'wide', 'ഓരോ ഓപ്പറേറ്ററും നൽകുന്ന സേവനങ്ങൾ വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'എന്തൊക്കെ അലങ്കാരങ്ങളാണ് കിട്ടുക എന്ന് നേരത്തെ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാം എഴുതി ചോദിക്കുന്നത് തന്നെയാകും നല്ലത്.')],
 'സർപ്രൈസ് പ്ലാനുകൾ\nനേരത്തെ ചോദിച്ചുറപ്പിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. ഡെക്കറേഷൻ കാര്യങ്ങൾ നേരത്തെ വാട്സാപ്പിൽ ചോദിക്കൂ. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Planning a surprise on a houseboat? Always confirm the decoration details on WhatsApp beforehand. Any questions?',
 cap_mg='Houseboat-il surprise plan cheyyunnavar ithu chodikkan marakkalle. Decoration karyangal nerathe WhatsApp-il chodikkoo. Honeymoon doubts undo?')

duo('hnd320', 'nri_couple', 'B', 'hotellobby', 'ബെഡ്റൂം ഫോട്ടോ പോലെ\nതന്നെയാകുമോ? ഇതാ ഒരു വഴി', [('A', 'wide', 'ജെയ്സൺ, ഹൗസ്ബോട്ട് ബെഡ്റൂം ഫോട്ടോയിൽ കാണുന്നത് പോലെ തന്നെയായിരിക്കുമോ?'), ('V', 'V', 'നീതൂ, പഴയ ഫോട്ടോകൾ കണ്ട് ബുക്ക് ചെയ്യുന്നത് പലപ്പോഴും തെറ്റാകാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഉറപ്പ് വരുത്തുക?'), ('V', 'wide', 'ബോട്ടിലെ ഇപ്പോഴത്തെ അവസ്ഥ കാണിക്കുന്ന ഒരു വീഡിയോ വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'റൂമിലെ സൗകര്യങ്ങൾ നേരിട്ട് കണ്ട് ബോധ്യപ്പെട്ട ശേഷം മാത്രം തീരുമാനമെടുക്കുക.'), ('A', 'wide', 'ശരിയാണ്, ലേറ്റസ്റ്റ് വീഡിയോ ചോദിക്കുന്നത് തന്നെ ബുദ്ധി.')],
 'ബുക്കിംഗിന് മുൻപ്\nവീഡിയോ ചോദിച്ചു വാങ്ങൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ ബെഡ്റൂം ഫോട്ടോ കണ്ട് മാത്രം ബുക്ക് ചെയ്യരുത്. പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുന്നത് ഉറപ്പാക്കുക. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Don't book a houseboat just by looking at photos. Always ask for a recent video of the bedroom. Message us for more tips.",
 cap_mg='Houseboat bedroom photo kandu mathram book cheyyaruthu. Puthiya video chodichu vanguka. Kooduthal ariyan message cheyyu.')

duo('hnd322', 'newly_married', 'A', 'jetty', 'ഹണിമൂൺ യാത്രയ്ക്ക് ആലപ്പുഴ\nപോകുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴയിൽ ഹണിമൂൺ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, ഭക്ഷണം, സമയം, എസി സൗകര്യം എന്നിവ കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'ഇതൊക്കെ എല്ലാവരും ഒരുപോലെ നൽകില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഓരോ ബോട്ടിലും ഓരോ രീതിയായിരിക്കും.'), ('V', 'V', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുന്നത് പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ഇത് വലിയൊരു കാര്യമാണ്, ഞാൻ ഇപ്പോൾ തന്നെ നോക്കാം.')],
 'ഈ കാര്യം\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിലേക്ക് ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Share this video with your friend planning a honeymoon in Alleppey. Message us for more information.',
 cap_mg='Alleppey-ilekku honeymoon yathra plan cheyyunna ningalude koottukaranu ee video share cheyyu. Kooduthal ariyan message cheyyu.')

duo('hnt323', 'surprise_planner', 'B', 'balcony', '3 കാര്യങ്ങൾ: ഹണിമൂൺ ബോട്ട്\nബുക്ക് ചെയ്യുമ്പോൾ ചോദിക്കണം', [('A', 'wide', 'വിവേക്, ഹണിമൂൺ യാത്രയ്ക്ക് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'അമ്മൂ, ആദ്യമായി, ഇത് ഒരു പ്രൈവറ്റ് ബോട്ട് ആണെന്ന് ഉറപ്പ് വരുത്തുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'മുറിയിലെ എസി എത്ര സമയം പ്രവർത്തിക്കും എന്ന് കൃത്യമായി ചോദിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, ഭക്ഷണ മെനുവും സമയവും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുന്നത് നന്നായിരിക്കും.')],
 'എല്ലാം വാട്സാപ്പിൽ\nചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ യാത്ര കൂടുതൽ മനോഹരമാക്കാൻ ഇത് സഹായിക്കും. ചോദ്യങ്ങൾ ചോദിക്കൂ.',
 cap_en="Don't forget to ask these 3 things before booking a houseboat. Make your trip memorable. Ask your questions below.",
 cap_mg='Houseboat book cheyyumpol ee 3 karyangal chodikkan marakkalle. Ningalude yathra nallathakkan ithu sahayikkum. Questions chodikkoo.')

