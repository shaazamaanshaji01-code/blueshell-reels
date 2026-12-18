# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd327', 'anniversary_couple', 'A', 'home', 'ബെഡ്റൂം ഫോട്ടോ പോലെ തന്നെയാണോ?\nഇങ്ങനെ ചോദിച്ചു ഉറപ്പിക്കൂ', [('A', 'wide', 'അരുണേ, ഫോട്ടോയിൽ കാണുന്ന പോലെ തന്നെയായിരിക്കുമോ ബോട്ടിലെ മുറികൾ?'), ('V', 'V', 'സ്നേഹേ, പലപ്പോഴും പഴയ ഫോട്ടോകൾ ആയിരിക്കും കാണിക്കുക, അതുകൊണ്ട് ശ്രദ്ധിക്കണം.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് സത്യാവസ്ഥ മനസ്സിലാക്കുക?'), ('V', 'wide', 'ബോട്ടിലെ റൂമുകളുടെ ഏറ്റവും പുതിയ വീഡിയോ അയച്ചു തരാൻ ആവശ്യപ്പെടുക.'), ('V', 'V', 'വാട്സാപ്പിൽ വീഡിയോ കിട്ടിയാൽ നിങ്ങൾക്ക് കൃത്യമായ ധാരണ കിട്ടും.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, വീഡിയോ കണ്ടിട്ട് ബുക്ക് ചെയ്യാം.')],
 'ഏറ്റവും പുതിയ വീഡിയോ\nചോദിച്ചു വാങ്ങുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ മുറികൾ ഫോട്ടോയിൽ കാണുന്നത് പോലെ തന്നെയാണോ? ഏറ്റവും പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങി ഉറപ്പുവരുത്തുക. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Are houseboat bedrooms exactly like the photos? Always ask for a recent video on WhatsApp to verify. Have you experienced this?',
 cap_mg='Bedroom photo pole thanne aano? Puthiya video chodhichu vaanguka. Ningalkku ithu upakaarapettundo?')

duo('hnd328', 'newly_married', 'B', 'weddinghall', 'വിവാഹം കഴിഞ്ഞവർക്കായി ഇതാ\nഒരു ഹണിമൂൺ ടിപ്പ്', [('A', 'wide', 'ശരത്, ഹണിമൂൺ യാത്രയ്ക്ക് ഹൗസ്ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'കാവ്യേ, നിങ്ങളുടെ ആവശ്യങ്ങൾ എല്ലാം എഴുതി തന്നെ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് അങ്ങനെ ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'ഭക്ഷണം, എസി സമയം, റൂട്ട് എന്നിവ വാട്സാപ്പിൽ വാങ്ങി വെക്കുക.'), ('V', 'V', 'ഇത് പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'അത് ശരിയാണ്, എഴുതി വാങ്ങുന്നത് തന്നെയാണ് സുരക്ഷിതം.')],
 'ഗൾഫിലുള്ള സഹോദരന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='വിവാഹം കഴിഞ്ഞ് ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ബുക്കിംഗ് വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങാൻ മറക്കരുത്. ഈ വീഡിയോ ആവശ്യമുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Honeymoon planning? Don't forget to get all booking details in writing on WhatsApp. Send this to someone planning a trip soon.",
 cap_mg='Kalyanam kazhinju honeymoon plan cheyyunnavar ithu sradhikkuka. WhatsApp-il details vaanguka. Ithu venna koottukaarkku ayachu kodukkuka.')
