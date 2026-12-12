# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd072', 'prewedding', 'B', 'houseboat', 'പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ട് സമയം തെറ്റിയോ?\nലൈറ്റ് കിട്ടാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ബൈജൂ, വെളിച്ചം കിട്ടാൻ വൈകിയോ?'), ('V', 'V', 'ലക്ഷ്മീ, എപ്പോഴാണ് ബെസ്റ്റ് ടൈം?'), ('A', 'A', 'ഗോൾഡൻ അവർ ടൈം നോക്കൂ.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഷൂട്ട് തീർക്കാം.')],
 'സമയം നോക്കി\nഷൂട്ട് ചെയ്യാം', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ടിന് സമയം വളരെ പ്രധാനമാണ്. രാവിലെയും വൈകുന്നേരവും ഉള്ള വെളിച്ചം ഉപയോഗിക്കുക. നിങ്ങളുടെ ഷൂട്ട് പ്ലാൻ എങ്ങനെയാണ്?',
 cap_en='Timing is everything for pre-wedding shoots. Use the golden hour light wisely. How is your shoot planned?',
 cap_mg='Pre-wedding shoot-inu time romba important aanu. Morning and evening light use cheyyuka. Ningalude shoot enganeyundu?')

duo('shd073', 'content_creator', 'B', 'canal', 'കണ്ടന്റ് ഷൂട്ട് പെർമിഷൻ ചോദിച്ചോ?\nഅനുമതി ഇല്ലെങ്കിൽ പ്രശ്നമാകും.', [('A', 'wide', 'സുനിലേ, പെർമിഷൻ ചോദിക്കാൻ മറന്നോ?'), ('V', 'V', 'പ്രിയേ, ആരോടാണ് ആദ്യം ചോദിക്കേണ്ടത്?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എഴുതി വാട്സാപ്പിൽ വാങ്ങുക.')],
 'പെർമിഷൻ ചോദിക്കൂ\nസുരക്ഷിതമായി ഷൂട്ട് ചെയ്യാം', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='കണ്ടന്റ് ഷൂട്ട് ചെയ്യുമ്പോൾ അനുമതി ചോദിക്കാൻ മറക്കരുത്. ഓപ്പറേറ്ററോട് സംസാരിച്ച് വാട്സാപ്പിൽ ഉറപ്പ് വരുത്തുക. നിങ്ങൾ എന്ത് ഷൂട്ട് ആണ് പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en="Don't forget to ask for shoot permission. Confirm with the operator and get it in writing on WhatsApp. What are you planning to shoot?",
 cap_mg='Content shoot cheyyumbol permission chodikkan marakkenda. Operator-odu samsarichu WhatsApp-il urappu varuthuka. Ningal enthu shoot aanu plan cheyyunnathu?')

duo('shd074', 'family_photos', 'B', 'sunset', 'ഫാമിലി ഫോട്ടോക്ക് സ്ഥലം പരതിയോ?\nഡെക്കിൽ സുരക്ഷിതമായി നിൽക്കാം.', [('A', 'wide', 'ലിജോ, കുട്ടികൾ ഡെക്കിൽ ഓടുന്നുണ്ടോ?'), ('V', 'V', 'രശ്മീ, സുരക്ഷ ഉറപ്പാക്കാൻ എന്ത് വേണം?'), ('A', 'A', 'എല്ലാവരും ലൈഫ് ജാക്കറ്റ് ഇടുക.'), ('V', 'wide', 'കുടുംബത്തോടൊപ്പം സേഫ് ആയിരിക്കാം.')],
 'സുരക്ഷ പ്രധാനം\nഫോട്ടോസ് മനോഹരം', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കുടുംബത്തോടൊപ്പം ഫോട്ടോ എടുക്കുമ്പോൾ സുരക്ഷയ്ക്കാണ് ഒന്നാം സ്ഥാനം. എല്ലാവരും ലൈഫ് ജാക്കറ്റ് ധരിക്കുക. ഈ വിശേഷങ്ങൾ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Safety comes first when taking family photos. Make sure everyone wears life jackets. Send this to someone who needs it.',
 cap_mg='Family-yodu koode photo edukkumbol safety aanu mukhyam. Ellarum life jacket dharikkuka. Indha visheshangal koottukarkku ayachu kodukku.')

duo('shd075', 'save_the_date', 'A', 'ferry', 'ഡ്രോൺ പറത്താൻ അനുമതി വേണോ?\nചട്ടങ്ങൾ അറിയാതെ പറത്തരുത്.', [('A', 'wide', 'ടോണീ, ഡ്രോൺ പറത്താൻ അനുമതി ഉണ്ടോ?'), ('V', 'V', 'മീരേ, ഇന്ത്യൻ ചട്ടങ്ങൾ നോക്കിയോ?'), ('A', 'A', 'ആദ്യം അനുമതി വാങ്ങി പരിശോധിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി ഡ്രോൺ പറത്താം.')],
 'നിയമങ്ങൾ അറിയുക\nഷൂട്ട് ഗ്രേറ്റ് ആക്കുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ഡ്രോൺ ഉപയോഗിക്കാൻ അനുമതി ആവശ്യമാണ്. ഇന്ത്യയുടെ ഡ്രോൺ നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക. നിങ്ങളുടെ അടുത്ത ഷൂട്ട് എവിടെയാണ്?',
 cap_en="Drone use requires proper permission. Follow India's drone rules carefully. Where is your next shoot?",
 cap_mg='Drone use cheyyan permission aavashyamundu. India-yude drone rules strict aayi palikkuka. Ningalude adutha shoot evide aanu?')

duo('shd076', 'prewedding', 'A', 'balcony', 'വസ്ത്രങ്ങൾ മാറ്റാൻ സ്ഥലമില്ലേ?\nഷൂട്ട് ചെയ്യുമ്പോൾ വിഷമം വരുമോ?', [('A', 'wide', 'വിവേക്, വസ്ത്രം മാറാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'അമ്മൂ, മുൻകൂട്ടി ചോദിച്ചിരുന്നോ?'), ('A', 'A', 'ബോട്ട് ഓപ്പറേറ്ററോട് സംസാരിക്കുക.'), ('V', 'wide', 'സൗകര്യം മുൻകൂട്ടി ഉറപ്പാക്കുക.')],
 'ചോദിച്ചു മനസ്സിലാക്കൂ\nസമാധാനമായി ഷൂട്ട് ചെയ്യാം', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='വസ്ത്രങ്ങൾ മാറ്റാൻ ഉള്ള സൗകര്യത്തെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുക. ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യാസങ്ങൾ ഉണ്ടാകാം. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask in advance about changing outfit facilities. This may vary by boat. Send this info to your friends who need it.',
 cap_mg='Vasthrangal mattan ulla సౌkaryathhekkurichu munkooti chodikkuka. Oru boat-inum ithil vyathyasangal undakam. Indha vivaram ningalude friends-inu ayachu kodukku.')

