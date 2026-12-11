# shikara: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd023', 'two_hours_only', 'B', 'jetty', 'രണ്ട് മണിക്കൂർ മാത്രമേ ഉള്ളൂ?', [('A', 'wide', 'അജ്മലേ, സമയം കൂടാതെ ഷിക്കാര കയറാൻ വേണം, പക്ഷേ ഏത് വഴിയാണ് നല്ലത് എന്ന് അറിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, കുറച്ചു ദൂരം പോകണോ, അതോ അടുത്തുള്ള കാനലുകൾ മാത്രമോ?'), ('A', 'A', 'സമയം ചോദിക്കൂ, എങ്കിൽ അവർ ഏറ്റവും ഉചിതമായ റൂട്ട് നിർദ്ദേശിക്കും.'), ('V', 'wide', 'കുറച്ച് സമയത്തും കായലുടെ കനിയങ്ങളെ നേരിൽ കാണാം.')],
 'കുറച്ച് സമയത്തിന്\nകാനൽ യാത്ര മികച്ചതാണ്', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='കൃത്യം രണ്ട് മണിക്കൂർ മാത്രമുണ്ടെങ്കിൽ ഷിക്കാര യാത്ര പെട്ടെന്ന് അവസാനിക്കും എന്ന് ആശങ്കപ്പെടേണ്ട. ഏത് കാനലുകളിലൂടെ പോകണമെന്ന് മുൻകൂടി ചോദിച്ചാൽ സമയം ഫലപ്രദമായി ഉപയോഗിക്കാം. നിങ്ങളുടെ സമയ പരിധി എത്രയാണ്?',
 cap_en='If you only have two hours for a shikara ride, worry less about running out of time. Asking about the specific canal routes in advance helps you make the most of your short window. What is your time limit for a backwater trip?',
 cap_mg='Thani randa minniqr maathram undenkil shikara yatra pettantha averasianum enna ashankapeenden. Ethe kanalekilurode pokkanam enna munnkudi chodiqqaala samayam phalapradaavayi upayogikkam. Ningeeyude samaya paridhi etraayaana?')

duo('skd024', 'sunset_seeker', 'B', 'sunset', 'സൂര്യാസ്തമയത്തിന് രണ്ട് സമയം', [('A', 'wide', 'ലിജോ, എല്ലാവരും സൂര്യാസ്തമയത്തിന് ഒരു സമയത്ത് മാത്രം കായലിൽ പോകുന്നു.'), ('V', 'V', 'രശ്മീ, രണ്ട് സമയത്തും വേത്യതയുണ്ടോ?'), ('A', 'A', 'പ്രഭാതത്തിലെ ശാന്തത, സന്ധ്യയുടെ വർണ്ണഭംഗി, രണ്ടും വ്യത്യസ്ത അനുഭവങ്ങളാണ്.'), ('V', 'wide', 'നിങ്ങളുടെ പ്രിയപ്പെട്ട സമയം ഏതാണ്?')],
 'പ്രഭാതമോ സന്ധ്യയോ\nരണ്ട് ലോകമാണ്', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ശബ്ദമില്ലാത്ത പ്രഭാത കായലും, നിറങ്ങൾ പൊഴിക്കുന്ന സന്ധ്യയും രണ്ടും തമ്മിൽ വലിയ വ്യത്യാസമുണ്ട്. നിങ്ങൾക്ക് ഏത് സമയമാണ് കൂടുതൽ ഇഷ്ടം? നിങ്ങളുടെ തിരഞ്ഞെടുപ്പ് അനുഭവത്തെ改变的 ചെയ്യും.',
 cap_en='There is a big difference between the silent morning backwaters and the colorful sunset. Which time of day do you prefer? Your choice will change the entire experience.',
 cap_mg='Shabdamillaadha prabhaath kaayalum, niram palikkunna sanchayum randum tammi valiya vyathyaayam undu. Ningeekku ethe samayamam kooduthu ishtam? Ningeeyude thirunjeeduppu anubhavayeyo changes cheyyum.')

duo('skd025', 'elders_short', 'B', 'home', 'പിതാവിനോട് പറയൂ: പെട്ടെന്ന് പോകാം', [('A', 'wide', 'അരുണേ, വയസ്സുള്ളവർക്ക് ഷിക്കാര കയറാൻ അസ്വസ്ഥതയ്ക്കുള്ള സാധ്യതയുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, എങ്ങനെ സുരക്ഷിതമാക്കാം?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് പൂർണമായും ധരിപ്പിക്കുക, കയറുമ്പോൾ കൈപിടിച്ച സഹായം നൽകുക.'), ('V', 'wide', 'സുരക്ഷയോടെ അവർക്കും കായൽ കാണാം.')],
 'കൈപിടിച്ചു\nസുരക്ഷിതമായി കയറൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='വയസ്സുള്ള വ്യക്തികൾക്ക് ഷിക്കാര യാത്രയിൽ ഒരു തരം കൗതുകമുണ്ട്. ലൈഫ് ജാക്കറ്റ് ധരിപ്പിക്കുന്നതും കയറുമ്പോൾ സഹായം നൽകുന്നതും അവർക്ക് സുരക്ഷിതമായ അനുഭവം നൽകും. ഇത് ആരുടെ പിതാവിനോ അമ്മയ്ക്കോ അയച്ചു കൊടുക്കൂ?',
 cap_en='Elderly people may feel hesitant about shikara rides. Ensuring they wear life jackets and holding their hand while boarding makes the experience safe and enjoyable. Send this to whose father or mother needs to know this?',
 cap_mg='Vayassulla vyaktikalukku shikara yaathrayil oru tharam kauthukam undu. Life jacket dharippikkunthu ayum kayrumppoyle saahayam nalukku ayum avarkku surakshithamaya anubhavam nalukku. Idu aarude pithavino ammakkay ayanchu kodukku?')

duo('skt026', 'budget_visitor', 'A', 'jetty', '3 കാര്യം: ഷിക്കാര ചോദിക്കാം', [('A', 'wide', 'അജ്മലേ, ഷിക്കാര എടുക്കുമ്പോൾ ചോദിക്കേണ്ട മുൻപാഗതികൾ ഉണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ഏതൊക്കെ ചോദ്യങ്ങളാണ് പ്രധാനം?'), ('A', 'A', 'യാത്രയുടെ ദൈർഘ്യം, ഏത് പ്രദേശങ്ങളിലൂടെ, കയറുന്ന സമയം ചോദിക്കുക.'), ('V', 'wide', 'എഴുത്തിൽ തെളിവ് വാങ്ങുന്നത് മികച്ചതാണ്.')],
 'എഴുത്തിൽ തെളിവ്\nവാങ്ങൂ, പിന്നെ പോകൂ', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ഷിക്കാര യാത്രയ്ക്ക് മുൻപ് ദൈർഘ്യം, റൂട്ട്, സമയം എന്നിവ ചോദിക്കുന്നത് നിങ്ങൾക്ക് ആവശ്യമുള്ള വിവരങ്ങൾ നൽകും. ഇത് വാട്ട്സ്ആപ്പിൽ എഴുതി ലഭിക്കുന്നത് ഉറപ്പാക്കുക. നിങ്ങൾ ഏത് പ്രദേശം സന്ദർശിക്കാൻ ആഗ്രഹിക്കുന്നു?',
 cap_en='Asking about duration, route, and time before a shikara ride gives you the necessary details. Ensure you get this in writing on WhatsApp. Which area do you wish to visit?',
 cap_mg='Shikara yaathrayku mumbai dairoyam, root, samayam ennav chodikunthu ningeekku aavashyamula vivarangal nalukku. Idhu whatsappil ezuthi labikkunthu urappakku. Ninge ethe pradesham sandarshikkana aagharikkunnu?')

duo('skd027', 'day_trip', 'A', 'canal', 'വളരെ ചെറിയ ബോട്ടാണെന്ന് സമാധാനം', [('A', 'wide', 'സുനിലേ, ഷിക്കാര വളരെ ചെറുതായതിനാൽ പലരും അത് അപകടമാണെന്ന് കരുതുന്നു.'), ('V', 'V', 'പ്രിയേ, എന്തുകൊണ്ട് സുരക്ഷിതമാണ്?'), ('A', 'A', 'ചെറിയ ബോട്ടുകൾ മറുപ്ലാനിംഗ് കഴിയില്ല, അതിനാൽ കനാലുകളിൽ പോകാൻ ഉചിതമാണ്.'), ('V', 'wide', 'ചെറിയത് സുരക്ഷിതം, വലിയത് സൗകര്യം.')],
 'ചെറിയത് സുരക്ഷിതം\nവലിയത് സൗകര്യം', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ഷിക്കാര വളരെ ചെറുതായതിനാൽ പലരും അത് അപകടമാണെന്ന് കരുതുന്നു. എന്നാൽ ചെറിയ ബോട്ടുകൾ കനാലുകളിൽ പോകാൻ വളരെ സുരക്ഷിതമാണ്. ഇത് നിങ്ങളുടെ ഷിക്കാര അനുഭവം പങ്കിട്ടയാളെ അയച്ചു കൊടുക്കൂ.',
 cap_en='Because shikara boats are very small, many think it is dangerous. However, small boats are very safe for canals. Send this to the person who shared your shikara experience.',
 cap_mg='Shikara valleru cheruthayinathinopal palaru ath aapadamayennu karuthunnu. Ennaal cheriya bottukal kanalekilu poku valleru surakshithamaanu. Idu ningeeyude shikara anubhavam panchittaayaley ayanchu kodukku.')

duo('skd028', 'two_hours_only', 'B', 'ferry', 'ഫെറിക്കടുത്തുള്ള ഷിക്കാര കയറുമ്പോൾ', [('A', 'wide', 'ടോണീ, ഫെറി ടെർമിനലിൽ നിന്ന് ഷിക്കാര കയറുമ്പോൾ പലരും മറന്നുപോകുന്നുണ്ട്.'), ('V', 'V', 'മീരേ, എന്താണ് മറന്നുപോകുന്നത്?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് വിശദമായി പരിശോധിക്കുക, കുട്ടികൾക്ക് അനുയോജ്യമായ സൈസ് ഉണ്ടോ എന്ന് നോക്കുക.'), ('V', 'wide', 'സുരക്ഷ ആദ്യം, തുടർന്ന് യാത്ര.')],
 'സുരക്ഷ ആദ്യം\nതുടർന്ന് യാത്ര', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ഫെറി ടെർമിനലിൽ നിന്ന് ഷിക്കാര കയറുമ്പോൾ ലൈഫ് ജാക്കറ്റ് വിശദമായി പരിശോധിക്കുന്നത് വളരെ പ്രധാനമാണ്. കുട്ടികൾക്കുള്ള അനുയോജ്യമായ സൈസ് ഉണ്ടോ എന്ന് ശ്രദ്ധിക്കുക. നിങ്ങൾ ലൈഫ് ജാക്കറ്റ് എപ്പോഴാണ് ധരിക്കുന്നത്?',
 cap_en='When boarding a shikara from the ferry terminal, checking the life jacket in detail is very important. Check if there is a suitable size for children. When do you usually put on your life jacket?',
 cap_mg='Ferry terminalil ninna shikara kayrumppol life jacket vishadamaayullu parishochikkunthu valleru pradhanamaanu. Kuthikkulle anuyojyamaya saise undo enna shraddhikkukku. Ninge life jacket eppozhanda dharikkunthu?')

