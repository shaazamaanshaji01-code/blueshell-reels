# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd065', 'veg_family', 'A', 'houseboat', 'വെജ് മെനു ഏതാണെന്ന് ചോദിച്ചോ?', [('A', 'wide', 'ബൈജൂ, വെജ് ആണെന്ന് കരുതി ബോട്ട് ബുക്ക് ചെയ്തു.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ നോൺ വെജ് മാത്രമായിരുന്നു.'), ('A', 'A', 'മെനു ചോദിച്ചു വാങ്ങിയില്ലെങ്കിൽ വിഷമമാകും.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'മെനു ചോദിക്കൂ\nവിഷമം ഒഴിവാക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജ് ഭക്ഷണം ആണോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം. അല്ലെങ്കിൽ യാത്രയിൽ ബുദ്ധിമുട്ടാകും. വാട്സാപ്പിൽ മെനു ചോദിച്ചു വാങ്ങുക.',
 cap_en='Always check the menu in advance for vegetarian options. Get details on WhatsApp to avoid issues. Did you check your meal preferences?',
 cap_mg='Veg food ano ennu munkutti chodikkanam. Alenkil yathrayil budhimuttakum. Whatsappil menu chodichu vanguka.')

duo('fdd067', 'special_diet', 'A', 'kitchen', 'ഭക്ഷണ അലർജി ഉള്ളവർ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'രാജേഷേ, ചില വിഭവങ്ങൾ അലർജി ഉണ്ടാക്കാം.'), ('V', 'V', 'ബിന്ദൂ, ഇത് ബോട്ടിൽ എങ്ങനെ പറയും?'), ('A', 'A', 'ആവശ്യങ്ങൾ കൃത്യമായി അറിയിക്കുക.'), ('V', 'wide', 'ലിഖിതമായി വാങ്ങി സൂക്ഷിക്കുക.')],
 'അലർജി ശ്രദ്ധിക്കൂ\nവിവരങ്ങൾ പറയുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഭക്ഷണ അലർജി ഉള്ളവർ ഇക്കാര്യം മുൻകൂട്ടി പറയണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.',
 cap_en='Those with food allergies must inform in advance. Get written confirmation on WhatsApp.',
 cap_mg='Bhakshana allergy ullavar ikkaryam munkutti parayanam. Whatsappil ezhuthi vangi urappakkuka.')

duo('fdd069', 'seafood_lover', 'A', 'jetty', 'കടൽ വിഭവങ്ങൾ മാത്രം മതിയോ?', [('A', 'wide', 'അജ്മലേ, എല്ലാ മീനും എല്ലാ ദിവസവും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഇത് വലിയൊരു സംശയമാണ്.'), ('A', 'A', 'മെനു ഓരോ ദിവസവും മാറാം.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിക്കുന്നത് നന്ന്.')],
 'കടൽ വിഭവങ്ങൾ\nമെനു ചോദിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്നവർ മെനു മുൻകൂട്ടി ചോദിക്കണം. വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങുക.',
 cap_en='Seafood lovers should ask for the menu in advance. Get details in writing on WhatsApp.',
 cap_mg='Kadal vibhavangal ishtappetunnavar menu munkutti chodikkanam. Whatsappil vivarangal ezhuthi vanguka.')
