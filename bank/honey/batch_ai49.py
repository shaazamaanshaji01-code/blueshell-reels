# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd230', 'surprise_planner', 'A', 'home', 'ഹണിമൂൺ ബോട്ടിൽ സർപ്രൈസ് കേക്ക്\nആര് ഒരുക്കും? ഇത് ചോദിക്കണം', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ടിൽ വൈകുന്നേരം ഒരു സർപ്രൈസ് കേക്ക് വേണം, അത് അവിടെ കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, കേക്ക് വേണമെന്ന് ബുക്കിംഗ് സമയത്ത് തന്നെ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'A', 'അവർ തന്നെ അത് റെഡിയാക്കി തരുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടുകാരും ഓരോ രീതിയിലാണ് ഇത് ചെയ്യുന്നത്, ചിലർ പുറത്തുനിന്ന് വാങ്ങി എത്തിക്കും.'), ('V', 'V', 'കേക്ക് ഏത് ഫ്ലേവർ വേണമെന്നും മെസ്സേജിൽ അയച്ചു കൊടുക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരി, എങ്കിൽ ഇപ്പോൾ തന്നെ അവരോട് ചോദിക്കാം.')],
 'സർപ്രൈസുകൾ നേരത്തെ\nവാട്സാപ്പിൽ എഴുതി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? കേക്ക് കാര്യങ്ങൾ നേരത്തെ തന്നെ ചോദിച്ചു ഉറപ്പിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് അയക്കൂ.',
 cap_en='Planning a surprise on a houseboat? Confirm cake arrangements in writing beforehand. Message us for more details.',
 cap_mg='Houseboat yathrayil surprise plan cheyyunnundo? Cake karyangal nerathe thanne chodichu urappikkuka. Kooduthal vivarangalkku message ayakkū.')

duo('hnd232', 'nri_couple', 'A', 'balcony', 'ബെഡ്റൂം ഫോട്ടോ പോലെ തന്നെയാണോ?\nഇതൊന്ന് ചോദിച്ചു നോക്കൂ', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അവർ അയച്ചു തന്ന ഫോട്ടോ പോലെ തന്നെയായിരിക്കുമോ റൂം?'), ('V', 'V', 'അമ്മൂ, പഴയ ഫോട്ടോകൾ ആകാൻ സാധ്യതയുണ്ട്, അതുകൊണ്ട് റൂമിന്റെ പുതിയ വീഡിയോ ചോദിക്കണം.'), ('A', 'A', 'വീഡിയോ കണ്ടാൽ റൂമിലെ സൗകര്യങ്ങൾ കൃത്യമായി അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ബെഡ്റൂമും ബാത്റൂമും വ്യക്തമായി കാണിക്കുന്ന വീഡിയോ വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'V', 'റൂമിലെ എസി വർക്ക് ചെയ്യുന്ന സമയം കൂടി അപ്പോൾ തന്നെ ചോദിച്ചു വെക്കുക.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, പുതിയ വീഡിയോ ചോദിച്ചു നോക്കാം.')],
 'പഴയ ഫോട്ടോ വിശ്വസിക്കാതെ\nപുതിയ വീഡിയോ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂമുകൾ ഫോട്ടോയിൽ കാണുന്നതുപോലെ ആയിരിക്കണമെന്നില്ല. ബുക്കിംഗിന് മുൻപ് പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക. ഈ വീഡിയോ ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Houseboat rooms might not look like old photos. Ask for a recent video before booking. Send this to someone planning a honeymoon.',
 cap_mg='Houseboat roomukal photoyil kaanunnathupole aayirikkannamenilla. Bookinginu munpu puthiya video chodichu vaanguka. Ee video honeymoon plan cheyyunnavarkku ayachu kodukkoo.')

duo('hnd233', 'surprise_planner', 'B', 'office', 'ഹണിമൂൺ അലങ്കാരങ്ങൾ ബോട്ടിൽ ഉണ്ടോ?\nഇങ്ങനെ ചോദിച്ചു നോക്കൂ', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ട് ബെഡ്റൂമിൽ പൂക്കൾ കൊണ്ടുള്ള അലങ്കാരങ്ങൾ അവർ ചെയ്തു തരുമോ?'), ('V', 'V', 'നേഹേ, ഫ്ലവർ ഡെക്കറേഷൻ വേണമെന്ന് നിങ്ങൾ മുൻകൂട്ടി പറയണം, എല്ലാ ബോട്ടിലും ഇത് ഉണ്ടാകില്ല.'), ('A', 'A', 'ഇതിന് പ്രത്യേകമായി എന്തെങ്കിലും പറയേണ്ടതുണ്ടോ?'), ('V', 'wide', 'എന്ത് തരം അലങ്കാരമാണ് വേണ്ടതെന്ന് വാട്സാപ്പിൽ കൃത്യമായി അയച്ചു കൊടുക്കണം.'), ('V', 'V', 'അവർ മുൻപ് ചെയ്ത അലങ്കാരങ്ങളുടെ ഫോട്ടോ ഉണ്ടെങ്കിൽ ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ശരി, അവരുടെ ഡെക്കറേഷൻ ഫോട്ടോകൾ കൂടി ചോദിക്കാം.')],
 'ഡെക്കറേഷൻ ഫോട്ടോകൾ കണ്ട്\nനേരത്തെ ഉറപ്പിക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ ഫ്ലവർ ഡെക്കറേഷൻ വേണമെന്നുണ്ടോ? ബുക്കിംഗ് സമയത്ത് തന്നെ ഇത് ചോദിച്ചു ഉറപ്പിക്കാൻ ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് അയക്കൂ.',
 cap_en='Want flower decoration in your houseboat? Make sure to confirm this during booking. Send a message for more details.',
 cap_mg='Houseboattil flower decoration venamennundo? Booking samayathu thanne ithu chodichu urappikkan shradhikkuka. Kooduthal vivarangalkku message ayakkū.')
