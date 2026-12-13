# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd146', 'two_hours_only', 'A', 'jetty', 'ഷിക്കാര എന്തിനാണ് ഉപയോഗിക്കുന്നത്?\nവലിയ ബോട്ടുകൾക്ക് കയറാൻ പറ്റാത്ത\nചെറിയ കനാലുകളിലൂടെ പോകാൻ.', [('A', 'wide', 'അജ്മലേ, വലിയ ബോട്ട് പോകാത്ത വഴികൾ\nപോകുവാൻ ഇത് നോക്കൂ.'), ('V', 'V', 'ഫാത്തിമാ, ചെറിയ കനാലുകൾ ആണോ\nഇതിന്റെ പ്രധാന പ്രത്യേകത?'), ('A', 'A', 'അതെ, ഇടുങ്ങിയ വഴികളിലൂടെ\nപോകാൻ ഇത് സഹായിക്കും.'), ('V', 'wide', 'സമയം കുറവുള്ളപ്പോൾ\nഇതുപോലെയുള്ളവ തിരഞ്ഞെടുക്കാം.')],
 'ചെറിയ കനാലുകൾ\nകാണാൻ ഇത് ബെസ്റ്റാണ്', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='വലിയ ബോട്ടുകൾ പോകാത്ത ചെറിയ കനാലുകളിലൂടെ യാത്ര ചെയ്യാൻ ഷിക്കാര ഉപയോഗിക്കാം. സമയം കുറവുള്ള യാത്രകൾക്ക് ഇത് വളരെ അനുയോജ്യമാണ്. ആലപ്പുഴയിൽ വരുമ്പോൾ ഇത് ചെയ്യാറുണ്ടോ?',
 cap_en='Shikara boats are ideal for exploring small canals where large boats cannot enter. This makes them perfect for short trips. Do you prefer small boat rides?',
 cap_mg='Valiya botukal pokatha cheriya kanalukalude yatra cheyyan shikara upayogikkam. Samayam kuravulla yatraklukku ithu valare anuyojyamanu. Alappuzhayil varumbol ithu cheyaru undo?')

duo('skd147', 'day_trip', 'B', 'canal', 'രാവിലെ ഷിക്കാരയും ഒപ്പം\nഓവർനൈറ്റ് ഹൗസ്ബോട്ടും\nഒരുമിച്ച് പ്ലാൻ ചെയ്യാമോ?', [('A', 'wide', 'സുനിലേ, രണ്ട് യാത്രകളും ഒരുമിച്ച്\nചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും, സമയക്രമം\nമുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'ആദ്യം ചെറിയ ബോട്ട്\nപിന്നെ വലിയ ബോട്ട്.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി ചോദിച്ചുറപ്പിക്കുക.')],
 'രണ്ട് യാത്രകളും\nഒരുമിച്ച് പ്ലാൻ ചെയ്യാം', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='രാവിലെ ചെറിയ ബോട്ട് യാത്രയും ഒപ്പം വലിയ ബോട്ട് യാത്രയും ഒരുമിച്ച് പ്ലാൻ ചെയ്യാൻ സാധിക്കും. ഇതിന്റെ സമയക്രമം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് എപ്പോഴും നല്ലതാണ്.',
 cap_en='You can plan a morning shikara ride combined with an overnight houseboat trip. Always confirm the timing in writing on WhatsApp before you start.',
 cap_mg='Ravile cheriya boat yatrayum oppam valiya boat yatrayum orumichu plan cheyyan sadikkum. Ithinte samayakramam munkooti chodichu manassilakkuka. Whatsappil ezhuthi chodikkunpathu eppozhum nallathanu.')

duo('skd148', 'sunset_seeker', 'B', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ ഏറ്റവും\nയോജിച്ച സമയം\nഏതാണെന്ന് അറിയാമോ?', [('A', 'wide', 'ലിജോ, വൈകുന്നേരം കായലിൽ\nകാഴ്ചകൾ കാണാൻ പോകാം.'), ('V', 'V', 'രശ്മീ, എപ്പോഴാണ് കൃത്യമായി\nቦർഡിങ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഓരോ ദിവസവും സമയം\nമാറിക്കൊണ്ടിരിക്കാം.'), ('V', 'wide', 'ഓപ്പറേറ്ററോട് കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സൂര്യസ്തമയം കാണാൻ\nസമയം ചോദിച്ചറിയുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='സൂര്യസ്തമയം കാണാൻ കായലിൽ ഇറങ്ങുമ്പോൾ കൃത്യമായ സമയം ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കണം. കാലാവസ്ഥയ്ക്കും ദിവസത്തിനും അനുസരിച്ച് ഇത് മാറാം. ഈ യാത്ര നിങ്ങൾ എപ്പോഴാണ് പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='Ask the operator for the best time to catch the sunset on the backwaters as timings can vary. When are you planning to experience this?',
 cap_mg='Suryasthmayam kanan kayalil irangumbol krithyamaaya samayam operatorodu chodichu manassilakkanam. Kalamasthyakkum divasathinum അനുസരിച്ച് ithu maram.')

duo('skd149', 'elders_short', 'A', 'veranda', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടെങ്കിൽ\nയാത്രയിൽ ശ്രദ്ധിക്കേണ്ട\nപ്രധാന കാര്യം.', [('A', 'wide', 'ബാലാ, പ്രായമായവർക്ക് ബോർഡിങ്\nപ്രയാസമാകുമോ?'), ('V', 'V', 'ശാന്തേ, സുരക്ഷിതമായി കയറാൻ\nസൗകര്യമുള്ള സ്ഥലം നോക്കണം.'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് ഏതെന്ന്\nമുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്\nഉണ്ടെന്ന് ഉറപ്പാക്കുക.')],
 'മുതിർന്നവരുടെ സുരക്ഷയ്ക്ക്\nമുൻഗണന നൽകുക', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='മുതിർന്നവർ ഒപ്പം ഉണ്ടെങ്കിൽ ബോർഡിങ് പോയിന്റും സൗകര്യങ്ങളും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. എല്ലാവർക്കും ആവശ്യമായ ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. ഈ വിവരം യാത്ര പോകാൻ തയ്യാറെടുക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='If elders are with you, check the boarding point and facilities in advance. Ensure life jackets are available for everyone. Send this to a friend planning a trip.',
 cap_mg='Muthirnavar oppam undengil boarding pointum soukaryangalum munkooti chodichu manassilakkanam. Ellavarkkum avashyamaya life jackethukal undennu urappakkuka.')

duo('skt150', 'day_trip', 'B', 'home', 'യാത്ര പോകും മുൻപ്\nഈ വിവരങ്ങൾ എല്ലാം\nഎഴുതി ചോദിച്ചോ?', [('A', 'wide', 'അരുണേ, എല്ലാം വാട്സാപ്പിൽ\nചോദിക്കുന്നത് നല്ലതാണോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, പിന്നീട്\nതർക്കങ്ങൾ ഒഴിവാക്കാം.'), ('A', 'A', 'സമയം, റൂട്ട്, മറ്റ് കാര്യങ്ങൾ\nഎഴുതി വാങ്ങുക.'), ('V', 'wide', 'സുരക്ഷിതമായ യാത്രയ്ക്ക്\nഇത് ആവശ്യമാണ്.')],
 'എല്ലാ കാര്യങ്ങളും\nഎഴുതി ചോദിക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='യാത്രയ്ക്ക് ആവശ്യമായ എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുന്നത് നല്ലതാണ്. ഇത് പിന്നീട് ഉണ്ടാകുന്ന തെറ്റിധാരണകൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഈ വിവരം പുതിയൊരു സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Get all trip details confirmed in writing on WhatsApp to avoid misunderstandings later. Send this to your friend who needs a helpful travel reminder.',
 cap_mg='Yatraykku avashyamaaya ella vivarangalum whatsappil ezhuthi chodichu vangunnathu nallathanu. Ithu pinnedu undakunna thettidharanakal ozhivakkan sahayyikkum.')

