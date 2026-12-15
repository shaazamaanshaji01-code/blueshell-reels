# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd183', 'avoid_surprises', 'B', 'houseboat', 'രാത്രിയിൽ ഹൗസ്ബോട്ട്\nഓടില്ലേ? ഇത് അറിഞ്ഞിരിക്കണം', [('A', 'wide', 'ബൈജൂ, രാത്രിയിൽ കായലിലൂടെ ഹൗസ്ബോട്ട് യാത്ര ഉണ്ടാകില്ലേ? എനിക്ക് സംശയമുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ല, വൈകുന്നേരം ആകുമ്പോൾ ബോട്ട് ഒരിടത്ത് പാർക്ക് ചെയ്യും. അതാണ് നിയമം.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? നേരം വെളുക്കുവോളം യാത്ര ഉണ്ടാകില്ലേ?'), ('V', 'wide', 'മീൻപിടുത്തക്കാർ കായലിൽ വല വിരിക്കുന്ന സമയം ആയതുകൊണ്ട് രാത്രി യാത്ര അനുവദിക്കില്ല.'), ('V', 'V', 'എവിടെയാണ് ബോട്ട് നിർത്തുന്നത് എന്നും എത്ര മണിക്ക് യാത്ര തുടങ്ങും എന്നും നേരത്തെ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, വൈകുന്നേരം ബോട്ട് നിർത്തിയാൽ പിന്നെ എന്ത് ചെയ്യും എന്ന് പ്ലാൻ ചെയ്യാം.')],
 'യാത്ര തുടങ്ങുന്ന സമയം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ രാത്രി ക്രൂയിസ് ഉണ്ടാകുമോ? നിയമപരമായ കാരണങ്ങളാൽ രാത്രിയിൽ ബോട്ടുകൾക്ക് യാത്ര ചെയ്യാൻ അനുവാദമില്ല. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിച്ചു മനസ്സിലാക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Do houseboats cruise at night in Alleppey? Due to fishing regulations, boats must anchor in the evening. Ask about the parking location before you book. Comment for more tips.',
 cap_mg='Alleppey houseboat rathri odumo? Government rules prakaram evening park cheyyanam. Booking-nu munpu timings chodikku. Kooduthal ariyan comment cheyyu.')

duo('ckd184', 'night_halt_first_timer', 'A', 'balcony', 'ബോട്ട് പാർക്ക് ചെയ്താൽ\nപിന്നെ എന്ത് ചെയ്യും?', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് വൈകുന്നേരം പാർക്ക് ചെയ്താൽ പിന്നെ ബോറടിക്കില്ലേ?'), ('V', 'V', 'അമ്മൂ, അതുകൊണ്ട് വൈകുന്നേരത്തെ കാര്യങ്ങൾ നേരത്തെ തന്നെ പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'അവിടെ വേറെ ആക്ടിവിറ്റീസ് എന്തെങ്കിലും ഉണ്ടാകുമോ?'), ('V', 'wide', 'ചിലയിടത്ത് ചെറിയ ബോട്ട് യാത്രയോ ഗ്രാമങ്ങളിലൂടെയുള്ള നടത്തമോ കിട്ടും.'), ('V', 'V', 'ബുക്കിംഗിന് മുൻപ് എന്തൊക്കെ സൗകര്യങ്ങൾ ഉണ്ടെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'അത് നല്ലതാണ്, രാത്രി ബോറടിക്കാതെ ഇരിക്കാൻ എന്തെങ്കിലും കൂടെ കരുതാം.')],
 'വൈകുന്നേരത്തെ പ്ലാൻ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് വൈകുന്നേരം പാർക്ക് ചെയ്ത ശേഷം എന്ത് ചെയ്യും? വില്ലേജ് വാക്കോ മ്യൂസിക്കോ ഉണ്ടോ എന്ന് നേരത്തെ ചോദിക്കണം. നിങ്ങളുടെ അടുത്ത ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ ഇത് സഹായിക്കും.',
 cap_en='What to do after the houseboat anchors in the evening? Ask about village walks or small boat rides in advance. Plan your evening entertainment beforehand.',
 cap_mg='Houseboat evening park cheythaal enthu cheyyum? Village walk undo ennu munpe chodikku. Night entertainment koode karuthunnathu nallathaanu.')

duo('ckd185', 'online_booker', 'B', 'home', 'ഷെയർഡ് ബോട്ട് ആണോ\nപ്രൈവറ്റ് ആണോ? ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, ഞാൻ ഓൺലൈനിൽ ഒരു ബോട്ട് കണ്ടു, പക്ഷെ അത് ഞങ്ങൾക്ക് മാത്രമാണോ എന്ന് ഉറപ്പില്ല.'), ('V', 'V', 'സ്നേഹേ, അത് വലിയൊരു അബദ്ധമാണ്, ഷെയർഡ് ബോട്ട് ആണോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'വേറെ ആളുകൾ കൂടെ വന്നാൽ പ്രൈവസിയെ ബാധിക്കില്ലേ?'), ('V', 'wide', 'തീർച്ചയായും, ബോട്ട് മുഴുവനായി നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമാണോ എന്ന് എഴുതി വാങ്ങണം.'), ('V', 'V', 'ബെഡ്റൂമുകളുടെ എണ്ണവും എത്ര പേർക്ക് വരെ വരാം എന്നും വ്യക്തമാക്കണം.'), ('A', 'wide', 'ഇപ്പോഴാണ് ആശ്വാസമായത്, ഞാൻ ഉടനെ തന്നെ ഇത് ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'പ്രൈവറ്റ് ബോട്ട് ആണെന്ന്\nഎഴുതി വാങ്ങൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അത് പ്രൈവറ്റ് ആണോ ഷെയർഡ് ആണോ എന്ന് ഉറപ്പുവരുത്തണം. നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമായി ബോട്ട് വേണമെങ്കിൽ അത് നേരത്തെ ചോദിക്കൂ. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Is it a shared or private houseboat? Always confirm in writing if the entire boat is reserved for your group only. Ask about guest limits before paying.',
 cap_mg='Houseboat shared aano private aano? Full boat ningalkku mathram aano ennu WhatsApp-il chodikkaam. Guest limit koode urappikkuka.')

duo('ckd186', 'first_booking', 'B', 'office', 'എസി എപ്പോഴൊക്കെ കിട്ടും?\nഇത് ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ടിൽ ഫുൾ ടൈം എസി ഉണ്ടാകില്ലേ? നല്ല ചൂടുള്ള സമയമാണല്ലോ.'), ('V', 'V', 'നേഹേ, പല ബോട്ടുകളിലും രാത്രി മാത്രമാണ് എസി പ്രവർത്തിക്കുന്നത്.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? പകൽ സമയത്ത് ചൂട് എടുക്കില്ലേ?'), ('V', 'wide', 'ജനറേറ്ററിൽ പ്രവർത്തിക്കുന്നത് കൊണ്ട് എസി മണിക്കൂറുകൾ നിശ്ചയിച്ചിട്ടുണ്ടാകും.'), ('V', 'V', 'എത്ര മണി മുതൽ എത്ര മണി വരെ എസി കിട്ടും എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, വെറുതെ പോയിട്ട് ബുദ്ധിമുട്ടേണ്ടല്ലോ. ഞാൻ ചോദിക്കാം.')],
 'എസി സമയക്രമം\nവാട്സാപ്പിൽ വാങ്ങൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ എസി സമയത്തെക്കുറിച്ച് കൃത്യമായി അറിയാമോ? രാത്രി മാത്രം എസി കിട്ടുന്ന ബോട്ടുകൾ ഉണ്ട്. ബുക്കിംഗിന് മുൻപ് സമയം ചോദിച്ചു ഉറപ്പുവരുത്തുക.',
 cap_en='Do you know the AC timings on a houseboat? Many boats provide AC only at night. Always get the exact AC hours in writing before you book.',
 cap_mg='Houseboat AC timings ariyamoo? Rathri mathram AC ulla boatukal undu. Exact timings WhatsApp-il chodichu urappikkuka.')

duo('ckd187', 'far_away_booker', 'B', 'veranda', 'അഡ്വാൻസ് പണം അയക്കും\nമുൻപ് ഇത് വാങ്ങിയിട്ടുണ്ടോ?', [('A', 'wide', 'ബാലാ, ഞാൻ ദൂരെ നിന്നാണ് ബുക്ക് ചെയ്യുന്നത്, അഡ്വാൻസ് കൊടുത്താൽ എന്ത് ഉറപ്പാണുള്ളത്?'), ('V', 'V', 'ശാന്തേ, ആർക്കാണ് പണം അയക്കുന്നത് എന്നും അവർ തരുന്ന റിസീറ്റും ശ്രദ്ധിക്കണം.'), ('A', 'A', 'വെറുതെ ഗൂഗിൾ പേ ചെയ്താൽ മതിയോ? വേറെ എന്തെങ്കിലും വേണോ?'), ('V', 'wide', 'അഡ്വാൻസ് കിട്ടിയാൽ കൃത്യമായ ഒരു റിസീറ്റ് ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'അതിൽ ബോട്ടിന്റെ പേരും തിയതിയും വ്യക്തമായി രേഖപ്പെടുത്തിയിരിക്കണം.'), ('A', 'wide', 'അത് ശരിയാണ്, പേയ്മെന്റ് ചെയ്യുന്നതിന് മുൻപ് ഞാൻ ഇത് ആവശ്യപ്പെടാം.')],
 'പണം നൽകിയാൽ\nറിസീറ്റ് ചോദിക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗിനായി അഡ്വാൻസ് നൽകുമ്പോൾ ശ്രദ്ധിക്കുക. കൃത്യമായ റിസീറ്റ് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം. സുരക്ഷിതമായ യാത്രയ്ക്ക് ഇത് അത്യാവശ്യമാണ്.',
 cap_en='Before paying the advance for your houseboat, ensure you get a proper receipt. It should mention the boat name and date. Stay safe while booking.',
 cap_mg='Advance kodukkum munpu receipt chodikkuka. Boat perum date-um athil undennu urappikkuka. Safe booking tips-nu comment cheyyu.')

duo('ckd188', 'burned_before', 'A', 'jetty', 'ബോട്ട് എവിടെ വരും?\nആരെ വിളിക്കും? ഇത് ചോദിക്കൂ', [('A', 'wide', 'അജ്മലേ, കഴിഞ്ഞ തവണ ബോട്ട് എവിടെയാണെന്ന് കണ്ടുപിടിക്കാൻ ഒരുപാട് ബുദ്ധിമുട്ടി.'), ('V', 'V', 'ഫാത്തിമാ, അത് ഒഴിവാക്കാൻ ബോർഡിംഗ് പോയിന്റ് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'ജെട്ടിയിൽ ചെന്നിട്ട് ആരെയാണ് വിളിക്കേണ്ടത് എന്ന് അറിയില്ലായിരുന്നു.'), ('V', 'wide', 'പോകുന്ന ദിവസം വിളിക്കാൻ ഒരാളുടെ നമ്പറും ലൊക്കേഷനും വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'V', 'കൃത്യമായി എവിടെ എത്തണം എന്ന് അറിഞ്ഞാൽ സമയം ലാഭിക്കാം.'), ('A', 'wide', 'ഇത്തവണ അബദ്ധം പറ്റില്ല, ഞാൻ ആ നമ്പറും ലൊക്കേഷനും നേരത്തെ ചോദിക്കാം.')],
 'ലൊക്കേഷനും നമ്പറും\nനേരത്തെ വാങ്ങൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് ജെട്ടിയിൽ ചെന്നിട്ട് ബോട്ട് തിരഞ്ഞ് നടക്കേണ്ടി വരാറുണ്ടോ? ബോർഡിംഗ് പോയിന്റും കോൺടാക്റ്റ് നമ്പറും നേരത്തെ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.',
 cap_en="Avoid searching for your houseboat at the jetty. Always ask for the exact boarding location and a contact person's number on WhatsApp in advance.",
 cap_mg='Boarding point-um contact number-um munpe chodikku. Jetty-il chennu boat thirayendi varilla. Trip easy aakkan ithu cheyyu.')
