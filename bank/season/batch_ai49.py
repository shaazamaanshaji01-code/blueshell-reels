# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd237', 'festival_seeker', 'B', 'canal', 'നെഹ്റു ട്രോഫി വള്ളംകളി എപ്പോഴാണ്?', [('A', 'wide', 'സുനിലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകാൻ നോക്കുന്നു.'), ('V', 'V', 'പ്രിയേ, അത് സാധാരണയായി ആഗസ്റ്റ് മാസത്തിലെ രണ്ടാം ശനിയാഴ്ചയാണ്.'), ('A', 'A', 'തീയതി മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ചില വർഷങ്ങളിൽ തീയതി മാറാൻ ഇടയുണ്ട്.'), ('V', 'V', 'ഔദ്യോഗിക വെബ്സൈറ്റിൽ തീയതി പരിശോധിച്ച് ഉറപ്പാക്കുക.'), ('A', 'wide', 'തീയതി നോക്കിയതിന് ശേഷം പ്ലാൻ ചെയ്യാം.')],
 'തീയതി പരിശോധിച്ചു\nമാത്രം പോകുക', topics.CTAS['season'][1], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതി ശ്രദ്ധിക്കണം. ഔദ്യോഗിക വെബ്സൈറ്റിൽ നോക്കി ഉറപ്പുവരുത്തുക. നിങ്ങൾ വള്ളംകളി കാണാൻ പോകാറുണ്ടോ?',
 cap_en='Pay attention to the date when going to watch the Nehru Trophy boat race. Check and confirm on the official website. Do you go to watch the boat race?',
 cap_mg='Nehru Trophy vallamkali kaanaan pokumbol theeyathi shraddhikkanam. Audhyogika websaetil nokki urappuvaruthuka. Ningal vallamkali kaanaan pokaarundo?')
