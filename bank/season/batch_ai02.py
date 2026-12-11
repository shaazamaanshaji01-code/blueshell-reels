# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd006', 'festival_seeker', 'A', 'canal', 'വള്ളംകളി കാണാൻ പോകുമ്പോൾ\nതീയതി മാറിപ്പോകാറുണ്ടോ?\nകൃത്യമായ വിവരം കിട്ടുമോ?', [('A', 'wide', 'സുനിലേ, കഴിഞ്ഞ വർഷത്തെ തീയതി വെച്ച് പ്ലാൻ ചെയ്തു.'), ('V', 'V', 'പ്രിയേ, എന്നാൽ തീയതി മാറിയിരുന്നോ?'), ('A', 'A', 'ഔദ്യോഗിക അറിയിപ്പ് നോക്കി മാത്രം ഉറപ്പിക്കുക.'), ('V', 'wide', 'വ്യത്യാസങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.')],
 'തീയതി പരിശോധിക്കുക\nകൃത്യമായി ഉറപ്പിക്കുക', topics.CTAS['season'][1], theme='crm',
 cap_ml='വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതികൾ വർഷാവർഷം മാറാൻ സാധ്യതയുണ്ട്. ഔദ്യോഗിക വിവരങ്ങൾ നോക്കി മാത്രം യാത്ര പ്ലാൻ ചെയ്യുക. നിങ്ങൾ വള്ളംകളി കണ്ടിട്ടുണ്ടോ?',
 cap_en='Boat race dates can change every year. Always check the official announcements before planning. Have you witnessed a boat race?',
 cap_mg='Vallamkali kaanan pokumbol theethikal maran sadhyathayundu. ഔദ്യോഗിക vivarangal noki mathram yatra cheyyuka. Ningal vallamkali kandittundo?')
