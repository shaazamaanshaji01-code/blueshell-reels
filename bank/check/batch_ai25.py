# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd099', 'first_booking', 'A', 'houseboat', 'ആദ്യമായി യാത്ര പോകുമ്പോൾ\nഈ അബദ്ധം പറ്റരുത്.', [('A', 'wide', 'ബൈജൂ, ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെയാണ് പ്രധാനപ്പെട്ട കാര്യങ്ങൾ?'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.'), ('V', 'wide', 'കൃത്യമായ വിവരം മുൻകൂട്ടി അറിയാം.')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ\nവ്യക്തത വരുത്തൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട ചില കാര്യങ്ങൾ.',
 cap_en='Important things to keep in mind for your first booking.',
 cap_mg='Aadhyamayi boat book cheyumbol sradhikkenda pala karyangalum.')

duo('ckd101', 'online_booker', 'A', 'office', 'ഓൺലൈൻ ബുക്കിംഗ് ആണോ?\nഇത് അറിയണം.', [('A', 'wide', 'രാഹുലേ, അഡ്വാൻസ് കൊടുത്ത ശേഷം ടെൻഷൻ ആണോ?'), ('V', 'V', 'നേഹേ, തുക ആർക്കാണ് അയക്കേണ്ടത് എന്നറിയാമോ?'), ('A', 'A', 'അടച്ച തുകയുടെ രീസീറ്റ് ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്.'), ('V', 'wide', 'സമാധാനത്തോടെ യാത്ര ചെയ്യാം.')],
 'റിസീറ്റ് ചോദിക്കൂ\nസുരക്ഷിതരാകൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഓൺലൈൻ വഴി ബുക്ക് ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ടത്.',
 cap_en='Things to know when booking online.',
 cap_mg='Online vazhi book cheyumbol arinjirikkendathu.')

duo('ckt102', 'far_away_booker', 'A', 'home', '3 കാര്യം:\nയാത്രയ്ക്ക് മുൻപ് ഇത് ചെയ്യൂ.', [('A', 'wide', 'അരുണേ, ദൂരെ നിന്നെയാണോ ബുക്കിംഗ് ചെയ്യുന്നത്?'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെ കാര്യങ്ങൾ എഴുതി വാങ്ങണം?'), ('A', 'A', 'ഭക്ഷണവും എസി സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'യാത്രയിൽ ടെൻഷൻ ഒഴിവാക്കാം.')],
 'എല്ലാം എഴുതി\nവാങ്ങാൻ ശ്രദ്ധിക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ദൂരെ നിന്നെങ്കിലും കൃത്യമായ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Make sure to ask and confirm all details in advance.',
 cap_mg='Doore ninnengilum kruthyamaayi karyangal chodichu manasilakku.')

