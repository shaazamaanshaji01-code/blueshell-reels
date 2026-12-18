# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd313', 'newly_married', 'A', 'weddinghall', 'ഹണിമൂൺ യാത്രയ്ക്ക് ഷെയറിങ് ബോട്ട്\nഒഴിവാക്കണോ? ഇതാണ് കാരണം', [('A', 'wide', 'ശരത്, ഹണിമൂൺ യാത്രയ്ക്ക് അലപ്പുഴയിൽ ഒരു ഹൗസ് ബോട്ട് ബുക്ക് ചെയ്യണം എന്നുണ്ട്.'), ('V', 'V', 'കാവ്യേ, അതിനെന്താ, പക്ഷേ മറ്റ് ഗ്രൂപ്പുകൾ ഉള്ള ഷെയറിങ് ബോട്ട് ഒഴിവാക്കുന്നതാണ് നല്ലത്.'), ('A', 'A', 'ഷെയറിങ് ബോട്ടിൽ പോയാൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('V', 'wide', 'ഹണിമൂൺ യാത്രയിൽ നിങ്ങൾക്ക് വേണ്ട പ്രൈവസി അവിടെ കിട്ടില്ല.'), ('V', 'V', 'മറ്റുള്ളവർക്കൊപ്പം ഡൈനിങ് ഏരിയയും കാഴ്ചകളും പങ്കിടേണ്ടി വരും.'), ('A', 'wide', 'അത് ശരിയാണ്, രണ്ടു പേർക്ക് മാത്രമുള്ള ബോട്ട് ചോദിച്ചു നോക്കാം.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nപ്രൈവറ്റ് ബോട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ പ്രൈവസി പ്രധാനമാണ്. അലപ്പുഴയിലെ ഹൗസ് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഷെയറിങ് ബോട്ട് ആണോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങൾക്ക് മാത്രമായി ഒരു ബോട്ട് വേണമെങ്കിൽ അത് നേരത്തെ ചോദിക്കണം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Privacy matters on your honeymoon trip to Alleppey. Ask if it is a private boat or a shared one before booking. Do you prefer a private boat for your trip?',
 cap_mg='Honeymoon yathrayil privacy pradhanamanu. Alleppey house boat book cheyyumbol private boat aano ennu chodhikkuka. Kooduthal ariyan message cheyyu.')

duo('hnd315', 'budget_couple', 'B', 'jetty', 'കുമാരകം വേണോ അലപ്പുഴ വേണോ?\nഹണിമൂൺ പ്ലാൻ ചെയ്യുന്നവർക്ക്', [('A', 'wide', 'അജ്മലേ, ഹണിമൂൺ ട്രിപ്പിന് കുമാരകം ആണോ അലപ്പുഴ ആണോ നല്ലത്?'), ('V', 'V', 'ഫാത്തിമാ, രണ്ടിനും അതിന്റേതായ പ്രത്യേകതകൾ ഉണ്ട്, നിങ്ങളുടെ താല്പര്യം പോലെയിരിക്കും.'), ('A', 'A', 'രണ്ടും തമ്മിലുള്ള പ്രധാന വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'അലപ്പുഴയിൽ ഇടുങ്ങിയ തോടുകളും ഗ്രാമീണ കാഴ്ചകളും കൂടുതൽ കാണാം.'), ('V', 'V', 'കുമാരകത്ത് വിശാലമായ കായൽ കാഴ്ചകളാണ് നിങ്ങളെ കാത്തിരിക്കുന്നത്.'), ('A', 'wide', 'എങ്കിൽ ഗ്രാമീണ ഭംഗി കാണാൻ അലപ്പുഴ തന്നെ തിരഞ്ഞെടുക്കാം.')],
 'കാഴ്ചകൾ നോക്കി\nസ്ഥലം തീരുമാനിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='അലപ്പുഴയാണോ കുമാരകമാണോ ഹണിമൂണിന് നല്ലത്? തോടുകളിലൂടെയുള്ള യാത്രയാണ് ഇഷ്ടമെങ്കിൽ അലപ്പുഴയും വിശാലമായ കായലാണ് ഇഷ്ടമെങ്കിൽ കുമാരകവും തിരഞ്ഞെടുക്കാം. നിങ്ങൾക്ക് ഏതാണ് കൂടുതൽ ഇഷ്ടം?',
 cap_en='Alleppey or Kumarakom for your honeymoon? Choose Alleppey for narrow canals and Kumarakom for vast lake views. Which one do you prefer for your trip?',
 cap_mg='Alleppey aano Kumarakom aano nallath? Thodukalum gramiya kazhchakalum ishtamanengil Alleppey thirannidukkuka. Ningalkku ethannu ishtam?')

duo('hnd316', 'nri_couple', 'A', 'balcony', 'ബെഡ്റൂം ഫോട്ടോ പോലെ തന്നെയാകുമോ?\nഹണിമൂൺ ബോട്ട് ബുക്കിംഗ്', [('A', 'wide', 'വിവേക്, ഫോട്ടോയിൽ കാണുന്ന പോലെ തന്നെയായിരിക്കുമോ ബോട്ടിലെ മുറികൾ?'), ('V', 'V', 'അമ്മൂ, പഴയ ഫോട്ടോകൾ കണ്ട് ബുക്ക് ചെയ്യരുത്, പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'അതെന്താ, ഫോട്ടോ കണ്ടാൽ പോരേ?'), ('V', 'wide', 'പലപ്പോഴും പഴയ ഫോട്ടോകൾ ആയിരിക്കും അവർ അയച്ചു തരുന്നത്.'), ('V', 'V', 'ബോട്ടിലെ ബെഡ്റൂമിന്റെ ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ ഒരു വീഡിയോ വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, പുതിയ വീഡിയോ കണ്ടിട്ട് തന്നെ ബുക്ക് ചെയ്യാം.')],
 'പുതിയ വീഡിയോ കണ്ട്\nമുറി ഉറപ്പിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='അലപ്പുഴ ഹൗസ് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ബെഡ്റൂമിന്റെ പഴയ ഫോട്ടോകൾ മാത്രം വിശ്വസിക്കരുത്. മുറിയുടെ ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ ഒരു പുതിയ വീഡിയോ അയക്കാൻ പറയുക. ഈ ടിപ്പ് ഉപകാരപ്പെട്ടോ?',
 cap_en="Don't just trust old photos of houseboat bedrooms. Ask for a recent video to see the current condition before booking your trip to Alleppey. Was this tip helpful?",
 cap_mg='Houseboat bedroom photo pole thanne aano? Ippozhathe video chodichu vangan marakkuruthu. Ee karyam ningalkku ariyamayirunno?')
