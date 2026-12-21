# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd362', 'veg_family', 'B', 'veranda', 'വെജ് ഫാമിലിക്ക് ഹൗസ്ബോട്ടിൽ\nഭക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ ഫുൾ വെജിറ്റേറിയൻ ഫാമിലിയാണ്. ബോട്ടിൽ ഭക്ഷണം കിട്ടാൻ പാടാണോ?'), ('V', 'V', 'ശാന്തേ, ഒരിക്കലുമല്ല, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമായി തയ്യാറാക്കി നൽകുന്ന ബോട്ടുകളുണ്ട്.'), ('A', 'A', 'നോൺ വെജ് ഉണ്ടാക്കുന്ന അതേ പാത്രങ്ങൾ തന്നെയാണോ ഉപയോഗിക്കുക?'), ('V', 'wide', 'പലപ്പോഴും അങ്ങനെയല്ല, പക്ഷെ നിങ്ങളുടെ താല്പര്യം ബുക്കിംഗ് സമയത്ത് പറയണം.'), ('V', 'V', 'വെജ് ഐറ്റംസ് ഏതൊക്കെയാണെന്ന് ലിസ്റ്റ് വാങ്ങി ചെക്ക് ചെയ്യുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, അത് നേരത്തെ ചോദിച്ചാൽ ടെൻഷൻ ഒഴിവാക്കാമല്ലോ.')],
 'വെജ് മെനു ലിസ്റ്റ്\nനേരത്തെ വാങ്ങി നോക്കുക', topics.CTAS['food'][0], theme='new',
 cap_ml='വെജിറ്റേറിയൻ ഫാമിലിയാണോ നിങ്ങൾ? ഹൗസ്ബോട്ടിൽ വെജ് ഭക്ഷണം ലഭ്യമാണ്. ബുക്ക് ചെയ്യുമ്പോൾ നിങ്ങളുടെ താല്പര്യം അറിയിക്കാൻ മറക്കരുത്. കൂടുതൽ അറിയണ്ടേ?',
 cap_en='Are you a vegetarian family? Houseboats can provide veg-only menus. Make sure to specify your preferences during booking. Want to know more?',
 cap_mg='Veg family aano? Houseboat-il veg food mathramayi kittum. Booking samayathu thalparyam parayan marakkallu. Kooduthal ariyanam?')

duo('fdd365', 'seafood_lover', 'B', 'beach', 'ബോട്ടിൽ കൊഞ്ചും ഞണ്ടും\nകിട്ടാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ കൊഞ്ചും ഞണ്ടും ഒക്കെ മെനുവിൽ ഉണ്ടാവുമോ?'), ('V', 'V', 'ദിവ്യേ, സാധാരണ മെനുവിൽ ഇത് ഉണ്ടാവണമെന്നില്ല, അധികമായി ചോദിക്കണം.'), ('A', 'A', 'അപ്പോ അത് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ പറയണമല്ലേ?'), ('V', 'wide', 'അതെ, ഏതൊക്കെ വിഭവങ്ങൾ വേണമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക.'), ('V', 'V', 'ചിലപ്പോൾ മുൻകൂട്ടി പറഞ്ഞാൽ മാത്രമേ ഇവ സംഘടിപ്പിക്കാൻ കഴിയൂ.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ ഞാൻ ആഗ്രഹമുള്ള വിഭവങ്ങൾ ചോദിക്കാം.')],
 'ആഗ്രഹമുള്ള വിഭവങ്ങൾ\nനേരത്തെ ആവശ്യപ്പെടുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='സീഫുഡ് ഇഷ്ടമാണോ? ഹൗസ്ബോട്ടിൽ കൊഞ്ചും ഞണ്ടും വേണമെന്നുണ്ടെങ്കിൽ ബുക്കിംഗിന് മുൻപ് ചോദിച്ചു ഉറപ്പാക്കുക. ഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ!',
 cap_en='Love seafood? If you want prawns or crab on your houseboat, confirm availability before you book. Send this to a seafood lover!',
 cap_mg='Seafood ishtamaano? Houseboat-il prawns-um crab-um venamenkil munkootti chodichu urappakkuka. Ee friend-inu ayachu kodukkoo!')
