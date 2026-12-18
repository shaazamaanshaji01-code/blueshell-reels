# season: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd299', 'festival_seeker', 'B', 'jetty', 'നെഹ്റു ട്രോഫി കാണാൻ ഇടം കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ ആലപ്പുഴയിൽ പോകും. സ്ഥലം കിട്ടില്ലേ എന്ന് പേടി കാണുന്നുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, വെർഷൻ സമയത്ത് ജെട്ടിയിൽ സാമൂഹികമായി തിരക്ക് കൂടുമോ എന്ന് ഉറപ്പില്ല. പക്ഷേ മുന്നേ പ്ലാൻ ചെയ്താൽ നല്ലത്.'), ('A', 'A', 'എങ്ങനെ മുന്നേ പ്ലാൻ ചെയ്യാം?'), ('V', 'wide', 'വള്ളംകളി ദിവസം റൂട്ട് അല്ലെങ്കിൽ സമയം മാറാനുള്ള സാധ്യത ഉണ്ട്. അത് എഴുതി വാങ്ങണം.'), ('V', 'V', 'വെർഷൻ ദിവസം ബോട്ട് മോട്ടോർ തടയാൻ സാധ്യതയുണ്ട്. അതിനാൽ കാലം എടുക്കാനും, ഇടം വിടാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'സത്യം, എന്റെ ബ്രദർ ഖത്തർ-ൽ നിന്ന് വരുന്നു. ഇത് അയയ്ക്കണം.')],
 'സഹോദരന് അയയ്ക്കൂ \nവള്ളംകളി കാണാൻ', topics.CTAS['season'][0], theme='faq',
 cap_ml='നെഹ്റു ട്രോഫി കാണാൻ പോകുമ്പോൾ ജെട്ടിയിൽ തിരക്ക് കൂടുമോ? ഉറപ്പില്ല. പക്ഷേ റൂട്ട്, സമയം മാറാനുള്ള സാധ്യത എഴുതി വാങ്ങിയാൽ മതി. നിങ്ങളുടെ സഹോദരന് ഇത് കിട്ടും മനോഹാരമാകും.',
 cap_en='Will the jetty be crowded for Nehru Trophy? Not sure. But get the route and time changes in writing. Send this to your brother who loves boat races.',
 cap_mg='Nehru Trophy kaananukkundha jetty-ileekku tirku kudumo? Urappilla. Pakshe route, samayam maraana saadhyatha yazhi vangiyaal mathi. Ningarude sahodarane eeth kittum manosharam.')

duo('snd301', 'long_weekend', 'A', 'ferry', 'ലോങ് വീക്കൻഡിൽ ഹൗസ്ബോട്ട് ബുക്കിംഗ്?', [('A', 'wide', 'ടോണീ, ലോങ് വീക്കൻഡിൽ ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യാൻ പ്ലാൻ ചെയ്യുന്നു. എന്താണ് പ്രധാന കാര്യം?'), ('V', 'V', 'മീരേ, ലോങ് വീക്കൻഡിൽ തിരക്ക് കൂടുമോ എന്ന് ഉറപ്പില്ല. പക്ഷേ മുന്നേ ബുക്ക് ചെയ്യാം.'), ('A', 'A', 'ബുക്കിംഗ് ചെയ്യുമ്പോൾ എന്ത് ചോദിക്കണം?'), ('V', 'wide', 'ചെക്കിൻ ടൈം, ചെക്കഔട്ട് ടൈം, എസി സമയം എന്നിവ ചോദിക്കുക. അത് എഴുത്തിൽ വാങ്ങുക.'), ('V', 'V', 'ലോങ് വീക്കൻഡിൽ റൂട്ട് മാറാൻ സാധ്യതയുണ്ട്. അതിനാൽ മുന്നേ ചോദിക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'അതെ, എന്റെ കോളേജ് ഫ്രണ്ട് ഇപ്പോൾ ട്രാവൽ പ്ലാൻ ചെയ്യുന്നു. ഇത് അയയ്ക്കണം.')],
 'ഫ്രണ്ട് അയയ്ക്കൂ \nലോങ് വീക്കൻഡ്', topics.CTAS['season'][0], theme='faq',
 cap_ml='ലോങ് വീക്കൻഡിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് തിരക്ക് കൂടുമോ? ഉറപ്പില്ല. മുന്നേ ബുക്ക് ചെയ്യാം. ചെക്കിൻ ടൈം, എസി സമയം എന്നിവ എഴുതി വാങ്ങുക. നിങ്ങളുടെ കോളേജ് ഫ്രണ്ടിന് ഇത് അയയ്ക്കൂ.',
 cap_en='Will long weekends be crowded in Alleppey houseboats? Not sure. Book early. Get check-in time, AC hours in writing. Send this to your college friend planning a long weekend.',
 cap_mg='Long weekendil Alleppey houseboat yaathreye thirku kudumo? Urappilla. Munne book cheyyam. Check-in time, AC hours enna yazhi yanggam. Ningu rude college friend ne eeth ayakkum.')

