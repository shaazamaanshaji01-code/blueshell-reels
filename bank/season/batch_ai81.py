# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd385', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി വള്ളംകളി കാണണോ?\nതീയതി മാറിയേക്കാം, ശ്രദ്ധിക്കുക!', [('A', 'wide', 'അജ്മലേ, ഈ വർഷത്തെ നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ ആലപ്പുഴ വരണം എന്നുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ ഓഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് വള്ളംകളി നടക്കാറുള്ളത്.'), ('A', 'A', 'അപ്പോൾ ആ തീയതി ഉറപ്പിച്ചു യാത്ര പ്ലാൻ ചെയ്യാമല്ലോ?'), ('V', 'wide', 'തീയതികളിൽ മാറ്റം വരാം. ഔദ്യോഗിക സൈറ്റിൽ ഉറപ്പുവരുത്തിയ ശേഷം മാത്രം പ്ലാൻ ചെയ്യുക.'), ('V', 'V', 'നൂറടിയിൽ കൂടുതൽ നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ പുുന്നമട കായലിൽ അന്ന് കാണാം.'), ('A', 'wide', 'എന്നാൽ ആദ്യം വെബ്സൈറ്റ് നോക്കി തീയതി ഉറപ്പിക്കാം.')],
 'തീയതി ഉറപ്പാക്കൂ\nവള്ളംകളി ആസ്വദിക്കൂ', topics.CTAS['season'][1], theme='new',
 cap_ml='ആലപ്പുഴ നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പ്ലാൻ ഉണ്ടോ? തീയതികൾ മാറാൻ സാധ്യതയുള്ളതിനാൽ വെബ്സൈറ്റ് പരിശോധിച്ച് ഉറപ്പുവരുത്തുക. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Planning to watch the Nehru Trophy Boat Race in Alleppey? Dates can change, so verify before booking. Have you seen a snake boat race before?',
 cap_mg='Alleppey Nehru Trophy vallamkali kaanan plan undo? Dates maaran sadhyatha ullathinal website check cheyyuka. Ee vivaram share cheyyoo.')

duo('snd386', 'monsoon_lover', 'B', 'canal', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര\nസാധ്യമാണോ? ഇക്കാര്യം അറിഞ്ഞിരിക്കണം', [('A', 'wide', 'സുനിലേ, മഴയുള്ളപ്പോൾ ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് സർവീസ് ഉണ്ടാകുമോ?'), ('V', 'V', 'പ്രിയേ, മഴക്കാലത്തും ഹൗസ്ബോട്ടുകൾ ഓടും, പക്ഷേ കാലാവസ്ഥ നോക്കി വേണം പോകാൻ.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് മഴ പെയ്യുമോ എന്ന് എങ്ങനെ അറിയാൻ പറ്റും?'), ('V', 'wide', 'ഐഎംഡി വെബ്സൈറ്റിൽ നോക്കിയാൽ കൃത്യമായ കാലാവസ്ഥാ പ്രവചനം ലഭിക്കും.'), ('V', 'V', 'കനത്ത മഴയും കാറ്റും ഉണ്ടെങ്കിൽ സുരക്ഷ മുൻനിർത്തി നിയന്ത്രണങ്ങൾ വന്നേക്കാം.'), ('A', 'wide', 'എന്നാൽ കാലാവസ്ഥ നോക്കി മാത്രം ഇനി യാത്ര പ്ലാൻ ചെയ്യാം.')],
 'കാലാവസ്ഥ നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='crm',
 cap_ml='മഴക്കാലത്തെ ഹൗസ്ബോട്ട് യാത്ര മനോഹരമാണ്, പക്ഷേ കാലാവസ്ഥ അറിഞ്ഞു വേണം പോകാൻ. ഐഎംഡി റിപ്പോർട്ട് നോക്കാറുണ്ടോ? കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Houseboat trips in monsoon are beautiful, but always check the weather forecast first. Do you prefer rain or sunshine for boat trips?',
 cap_mg='Mazhakkalathe houseboat yathra manoharamanu, pakshe weather arinju venam pokaan. IMD report nokkarundo? Kooduthal ariyan comment cheyyoo.')
