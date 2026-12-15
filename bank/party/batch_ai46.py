# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd203', 'baby_shower', 'B', 'veranda', 'ബോട്ടിൽ വളകാപ്പ് ചടങ്ങ് നടത്താമോ?\nസുരക്ഷയാണ് പ്രധാനം', [('A', 'wide', 'ബാലാ, വീട്ടിലെ ഒരാളുടെ വളകാപ്പ് ഹൗസ്ബോട്ടിൽ വെച്ച് നടത്താൻ പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'ശാന്തേ, നല്ല കാര്യമാണ്, പക്ഷെ ഗർഭിണികൾക്കും പ്രായമായവർക്കും ബോട്ടിൽ കയറാനുള്ള സൗകര്യം ചോദിക്കണം.'), ('A', 'A', 'അതിന് പ്രത്യേകം എന്തെങ്കിലും ഉണ്ടോ?'), ('V', 'wide', 'ബോർഡിംഗ് പോയിന്റിൽ നിന്ന് ബോട്ടിലേക്ക് കയറാൻ എളുപ്പമാണോ എന്ന് ഉറപ്പുവരുത്തണം.'), ('V', 'V', 'നടന്നു കയറാൻ ബുദ്ധിമുട്ടില്ലാത്ത ബോട്ട് തന്നെ ചോദിച്ചു വാങ്ങാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'അത് ശരിയാണ്, സുരക്ഷയ്ക്കാണല്ലോ മുൻഗണന നൽകേണ്ടത്.')],
 'യാത്രക്കാരുടെ സുരക്ഷ\nആദ്യം ഉറപ്പാക്കാം', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ വളകാപ്പ് പോലുള്ള ചടങ്ങുകൾ നടത്തുമ്പോൾ യാത്രക്കാരുടെ സുരക്ഷയ്ക്ക് മുൻഗണന നൽകുക. ബോർഡിംഗ് സൗകര്യങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങൾ ഇത് ശ്രദ്ധിച്ചിട്ടുണ്ടോ?',
 cap_en='Prioritize safety when planning ceremonies like baby showers on a houseboat. Ask about boarding facilities for elders and pregnant women. Safety first!',
 cap_mg='Houseboat-il valakaappu poleyulla chadangukal nadathumpol safety-kku munganana nalkuka. Boarding saukaryangale kurichu chodikkanam. Ithu upakaarappetum.')

duo('ptd204', 'anniversary', 'B', 'home', 'ആനിവേഴ്സറിക്ക് സ്പെഷ്യൽ ഫുഡ് കിട്ടുമോ?\nമെനു ചോദിച്ചു വാങ്ങാം', [('A', 'wide', 'അരുണേ, ആനിവേഴ്സറി ട്രിപ്പിന് ഞങ്ങൾക്ക് ഇഷ്ടമുള്ള ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, മെനു ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടും, അതുകൊണ്ട് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'നമുക്ക് ആവശ്യമുള്ളത് അവർ ഉണ്ടാക്കി തരുമോ?'), ('V', 'wide', 'എന്തൊക്കെ ഐറ്റംസ് മെനുവിൽ ഉണ്ടെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുന്നതാണ് നല്ലത്.'), ('V', 'V', 'സ്പെഷ്യൽ ആയി എന്തെങ്കിലും വേണമെങ്കിൽ അത് നേരത്തെ അറിയിക്കണം.'), ('A', 'wide', 'അത് ശരിയാണ്, മെനു നേരത്തെ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'ഈ വീഡിയോ\nഭർത്താവിന് അയച്ചുകൊടുക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണം ഒരു പ്രധാന ഘടകമാണ്. ആനിവേഴ്സറി പോലുള്ള ദിവസങ്ങളിൽ മെനു നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കാൻ മറക്കരുത്. ഇത് നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en="Food is a key part of your houseboat trip. Don't forget to confirm the menu in advance for special occasions. Send this to your partner!",
 cap_mg='Houseboat yaathrayil bhakshanam pradhaanam aanu. Anniversary poleyulla divasangalil menu nerathe chodikkanam. Ithu ningalude partner-inu ayakkuka.')
