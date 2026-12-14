# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd177', 'budget_couple', 'A', 'railway', 'കുമാരകം ആണോ ആലപ്പുഴയാണോ?\nഹണിമൂണിന് ഏതാണ് നല്ലത്?', [('A', 'wide', 'ദിനേശേ, ഹണിമൂൺ യാത്രയ്ക്ക് കുമാരകം ആണോ അതോ ആലപ്പുഴയാണോ സെലക്ട് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ഷീബേ, രണ്ടിടത്തും കാഴ്ചകൾ വ്യത്യസ്തമാണ്, നിങ്ങൾക്ക് വേണ്ടത് എന്താണെന്ന് നോക്കൂ.'), ('A', 'A', 'ശാന്തമായ അന്തരീക്ഷം വേണോ അതോ കായൽ കാഴ്ചകൾ വേണോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'ഓരോരുത്തരുടെയും താല്പര്യം അനുസരിച്ച് സ്ഥലം മാറുന്നത് നല്ലതാണ്.')],
 'കാഴ്ചകൾ അറിഞ്ഞ്\nസ്ഥലം തിരഞ്ഞെടുക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ആലപ്പുഴയും കുമാരകവും തമ്മിലുള്ള വ്യത്യാസം അറിഞ്ഞ് യാത്ര പ്ലാൻ ചെയ്യൂ. നിങ്ങളുടെ താല്പര്യം എന്താണെന്ന് ഓപ്പറേറ്ററോട് സംസാരിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്കായി മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Plan your trip by knowing the difference between Alleppey and Kumarakom. Talk to your operator about your preferences. Message us for more info.',
 cap_mg='Alappuzhayum Kumarakavum thammilulla vyathyasam arinju yathra plan cheyyoo. Ningalude thalparyam enthano athu operatorodu samsarikkoo. Kooduthal vivarangalkkayi message cheyyoo.')

duo('hnd179', 'newly_married', 'B', 'balcony', 'ഹണിമൂൺ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ\nഈ 3 കാര്യം ചോദിക്കൂ', [('A', 'wide', 'വിവേക്, ഹണിമൂൺ യാത്രയ്ക്ക് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, പ്രൈവസി, എസി സമയം, പിന്നെ ഭക്ഷണത്തിന്റെ മെനു എന്നിവ ചോദിക്കണം.'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('V', 'wide', 'കൃത്യമായ മറുപടി തരുന്നവരെ മാത്രം യാത്രയ്ക്കായി തിരഞ്ഞെടുക്കുക.')],
 'ഈ വീഡിയോ അയക്കൂ\nയാത്ര പോകുന്നവർക്ക്', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്ക് ഈ മൂന്ന് കാര്യങ്ങൾ ഉപകരിക്കും. ഇത് നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='These three tips will help those planning a honeymoon trip. Send this to your loved ones.',
 cap_mg='Honeymoon yathra plan cheyyunnavarkku ee moonu karyangal upakarikkum. Ithu ningalude priyappettavarkku ayachu kodukkoo.')

duo('hnt180', 'surprise_planner', 'A', 'veranda', '3 കാര്യം:\nഹണിമൂൺ സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ബാലാ, ഹൗസ്ബോട്ടിൽ പങ്കാളിക്ക് ഒരു സർപ്രൈസ് നൽകാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ശാന്തേ, ആദ്യം ബോട്ട് ഓപ്പറേറ്ററോട് സ്പെഷ്യൽ അറേഞ്ച്മെന്റ്സ് ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'കേക്ക്, ഡെക്കറേഷൻ എന്നിവയുടെ കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി ഉറപ്പിക്കുക.'), ('V', 'wide', 'നേരത്തെ പ്ലാൻ ചെയ്താൽ യാത്ര കൂടുതൽ മനോഹരമാക്കാൻ സാധിക്കും.')],
 'പ്ലാനുകൾ നേരത്തെ\nവാട്സാപ്പിൽ അറിയിക്കൂ', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിൽ ഹണിമൂൺ സർപ്രൈസ് ഒരുക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. എല്ലാം നേരത്തെ പ്ലാൻ ചെയ്യുന്നത് നന്നായിരിക്കും. കൂടുതൽ അറിയാൻ ഹണിമൂൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Follow these three tips to arrange a honeymoon surprise on a houseboat. Planning ahead is always better. Comment HONEYMOON to know more.',
 cap_mg='Houseboat-il honeymoon surprise orukkan ee moonu karyangal sradhikkoo. Ellam nerathe plan cheyyunnath nannayirikkum. Kooduthal ariyan HONEYMOON ennu comment cheyyoo.')

