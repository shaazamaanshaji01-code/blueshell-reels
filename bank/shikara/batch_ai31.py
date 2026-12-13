# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd152', 'day_trip', 'A', 'jetty', 'രാവിലെ ചെറിയ ബോട്ട് യാത്ര,\nപിന്നെ വലിയ ബോട്ട് യാത്ര.\nഇത് നിങ്ങൾ പരീക്ഷിച്ചിട്ടുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, രാവിലെ ചെറിയ ബോട്ടിൽ കനാൽ യാത്ര ചെയ്യാം.'), ('V', 'V', 'ഫാത്തിമാ, അതിന് ശേഷം വലിയ ബോട്ട് യാത്രയാകാമോ?'), ('A', 'A', 'രണ്ടും ഒരുമിച്ച് പ്ലാൻ ചെയ്യാൻ സാധിക്കും.'), ('V', 'wide', 'ഇക്കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'രണ്ട് യാത്രകൾ ഒരുപോലെ\nആസ്വദിക്കാൻ നോക്കൂ', topics.CTAS['shikara'][0], theme='new',
 cap_ml='രാവിലെ ചെറിയ ബോട്ടിലെ കനാൽ യാത്രയും തുടർന്ന് വലിയ ബോട്ടിലെ യാത്രയും ഒരുമിച്ച് പ്ലാൻ ചെയ്യാവുന്നതാണ്. ഇതിനെക്കുറിച്ചുള്ള കൂടുതൽ വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='You can plan a morning small boat canal trip followed by a large boat trip together. Ask for more details on WhatsApp.',
 cap_mg='Raavile cheriya boat-ile kanal yaatrayum thudarndu valiya boat-ile yaatrayum orumichu plan cheyyavunnathaanu.')

duo('skt153', 'budget_visitor', 'B', 'hotellobby', '3 കാര്യം:\nയാത്രയ്ക്ക് മുൻപ് ഇത് ചോദിക്കണം.\nഅില്ലെങ്കിൽ ബുദ്ധിമുട്ടാകും.', [('A', 'wide', 'ജെയ്സൺ, യാത്രയുടെ സമയം എത്രയെന്ന് ചോദിച്ചോ?'), ('V', 'V', 'നീതൂ, ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് അറിയാമോ?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും എഴുതി ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'വ്യക്തത ഉണ്ടായാൽ യാത്ര സന്തോഷകരമാകും.')],
 'എല്ലാം എഴുതി ചോദിക്കുക\nസമാധാനത്തോടെ യാത്ര ചെയ്യുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങി ഉറപ്പുവരുത്തുക.',
 cap_en='Before the trip, clearly ask and understand the boarding point and timing. Get all details in writing.',
 cap_mg='Yaatrayukku munpu boarding point-um samayamum krithyamaayi chodichu manassilaakkanam. Ella vivarangalum ezhuthi vaangi urappuvaruthuka.')

duo('skd154', 'elders_short', 'A', 'park', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടോ?\nയാത്ര പോകും മുൻപ് ഇത് ശ്രദ്ധിക്കൂ.\nസുരക്ഷയാണ് പ്രധാനം.', [('A', 'wide', 'അനന്തു, മുതിർന്നവർക്ക് കയറാൻ എളുപ്പമാണോ?'), ('V', 'V', 'ഗായത്രീ, ബോർഡിങ് സ്ഥലം സുരക്ഷിതമാണോ?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ഉണ്ടോ?'), ('V', 'wide', 'ആവശ്യമായ സഹായങ്ങൾ മുൻകൂട്ടി പറയുക.')],
 'മുതിർന്നവരുടെ സുരക്ഷയ്ക്കാണ്\nഎല്ലാറ്റിലും മുൻഗണന', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവർ കൂടെയുണ്ടെങ്കിൽ ബോർഡിങ് സ്ഥലത്തിന്റെ സൗകര്യങ്ങളെക്കുറിച്ച് ചോദിക്കണം. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉറപ്പാക്കുക.',
 cap_en='If elders are accompanying, ask about the facilities at the boarding place. Ensure life jackets for everyone.',
 cap_mg='Muthiyarnavar koodeyundengil boarding sthalathinte soukaryangalekkurichu chodikkanam. Ellavarkkum life jacket urappuvaruthuka.')

duo('skt156', 'day_trip', 'A', 'home', 'അലപ്പുഴ യാത്ര പോകുന്ന\nനിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത്\nഅച്ചട്ടായി അയച്ചു കൊടുക്കൂ.', [('A', 'wide', 'അരുണേ, ചെറിയ ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, എങ്കിൽ ഈ കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും എഴുതി ചോദിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി യാത്ര ആസ്വദിക്കുക.')],
 'ഈ വിവരങ്ങൾ കൂട്ടുകാരന്\nഉടൻ അയച്ചു കൊടുക്കൂ', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='അലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. ചെറിയ ബോട്ട് യാത്രയെക്കുറിച്ചുള്ള പ്രധാന വിവരങ്ങൾ അവർ അറിയട്ടെ.',
 cap_en='Send this video to your friend who is planning an Alleppey trip. Let them know the important details about the small boat trip.',
 cap_mg='ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

