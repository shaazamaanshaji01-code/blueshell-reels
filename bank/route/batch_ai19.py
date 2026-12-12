# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtt086', 'photo_route', 'B', 'sunset', '3 കാര്യം: മികച്ച ഫോട്ടോയ്ക്ക് റൂട്ട്.', [('A', 'wide', 'ലിജോ, നല്ല ഫോട്ടോ കിട്ടാൻ റൂട്ട് പ്രധാനമാണ്.'), ('V', 'V', 'രശ്മീ, എങ്ങനെയാണ് ഇത് കണ്ടെത്തുന്നത്?'), ('A', 'A', 'വെമ്പനാട് കായലും തോടുകളും നോക്കുക.'), ('V', 'wide', 'റൂട്ട് വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'നല്ല ചിത്രങ്ങൾക്കായി\nറൂട്ട് നോക്കൂ', topics.CTAS['route'][0], theme='tip',
 cap_ml='മികച്ച ഫോട്ടോകൾ എടുക്കാൻ സഹായിക്കുന്ന റൂട്ടുകൾ ഏതൊക്കെയാണെന്ന് അറിയാമോ? കായലും തോടുകളും ചേർന്ന റൂട്ട് ആണെങ്കിൽ കൂടുതൽ നല്ല കാഴ്ചകൾ കാണാം.',
 cap_en='Want great photos? The route matters a lot. Make sure to check if the trip covers both open lake and scenic canals.',
 cap_mg='Nalla photos edukkan sahajikkunna routes ethokkeyanu? Kayalum thodukalum chernna route anengil kooduthal nalla views kittum.')

duo('rtd089', 'lake_vs_canal', 'B', 'houseboat', 'ഈ റൂട്ടിൽ ആർക്കൊക്കെ ഇത് അയക്കണം?', [('A', 'wide', 'ബൈജൂ, യാത്ര പോകുമ്പോൾ റൂട്ട് അറിയണം.'), ('V', 'V', 'ലക്ഷ്മീ, ആരാണ് ഇത് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'കൂട്ടുകാർ ഇത് അറിയേണ്ടതുണ്ട്.'), ('V', 'wide', 'ഇത് ഉടൻ അവർക്ക് അയക്കൂ.')],
 'യാത്രാ കൂട്ടുകാർക്ക്\nഇത് അയക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ. റൂട്ട് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കേണ്ടതിന്റെ പ്രധാന്യം അവർ അറിയട്ടെ.',
 cap_en='Send this to your friends planning an Alleppey trip so they know the importance of checking the route details.',
 cap_mg='Alappuzha yatra plan cheyyunna ningalude friendsinu ithu send cheyyu. Route kurichulla karyangal avar ariyunnathellam nallathanu.')

