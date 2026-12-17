# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd270', 'festival_seeker', 'A', 'jetty', 'വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതി മാറുമോ?', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകാൻ നോക്കുന്നു.'), ('V', 'V', 'ഫാത്തിമാ, ആഗസ്റ്റ് മാസം രണ്ടാം ശനിയാഴ്ചയാണ് സാധാരണ മത്സരം നടക്കുന്നത്.'), ('A', 'A', 'തീയതികളിൽ മാറ്റം വരാറുണ്ടോ?'), ('V', 'wide', 'ചില വർഷങ്ങളിൽ തീയതികൾ മാറാറുണ്ട്.'), ('V', 'V', 'ഔദ്യോഗിക വെബ്\u200cസൈറ്റിൽ തീയതി പരിശോധിച്ച് ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'ഞാൻ പോകുന്നതിനു മുൻപ് തീയതി ശരിയാണോ എന്ന് നോക്കാം.')],
 'വള്ളംകളി തീയതി\nഉറപ്പുവരുത്തുക', topics.CTAS['season'][0], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതി കൃത്യമായി പരിശോധിക്കണം. ഔദ്യോഗിക വിവരങ്ങൾ നോക്കുക.',
 cap_en='Check the exact dates before planning a boat race trip to Alleppey.',
 cap_mg='Vallamkali kaanan pokumbol theeyathi sariyano ennu nokki manassilakkuka.')

duo('snd272', 'winter_visitor', 'A', 'home', 'ഒക്ടോബർ മുതൽ മാർച്ച് വരെ നല്ല സമയമാണോ?', [('A', 'wide', 'അരുണേ, ഈ സമയത്ത് ആലപ്പുഴ യാത്ര പോകാൻ നല്ലതാണോ?'), ('V', 'V', 'സ്നേഹേ, തണുപ്പുകാലമായതിനാൽ സഞ്ചാരികൾ കൂടുതലായി എത്തുന്ന സമയമാണിത്.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് ഈ സമയം തിരക്കേറുന്നത്?'), ('V', 'wide', 'കാലാവസ്ഥ അനുകൂലമായതിനാൽ പലരും ഈ മാസങ്ങൾ തിരഞ്ഞെടുക്കുന്നു.'), ('V', 'V', 'ആയതിനാൽ താമസവും ബോട്ടുകളും നേരത്തെ ബുക്ക് ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ കാര്യങ്ങൾ നോക്കാം.')],
 'തണുപ്പുകാല യാത്ര\nനേരത്തെ പ്ലാൻ ചെയ്യുക', topics.CTAS['season'][0], theme='new',
 cap_ml='ഒക്ടോബർ മുതൽ മാർച്ച് വരെയുള്ള മാസങ്ങളിൽ ആലപ്പുഴയിൽ നല്ല തിരക്ക് അനുഭവപ്പെടാറുണ്ട്. മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക.',
 cap_en='October to March is a peak season in Alleppey. Plan your bookings in advance.',
 cap_mg='October muthal march vare ullu samayam Alleppey-kku nalla season aanu.')
