# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd075', 'baby_shower', 'A', 'canal', 'വളകാപ്പ് ചടങ്ങ് ബോട്ടിൽ നടത്താമോ?', [('A', 'wide', 'സുനിലേ, ചടങ്ങിന് ആളുകൾ കൂടി വരുന്നു.'), ('V', 'V', 'പ്രിയേ, അംഗങ്ങളുടെ എണ്ണം പ്രശ്നമാകുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും കൃത്യം പരിധിയുണ്ട്.'), ('V', 'wide', 'വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുക.')],
 'എണ്ണം നോക്കൂ,\nസുരക്ഷിതമായി യാത്ര ചെയ്യൂ.', topics.CTAS['party'][0], theme='crm',
 cap_ml='വളകാപ്പ് ചടങ്ങുകൾക്കായി ബോട്ടിൽ കയറുമ്പോൾ അംഗങ്ങളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ഓരോ ബോട്ടിനും അതിന്റേതായ പരിധികളുണ്ട്. മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Guest limits vary by boat for ceremonies like baby showers. Always check the capacity in advance.',
 cap_mg='Valakkappu chadangalkkayi bottil kayarumbol angangalude ennam valare pradhanamanu. Oro bottinum athindethaya parithikalundu. Munkootti chodichu manassilakkuka.')
