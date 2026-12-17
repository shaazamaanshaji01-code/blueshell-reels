# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd278', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകാം', [('A', 'wide', 'അജ്മലേ, ആഗസ്റ്റിൽ നടക്കുന്ന നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകാൻ പ്ലാൻ ചെയ്യുമ്പോഴേ തീയതി ഉറപ്പാണോ?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണയായി ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് മത്സരം നടക്കാറുള്ളത്.'), ('A', 'A', 'എങ്കിലും തീയതി മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ചില വർഷങ്ങളിൽ തീയതികൾ മാറാറുണ്ട്, അതിനാൽ ഔദ്യോഗിക വിവരങ്ങൾ നോക്കണം.'), ('V', 'V', 'കേരള ടൂറിസം പോർട്ടൽ വഴി കൃത്യമായ തീയതി പരിശോധിച്ച് ഉറപ്പുവരുത്തുക.'), ('A', 'wide', 'ശരി, തീയതി ഔദ്യോഗികമായി വന്നതിനു ശേഷം മാത്രം പ്ലാൻ ചെയ്യാം.')],
 'വള്ളംകളി തീയതി\nഎപ്പോഴും പരിശോധിക്കുക.', topics.CTAS['season'][1], theme='faq',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നവർ തീയതിയെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ടത്. ഔദ്യോഗിക വിവരങ്ങൾ എവിടെ നോക്കണമെന്ന് അറിയാം. MONSOON എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Things to know about the date for those going to watch the Nehru Trophy Boat Race. Know where to check official details. Comment MONSOON.',
 cap_mg='Nehru Trophy vallamkali kanan pokunvar theethaiyeppatti arinjirikkanathu. ഔദ്യോഗിക vivarangal evide nokkanamennu ariyam.')
