# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd013', 'veg_family', 'B', 'jetty', 'വെജിറ്റേറിയൻ ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, ഞങ്ങൾ വെജിറ്റേറിയൻ മാത്രമാണ് കഴിക്കുന്നത്.'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിൽ ഇത് ലഭിക്കുമോ എന്ന് സംശയം.'), ('A', 'A', 'വെജ്, നോൺ വെജ് ചോയ്സുകൾ ചോദിക്കാം.'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് മെനു ചോദിച്ചു വാങ്ങുക.')],
 'മുൻകൂട്ടി ചോദിക്കുക\nവിവരങ്ങൾ അറിയുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ യാത്രാ വേളയിൽ ഭക്ഷണം സംബന്ധിച്ച് ആശങ്കപ്പെടാറുണ്ട്. മുൻകൂട്ടി ചോദിക്കുന്നത് എങ്ങനെ സഹായകരമാകും?',
 cap_en='Vegetarian families often worry about food during trips. How does asking in advance help?',
 cap_mg='Vegetarian kutumbangal yathra velayil food sambanthichu ashangappedarundu. Munkutti chodikkappol enthu labham?')

duo('fdd014', 'seafood_lover', 'A', 'canal', 'കരിമീൻ എല്ലാ ബോട്ടിലും കിട്ടുമെന്നാണോ?', [('A', 'wide', 'സുനിലേ, കരിമീൻ ഫ്രൈ എല്ലാ യാത്രയിലും കിട്ടുമോ?'), ('V', 'V', 'പ്രിയേ, ഇത് എല്ലാവർക്കും ഉള്ളതാണോ?'), ('A', 'A', 'വിഭവങ്ങൾ ഓരോ ബോട്ടിലും മാറുമായിരിക്കാം.'), ('V', 'wide', 'ഇഷ്ടമുള്ള വിഭവം ചോദിക്കാൻ സാധിക്കുമോ എന്ന് നോക്കാം.')],
 'കരിമീൻ പ്രിയർ\nഇത് ശ്രദ്ധിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='കരിമീൻ പോലുള്ള നാടൻ വിഭവങ്ങൾ ആഗ്രഹിക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ ഇഷ്ട വിഭവം ബോട്ടിൽ ലഭിക്കുമോ?',
 cap_en='Things to know for those who love local dishes like pearl spot. Will your favourite dish be available on the boat?',
 cap_mg='Karimeen pole nadan vibhavangal agrahikkunnavar arinjirikkenda karyangal. Ningalude ishta vibhavam kittumo?')
