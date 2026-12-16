# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd190', 'elders_trip', 'B', 'jetty', 'വയസ്സായവർക്ക് ഹൗസ്ബോട്ടിൽ\nകയറാൻ ബുദ്ധിമുട്ടാകുമോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിയെയും കൂട്ടി ആലപ്പുഴയിൽ വരാനാ പ്ലാൻ, ബോട്ട് കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ്പ് ശ്രദ്ധിക്കണം, അത് കടക്കാൻ സഹായം ചോദിക്കണം.'), ('A', 'A', 'അവർക്ക് നടക്കാൻ ബുദ്ധിമുട്ടുള്ളത് കൊണ്ട് പേടിയുണ്ട്.'), ('V', 'wide', 'റാംപ് സൗകര്യമുള്ള ബോട്ടുകൾ ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'ബാത്ത്റൂമും ബെഡ്റൂമും അവർക്ക് എളുപ്പത്തിൽ എത്താൻ പറ്റുന്നതാണെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഇത് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'മുതിർന്നവരുടെ സൗകര്യം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ മുതിർന്നവർക്ക് കയറാൻ പ്രയാസമുണ്ടാകുമോ? ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ കാര്യങ്ങൾ നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Are you planning an Alleppey houseboat trip with elders? Check boarding accessibility and bedroom locations before booking. Ask these questions in advance.',
 cap_mg='Alleppey houseboat trip-il elders-nu boarding easy aano? Booking-nu munpu ee karyangal chodikku. Ningalkku ee video upayogapradham aayo?')

duo('fmd192', 'non_swimmers', 'B', 'veranda', 'നീന്തൽ അറിയില്ലെങ്കിൽ\nഹൗസ്ബോട്ടിൽ ലൈഫ് ജാക്കറ്റ് നിർബന്ധമോ?', [('A', 'wide', 'ബാലാ, എനിക്ക് നീന്തൽ അറിയില്ല, ഹൗസ്ബോട്ട് ഡെക്കിൽ ഇറങ്ങുമ്പോൾ പേടിയാകുന്നു.'), ('V', 'V', 'ശാന്തേ, നീന്തൽ അറിയാത്തവർ ഓപ്പൺ ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കണം.'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ബോട്ടിൽ ഉണ്ടാകുമോ?'), ('V', 'wide', 'ഉണ്ടാകും, എല്ലാവർക്കും കൃത്യമായ അളവിലുള്ള ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'കുട്ടികൾക്കും ചെറിയ സൈസ് ജാക്കറ്റുകൾ ഉണ്ടോ എന്ന് നേരത്തെ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷയുടെ കാര്യത്തിൽ റിസ്ക് എടുക്കാൻ പാടില്ലല്ലോ.')],
 'ലൈഫ് ജാക്കറ്റ്\nസുരക്ഷയ്ക്ക് അത്യാവശ്യം', topics.CTAS['family'][0], theme='new',
 cap_ml='നീന്തൽ അറിയാത്തവർ ഹൗസ്ബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട സുരക്ഷാ കാര്യങ്ങൾ. ലൈഫ് ജാക്കറ്റുകളുടെ ലഭ്യത മുൻകൂട്ടി ഉറപ്പാക്കുക. സുരക്ഷിതമായ യാത്രയ്ക്ക് ഇത് സഹായിക്കും.',
 cap_en='Non-swimmers should always wear life jackets on open decks during a houseboat cruise. Ensure correct sizes are available for everyone. Is safety your priority?',
 cap_mg='Neendhal ariyathavar houseboat-il life jacket dharikkanam. Ellavarkkumulla size undennu urappakkuka. Safety-kk ivide pradhaanyam nalkoo.')

duo('fmd193', 'joint_family', 'B', 'home', 'ഫാമിലിക്ക് ഡേ ക്രൂയിസ്\nമതിയോ അതോ താമസമോ?', [('A', 'wide', 'അരുണേ, കുടുംബവുമായി ആലപ്പുഴ വരുമ്പോൾ ഡേ ക്രൂയിസ് എടുക്കണോ താമസം വേണോ?'), ('V', 'V', 'സ്നേഹേ, നിങ്ങളുടെ സമയവും താൽപ്പര്യവും അനുസരിച്ച് ഇത് 15 സെക്കൻഡിൽ തീരുമാനിക്കാം.'), ('A', 'A', 'രണ്ടിന്റെയും സമയം വ്യത്യാസമുണ്ടാകുമോ?'), ('V', 'wide', 'അതെ, ഓരോ ബോട്ടിനും ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയം വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'ക്രൂയിസിങ് സമയം എത്ര മണിക്കൂർ ഉണ്ടെന്ന് നേരത്തെ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'സമയം അറിഞ്ഞാൽ പ്ലാൻ ചെയ്യാൻ എളുപ്പമായിരിക്കും.')],
 'ക്രൂയിസിങ് സമയം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ ഡേ ക്രൂയിസ് മതിയോ അതോ ഹൗസ്ബോട്ടിൽ താമസിക്കണോ? സമയക്രമം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. പ്ലാൻ ചെയ്യുന്നതിന് മുൻപ് ഇത് ശ്രദ്ധിക്കൂ.',
 cap_en='Choosing between a day cruise and an overnight stay in Alleppey? Check the specific cruising and check-in times for each boat via WhatsApp. Which one do you prefer?',
 cap_mg='Day cruise aano overnight stay aano nallath? Check-in, check-out timings oro bottinum vyathyastham aanu. Ningal ethu thiranjedukkum?')

duo('fmd194', 'first_family_trip', 'B', 'office', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nഫാമിലി ട്രിപ്പിന് ഏത് ദിവസം?', [('A', 'wide', 'രാഹുലേ, ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ ഫാമിലി ട്രിപ്പിന് ഏത് ദിവസമാണ് നല്ലത്?'), ('V', 'V', 'നേഹേ, തിരക്ക് കുറഞ്ഞ ദിവസങ്ങൾ നോക്കി പ്ലാൻ ചെയ്യുന്നതാണ് എപ്പോഴും നല്ലത്.'), ('A', 'A', 'എല്ലാ ദിവസവും ഒരേ പോലെ ആയിരിക്കില്ലേ?'), ('V', 'wide', 'അല്ല, സീസൺ അനുസരിച്ചും ദിവസങ്ങൾ അനുസരിച്ചും മാറ്റങ്ങൾ ഉണ്ടാകും.'), ('V', 'V', 'ലഭ്യതയും സമയവും നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുന്നത് ബുദ്ധിമുട്ട് ഒഴിവാക്കും.'), ('A', 'wide', 'അവധിക്ക് വരുമ്പോൾ ഈ വീഡിയോ എന്റെ ഇക്കയ്ക്ക് അയച്ചു കൊടുക്കാം.')],
 'ഗൾഫിലുള്ള ഇക്കയ്ക്ക്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുന്നവർ കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കാൻ. തിരക്ക് കുറഞ്ഞ ദിവസങ്ങൾ നോക്കി പ്ലാൻ ചെയ്യൂ. ഇത് ആവശ്യമുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a family houseboat trip during your vacation from the Gulf? Choose less crowded days for a better experience. Send this to someone planning a trip.',
 cap_mg='Gulf-il ninnu varumbol family trip-nu ethu divasam nallath? Thirakku kuranja divasangal thiranjedukkuka. Ee video ikkakku ayachu kodukkamo?')
