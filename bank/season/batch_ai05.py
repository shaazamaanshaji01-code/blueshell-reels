# season: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd019', 'monsoon_lover', 'A', 'houseboat', 'മഴക്കാലത്ത് യാത്ര അറിയില്ലേ\nമേഘാവകാശം നോക്കൂ\nമഴ നല്ലതാണോ?', [('A', 'wide', 'ബൈജൂ, മഴ പെയ്യുമോ എന്ന് ഡൂബറില്ലല്ലോ'), ('V', 'V', 'ലക്ഷ്മീ, എപ്പോഴും മാറിയേക്കാം, ഭയപ്പെടരുത്'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് മൗസം ഇമാഡ് ഫോർ\u200cകോസ്റ്റ് നോക്കുക'), ('V', 'wide', 'കൃത്യമായ വിവരം മാത്രം വിശ്വസിക്കൂ')],
 'മഴ നല്ലതാണോ\nഅല്ല, സുരക്ഷയാണ്', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് ആലപ്പുഴയിലേക്ക് യാത്ര ചെയ്യാൻ തീരുമാനിച്ചോ? വിശ്വാസങ്ങളിൽ നിന്ന് മാറി, യാത്രയ്ക്ക് മുമ്പ് ഇമാഡ് ഫോർ\u200cകോസ്റ്റ് (mausam.imd.gov.in) പരിശോധിക്കുന്നത് ഏറ്റവും നല്ലതാണ്. മഴയുടെ സ്വഭാവം ദിവസംപ്രതി മാറുന്നതുകൊണ്ടാണ് ഇത് ജാഗ്രതയ്ക്കുള്ള നിർദ്ദേശം. നിങ്ങൾക്കും ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='Planning a backwater trip during the monsoon? Do not rely on guesses; always check the official IMD forecast on mausam.imd.gov.in before you head out. Weather changes daily, so this simple step helps you prepare better. Have you ever checked the forecast before a trip?',
 cap_mg='Monsoon time Alleppey trip cheythuna? Guessing chudado, travel cheyyum munpe IMD forecast (mausam.imd.gov.in) check cheyyum best aano. Weather daily change avunnathukondan, ini step prepare cheyyan help aagum. Ningalkum ini know cheythundo?')

duo('snd020', 'festival_seeker', 'B', 'jetty', 'നെഹ്റു ട്രോഫി കാണണം\nതിയതി മാറിയേക്കാം\nഎങ്ങനെ അറിയും?', [('A', 'wide', 'അജ്മലേ, ഓണം അല്ല, ഓഗസ്റ്റ് രണ്ടാമത്തെ ശനിയാഴ്ചയാണെന്ന് കരുതുക'), ('V', 'V', 'ഫാത്തിമാ, അതിനും മാറ്റം വന്നേക്കാം, പേനമാടത്ത്'), ('A', 'A', 'ഓഫീഷ്യൽ അനൗൺസ് ചെയ്ത തിയതി മാത്രം നോക്കുക'), ('V', 'wide', 'തിയതി മാറിയെങ്കിലും പ്ലാൻ മാറ്റേണ്ട')],
 'തിയതി മാറും\nഅനിവാര്യം അല്ല', topics.CTAS['season'][0], theme='crm',
 cap_ml='നെഹ്റു ട്രോഫി ബോട്ട് റേസ് കാണാൻ പോകുമ്പോൾ, ഓഗസ്റ്റ് രണ്ടാമത്തെ ശനിയാഴ്ച എന്ന് കരുതി ജെട്ടിയിൽ എത്തരുത്. ചില വർഷങ്ങളിൽ തിയതി മാറാറുണ്ട്, അതിനാൽ ഓഫീഷ്യൽ അനൗൺസ്മെന്റ് പരിശോധിക്കുക. നിങ്ങൾക്കും ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='If you are planning to watch the Nehru Trophy Boat Race, do not assume it is always the second Saturday of August. The date can change in some years, so always verify the official announcement before traveling. Did you know the date is not fixed?',
 cap_mg='Nehru Trophy Boat Race kanun polum, August 2nd Saturday aano kuthi jetty-il ethundo. Some years-il date change aagum, athukondan official announcement check cheyyum. Ningalkum ini know cheythundo?')

duo('snd021', 'long_weekend', 'B', 'canal', 'ലോങ് വീക്കൻഡ് യാത്ര\nതിരക്ക് കൂടുമോ\nഎങ്ങനെ ഒഴിവാക്കാം?', [('A', 'wide', 'സുനിലേ, അവധി ദിവസങ്ങളിൽ ജെട്ടി നിറയും'), ('V', 'V', 'പ്രിയേ, എന്താണ് പ്രശ്നം, സമയം മാറുമോ?'), ('A', 'A', 'ബോട്ട് ഓപ്പറേറ്ററോട് അന്ന് മാറ്റം വരുമോ എന്ന് ചോദിക്കുക'), ('V', 'wide', 'വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക')],
 'തിരക്ക് കൂടുമോ\nഎഴുതി ചോദിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ലോങ് വീക്കൻഡ് അല്ലെങ്കിൽ അവധി ദിവസങ്ങളിൽ ആലപ്പുഴയിലേക്ക് പോകുമ്പോൾ, സാധാരണയുള്ളതിലും കൂടുതൽ തിരക്ക് ഉണ്ടാകാം. ആ ദിവസം റൂട്ട് അല്ലെങ്കിൽ സമയം മാറുമോ എന്ന് ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കുക. നിങ്ങൾക്കും ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='Long weekends and holidays in Alappuzha can be busier than usual days. It is wise to ask the boat operator if routes or timings change on that specific day. Have you ever asked about holiday schedules?',
 cap_mg='Long weekend or holiday-il Alleppey-il polum, usual-ilum thirakku kooduthu unda. That day route or time change aagumo boat operator-ode chodikkum. Ningalkum ini know cheythundo?')

duo('snt022', 'monsoon_lover', 'A', 'home', '3 കാര്യം: മഴക്കാല യാത്ര\nമഴ പെയ്യുമോ\nഎങ്ങനെ അറിയും?', [('A', 'wide', 'അരുണേ, മഴക്കാലത്ത് യാത്ര ചെയ്യാൻ തീരുമാനിച്ചോ'), ('V', 'V', 'സ്നേഹേ, എന്താണ് ചെയ്യേണ്ടത്, ഭയപ്പെടരുത്'), ('A', 'A', 'ഇമാഡ് ഫോർ\u200cകോസ്റ്റ്, ഓഫീഷ്യൽ അനൗൺസ്മെന്റ്, ബോട്ട് ഓപ്പറേറ്റർ'), ('V', 'wide', 'ഇവ മൂന്നും നോക്കി തീരുമാനിക്കുക')],
 '3 കാര്യം നോക്കൂ\nയാത്ര സുരക്ഷിതം', topics.CTAS['season'][1], theme='tip',
 cap_ml='മഴക്കാലത്ത് ആലപ്പുഴയിലേക്ക് യാത്ര ചെയ്യാൻ തീരുമാനിച്ചോ? ഇമാഡ് ഫോർ\u200cകോസ്റ്റ്, ഓഫീഷ്യൽ അനൗൺസ്മെന്റ്, ബോട്ട് ഓപ്പറേറ്റർ എന്നിവ മൂന്നും നോക്കി തീരുമാനിക്കുക. ഇത് നിങ്ങളുടെ യാത്ര സുരക്ഷിതമാക്കും. നിങ്ങൾക്കും ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='Planning a monsoon trip to Alappuzha? Check the IMD forecast, official announcements, and the boat operator before you decide. This triple check makes your trip safer. Have you ever done this?',
 cap_mg='Monsoon-il Alleppey-il trip cheyyunna? IMD forecast, official announcement, boat operator enna munnam nokki decide cheyyum. Ini triple check trip safe aagum. Ningalkum ini done cheythundo?')

duo('snd023', 'festival_seeker', 'A', 'veranda', 'ഓണം ദിവസം യാത്ര\nതിരക്ക് കൂടുമോ\nഎങ്ങനെ ഒഴിവാക്കാം?', [('A', 'wide', 'ബാലാ, ഓണം ദിവസം ജെട്ടി നിറയും'), ('V', 'V', 'ശാന്തേ, എന്താണ് പ്രശ്നം, സമയം മാറുമോ?'), ('A', 'A', 'ബോട്ട് ഓപ്പറേറ്ററോട് അന്ന് മാറ്റം വരുമോ എന്ന് ചോദിക്കുക'), ('V', 'wide', 'വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക')],
 'ഓണം ദിവസം\nഎഴുതി ചോദിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം ദിവസം ആലപ്പുഴയിലേക്ക് യാത്ര ചെയ്യാൻ തീരുമാനിച്ചോ? ആ ദിവസം ജെട്ടി നിറയും, അതിനാൽ ബോട്ട് ഓപ്പറേറ്ററോട് സമയം മാറുമോ എന്ന് ചോദിക്കുക. നിങ്ങൾക്കും ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='Planning a trip to Alappuzha on Onam day? The jetty will be crowded, so ask the boat operator if timings change. Have you ever asked about festival schedules?',
 cap_mg='Onam day Alleppey-il trip cheyyunna? That day jetty full aagum, athukondan boat operator-ode time change aagumo chodikkum. Ningalkum ini know cheythundo?')

