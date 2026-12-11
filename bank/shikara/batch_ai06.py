# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd029', 'two_hours_only', 'A', 'jetty', 'രണ്ട് മണിക്കൂർ സമയം മാത്രം ഉണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ചെറിയ സമയം കൊണ്ട് കായൽ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെയാണ് പെട്ടെന്ന് യാത്ര ശരിയാക്കുക?'), ('A', 'A', 'സമയം ചോദിച്ച് ഉറപ്പാക്കാൻ ശ്രദ്ധിക്കൂ.'), ('V', 'wide', 'കൃത്യമായ സമയം വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'ചെറിയ യാത്രകൾക്ക്\nസമയം ചോദിക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='കുറഞ്ഞ സമയം കൊണ്ട് കായൽ കാണാൻ പറ്റിയ വഴികൾ. ചെറിയ ബോട്ടുകളിൽ യാത്ര ചെയ്യുമ്പോൾ സമയം എത്രയെന്ന് ആദ്യം ചോദിക്കൂ. ഇത്തരം യാത്രകൾക്ക് ഭക്ഷണങ്ങൾ ഒന്നും ഉണ്ടാകില്ല.',
 cap_en='Quick tips for short boat trips in the backwaters. Always check the exact time duration before you start. Food is not included in these rides.',
 cap_mg='Kuranja samayam kondu kayal kanan pattiya vazhikal. Cheriya boatukalil yathra cheyumbol samayam ethrayennu chodikku.')

duo('skd030', 'day_trip', 'A', 'canal', 'വലിയ ബോട്ടുകൾ പോകാത്ത വഴികൾ അറിയാമോ?', [('A', 'wide', 'സുനിലേ, ഇടവഴികളിലൂടെയുള്ള യാത്ര ആസ്വദിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, ഏത് റൂട്ടിലൂടെയാണ് ബോട്ട് പോവുക?'), ('A', 'A', 'ഏതൊക്കെ ഏരിയകൾ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'വഴികൾ ചോദിക്കൂ\nഎഴുതി വാങ്ങൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ഇടവഴികളിലൂടെയുള്ള യാത്രകൾക്ക് ചെറിയ ബോട്ടുകൾ നല്ലതാണ്. ഏത് റൂട്ടിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിച്ച് മനസ്സിലാക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കൂ.',
 cap_en='Explore narrow canals with smaller boats. Ask about the exact route and get the details in writing on WhatsApp.',
 cap_mg='Idavazhikaliludeulla yathrakalku cheriya boatukal nallathanu. Ethu routiludeanu pokunnathennu chodichu manasilakkuka.')

duo('skd031', 'budget_visitor', 'A', 'park', 'ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് അറിയാമോ?', [('A', 'wide', 'അനന്തു, യാത്ര തുടങ്ങുന്ന സ്ഥലം മാറിപ്പോകാറുണ്ടോ?'), ('V', 'V', 'ഗായത്രീ, എവിടെയാണ് ബോട്ട് വന്ന് കയറേണ്ടത്?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'തുടங்கும் സ്ഥലം മുൻകൂട്ടി ഉറപ്പിക്കൂ.')],
 'ቦർഡിങ് പോയിന്റ്\nഉറപ്പാക്കുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='യാത്ര തുടങ്ങുന്ന സ്ഥലം കൃത്യമായി അറിയുക പ്രധാനമാണ്. ഏത് ബോർഡിങ് പോയിന്റിൽ നിന്നാണ് ബോട്ട് ലഭിക്കുക എന്ന് ചോദിക്കുക. ഇത് വിലാസമായി വാട്സാപ്പിൽ വാങ്ങുക.',
 cap_en='Knowing the exact starting point is very important. Ask for the boarding point details in advance and save it.',
 cap_mg='Yathra thudangunna sthalam krithyamayi ariyuka pradhanamanu. Ethu boarding pointil nannanu boat labikkuka ennu chodikkuka.')

duo('skt032', 'sunset_seeker', 'B', 'sunset', '3 കാര്യം: നല്ല സമയം തിരഞ്ഞെടുക്കുമ്പോൾ', [('A', 'wide', 'ലിജോ, ഏത് സമയത്താണ് കായലിൽ പോകാൻ നല്ലത്?'), ('V', 'V', 'രശ്മീ, രാവിലെയോ അതോ വൈകുന്നേരമോ?'), ('A', 'A', 'മികച്ച സമയം ഏതെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കൂ.'), ('V', 'wide', 'ആ സമയ വിവരം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.')],
 'മികച്ച സമയം\nചോദിച്ചറിയുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='രാവിലെയോ വൈകുന്നേരമോ യാത്ര ചെയ്യുന്നതാണ് നല്ലത് എന്ന് ചോദിച്ചറിയുക. ഓരോ ദിവസവും സമയങ്ങളിൽ മാറ്റങ്ങൾ ഉണ്ടാകാം. ഇത് വാട്സാപ്പിൽ ഉറപ്പാക്കുക.',
 cap_en='Find out whether morning or evening is better for your trip. Times may vary, so always confirm details on WhatsApp.',
 cap_mg='Ravilayo vaighuneramo yathra cheyyunnathanu nallathu ennu chodichariyuka. Oro divasavum samayangalil matarangal undakam.')

duo('skd033', 'elders_short', 'B', 'houseboat', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ചെറിയ ബോട്ടുകളിൽ കയറുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'ലക്ഷ്മീ, എങ്ങനെയാണ് സുരക്ഷിതമായി ബോർഡു ചെയ്യുക?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് നോക്കുക.'), ('V', 'wide', 'സുരക്ഷാ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക.')],
 'ലൈഫ് ജാക്കറ്റ്\nഉറപ്പാക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവരുമായി യാത്ര ചെയ്യുമ്പോൾ പ്രത്യേക ശ്രദ്ധ വേണം. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക. സുരക്ഷാ വിവരങ്ങൾ ചോദിച്ചറിയൂ.',
 cap_en='Take extra care when traveling with elders. Ensure life jackets are available for everyone on board.',
 cap_mg='Muthirndavarumayi yathra cheyumbol prathyeka shraddha venam. Ellavarkkum life jacket undennu urappakkuka.')

duo('skd034', 'two_hours_only', 'A', 'canal', 'യാത്ര പോകും മുൻപ് ഇത് ചോദിച്ചോ?', [('A', 'wide', 'സുനിലേ, ചെറിയ ബോട്ടുകളിൽ എപ്പോഴൊക്കെയാണ് സർവീസ്?'), ('V', 'V', 'പ്രിയേ, ഏതൊക്കെ കാര്യങ്ങൾ ചോദിക്കണം?'), ('A', 'A', 'സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് എന്നിവ ചോദിക്കൂ.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ\nവിവരങ്ങൾ നേടൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='യാത്ര പുറപ്പെടുന്നതിന് മുൻപ് പ്രധാനപ്പെട്ട കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. സമയവും റൂട്ടും വ്യക്തമായി വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.',
 cap_en='Ask important questions before starting your trip. Get clear details about time and route on WhatsApp.',
 cap_mg='Yathra purappedunnatinu munpu pradhanappetta karyangal chodichu manasilakkuka. Samayavum routum vyaktamayi whatsappil chodichu vanguka.')
