# season: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd001', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി തീയതി\nമാറാറുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി ഓഗസ്റ്റിലെ രണ്ടാം ശനിയാഴ്ചയല്ലേ നടക്കാറുള്ളത്?'), ('V', 'V', 'ഫാത്തിമാ, അതെ, പക്ഷെ ചില വർഷങ്ങളിൽ തീയതികളിൽ മാറ്റം വരാറുണ്ട്.'), ('A', 'A', 'കഴിഞ്ഞ വർഷം ഓഗസ്റ്റ് മുപ്പതിനാണ് മത്സരം നടന്നത്.'), ('V', 'wide', 'യാത്ര പ്ലാൻ ചെയ്യും മുൻപ് ഔദ്യോഗിക തീയതി പരിശോധിക്കണം.')],
 'തീയതി ഉറപ്പാക്കി മാത്രം\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളിയുടെ തീയതി ചില വർഷങ്ങളിൽ മാറാറുണ്ട്. യാത്ര തിരിക്കും മുൻപ് കേരള ടൂറിസം സൈറ്റ് വഴി തീയതി ഉറപ്പാക്കുക. അലാപ്പുഴ യാത്രയെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Nehru trophy boat race dates can vary in some years. Always check the official website before planning your trip. Want to know more about Alleppey backwaters?',
 cap_mg='Nehru trophy vallamkali theeyathi chila varshangalil maararundu. Yaathra thirikkum munpe official site vazhi theeyathi urappaakkuka. Alappuzha yaathraye kurichu kooduthal ariyaano?')

duo('snd003', 'monsoon_lover', 'B', 'balcony', 'മഴക്കാല യാത്രയ്ക്ക്\nതയ്യാറെടുക്കുമ്പോൾ', [('A', 'wide', 'വിവേക്, മഴ സമയത്ത് ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ പേടിയാണ്.'), ('V', 'V', 'അമ്മൂ, യാത്രയ്ക്ക് മുൻപ് ഐഎംഡി കാലാവസ്ഥ പ്രവചനം നോക്കിയാൽ മതി.'), ('A', 'A', 'വെബ്സൈറ്റിൽ കൃത്യമായ വിവരങ്ങൾ ലഭ്യമാണ്.'), ('V', 'wide', 'മുൻകൂട്ടി കാലാവസ്ഥ അറിഞ്ഞ് സുരക്ഷിതമായി യാത്ര ചെയ്യാം.')],
 'കാലാവസ്ഥ പ്രവചനം നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='crm',
 cap_ml='മഴക്കാലത്ത് ബാക്ക്വാട്ടർ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ കാലാവസ്ഥ പ്രവചനം പരിശോധിക്കുന്നത് നല്ലതാണ്. ഐഎംഡി വെബ്സൈറ്റ് വഴി വിവരങ്ങൾ അറിയാം. മഴക്കാല യാത്രകളെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Check the IMD weather forecast before planning your monsoon trip to the backwaters. Safe travel starts with right info. Want to learn more about monsoon trips?',
 cap_mg='Mazhakkala yaathra plan cheyyumbol weather forecast parishodikkunnathu nallathaanu. IMD site vazhi vivarangal ariyaam. Mazhakkala yaathraye kurichu kooduthal ariyaano?')

duo('snd004', 'long_weekend', 'B', 'office', 'അവധി ദിവസങ്ങളിൽ\nസമയമാറ്റം വരുമോ?', [('A', 'wide', 'രാഹുലേ, അവധി ദിവസങ്ങളിൽ ഹൗസ്ബോട്ട് യാത്രയിൽ സമയം മാറാറുണ്ടോ?'), ('V', 'V', 'നേഹേ, ആ ദിവസങ്ങളിൽ റൂട്ടിലും സമയത്തിലും മാറ്റങ്ങൾ വന്നേക്കാം.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും.'), ('V', 'wide', 'മുൻകൂട്ടി വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സമയവും റൂട്ടും വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='തിരക്കുള്ള അവധി ദിവസങ്ങളിൽ ബോട്ട് റൂട്ടുകളും സമയങ്ങളും മാറിയേക്കാം. അതിനാൽ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ കാര്യങ്ങൾ വാട്സാപ്പിൽ ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Routes and timings may change on busy holidays. Always get your booking details in writing over WhatsApp. Send this to a friend planning a holiday trip.',
 cap_mg='Thirakkulla avadhi divasangalil boat routesum timingsum maariyaekkaam. Details whatsappil urappaakkuka. Ee vivaram koottukaarkku ayachu kodukkoo.')

duo('snd005', 'winter_visitor', 'A', 'houseboat', 'എസി പ്രവർത്തിക്കുന്ന സമയം\nതുല്യമാണോ?', [('A', 'wide', 'ബൈജൂ, എല്ലാ ഹൗസ്ബോട്ടിലും എസി സമയം ഒന്നുതന്നെയാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, അല്ല, ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് എസി സമയം മാറും.'), ('A', 'A', 'രാത്രി മാത്രം എസി ഉള്ളതും മുഴുവൻ സമയ എസിയുള്ളതും ഉണ്ട്.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ കൃത്യമായ സമയം ചോദിക്കണം.')],
 'എസി സമയം ബോട്ട് ഉടമയോട്\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടുകളിലെ എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് വ്യത്യാസപ്പെടാം. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിച്ച് ഉറപ്പാക്കുക. അലാപ്പുഴ വിശേഷങ്ങൾ കൂടുതൽ അറിയണോ?',
 cap_en='AC operating hours vary by boat and day. Make sure to confirm the exact hours before booking. Want to learn more backwater tips?',
 cap_mg='Houseboatukalile AC samayam oro boattinum vyathyasappedaam. Book cheyyum munpe ithu chodichu urappaakkuka. Alappuzha visheshangal kooduthal ariyaano?')

