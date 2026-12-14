# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt204', 'summer_holiday', 'B', 'sunset', '3 കാര്യം: ഒക്ടോബർ മുതൽ മാർച്ച് സീസൺ', [('A', 'wide', 'ലിജോ, ഏതു സമയമാണ് യാത്രക്ക് നല്ലത്?'), ('V', 'V', 'രശ്മീ, എങ്ങനെ പ്ലാൻ ചെയ്യണം?'), ('A', 'A', 'ചോദ്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'റൂട്ട് സമയം ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'കൃത്യമായ ചോദ്യങ്ങൾ ചോദിക്കുക\nവിവരങ്ങൾ ഉറപ്പാക്കുക', topics.CTAS['season'][0], theme='tip',
 cap_ml='മികച്ച സീസൺ യാത്രയ്ക്കുള്ള ടിപ്സ്. ഇത് നിങ്ങളുടെ യാത്ര കൂട്ടാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Tips for a great season trip. Send this to your travel partner.',
 cap_mg='Mikacha season yathraykkulla tips. Ithu ningalude yatra koottalikku ayachu kodukkoo.')
