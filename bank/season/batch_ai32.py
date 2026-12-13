# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd156', 'festival_seeker', 'B', 'ferry', 'നെഹ്റു ട്രോഫി കാണാൻ പോകുമ്പോൾ', [('A', 'wide', 'ടോണീ, വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതി ശ്രദ്ധിക്കണം.'), ('V', 'V', 'മീരേ, ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് സാധാരണ മത്സരം.'), ('A', 'A', 'എന്നാൽ ചിലപ്പോൾ തീയതികൾ മാറാറുണ്ട്.'), ('V', 'wide', 'ഔദ്യോഗിക വെബ്സൈറ്റിൽ തീയതി പരിശോധിക്കുക.')],
 'വള്ളംകളി കാണാൻ പോകും മുൻപ്\nതീയതി കൃത്യമായി നോക്കൂ.', topics.CTAS['season'][1], theme='faq',
 cap_ml='ആലപ്പുഴ നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതി കൃത്യമായി പരിശോധിക്കുക. വള്ളംകളി തീയതികൾ മാറാൻ സാധ്യതയുണ്ട്. ഔദ്യോഗിക വെബ്സൈറ്റിൽ നോക്കുക.',
 cap_en='Going to watch the Nehru Trophy Boat Race in Alleppey? Always check the exact dates as they can change. Plan ahead.',
 cap_mg='Nehru Trophy boat race kanan pokumbol theeyathi keralatourism.org vazhi check cheyyuka. Date maran sadhyathayund.')

