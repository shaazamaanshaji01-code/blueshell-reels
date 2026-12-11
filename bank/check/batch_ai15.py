# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd064', 'online_booker', 'A', 'houseboat', 'ഫോട്ടോ കണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ', [('A', 'wide', 'ബൈജൂ, ഫോട്ടോയിലെ ബോട്ട് തന്നെയാണോ നേരിട്ട് കിട്ടുക?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് പലരും ചോദിക്കാറുള്ള ഒരു കാര്യമാണ് കേട്ടോ.'), ('A', 'A', 'യഥാർത്ഥ ബോട്ടിന്റെ പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'വ്യക്തത വരുത്തിയ ശേഷം മാത്രം അഡ്വാൻസ് നൽകുക.')],
 'ഫോട്ടോ മാത്രം\nകണ്ട് ചടങ്ങുകൾ തീർക്കല്ലേ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഓൺലൈനിൽ ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോ മാത്രം കണ്ട് തീരുമാനിക്കരുത്. യഥാർത്ഥ ബോട്ടിന്റെ പുതിയ വീഡിയോ ചോദിച്ചു മനസ്സിലാക്കുക. സുഹൃത്തുക്കൾക്ക് ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en="Don't just book by seeing photos. Always ask for a recent video of the actual boat before proceeding. Share this helpful tip with friends.",
 cap_mg='Online book cheyyumbo photo mathram kand theerumanikkaruth. Yathartha bottinte puthiya video chodichu manasilakkuka. Friendsnu ee vivaranam share cheyyoo.')

duo('ckd065', 'first_booking', 'B', 'jetty', 'ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, എന്തൊക്കെ കാര്യങ്ങൾ ചോദിക്കണം എന്ന് അറിയാമോ?'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാം കൃത്യമായി അറിയാൻ എന്താണ് വഴി?'), ('A', 'A', 'ഉൾപ്പെടുന്ന കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'എങ്കിൽ മാത്രമേ യാതൊരു ടെൻഷനും ഇല്ലാതെ പോകാം.')],
 'എഴുതി വാങ്ങിയാൽ\nപിന്നെ ടെൻഷൻ ഇല്ലേ ഇല്ല', topics.CTAS['check'][0], theme='new',
 cap_ml='ആദ്യമായി ബോട്ട് യാത്ര പോകുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം എന്ന് അറിഞ്ഞിരിക്കുക. ഭക്ഷണവും സമയവും എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know what to ask when booking a boat for the first time. Get everything in writing on WhatsApp. Send this video to someone planning a trip.',
 cap_mg='Aadhyamayi boat yathra pokumbol enthokke chodikkanam ennu arinjirikuka. Bhakshanavum samayavum ellaam whatsappil ezhuthi vaanguka. Ithu koottukarkku ayachu kodukku.')
