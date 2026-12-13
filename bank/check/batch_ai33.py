# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd138', 'far_away_booker', 'A', 'home', 'അഡ്വാൻസ് നൽകിയാൽ റിസീറ്റ് ചോദിക്കാമോ?', [('A', 'wide', 'അരുണേ, പണം കൈമാറുമ്പോൾ രേഖകൾ ആവശ്യമാണ്'), ('V', 'V', 'സ്നേഹേ, എങ്ങനെ, ആർക്ക് നൽകിയെന്ന് വ്യക്തമാകണം'), ('A', 'A', 'കൃത്യമായ രസീത് വാങ്ങി സൂക്ഷിക്കുക'), ('V', 'wide', 'സുരക്ഷിതമായ ബുക്കിംഗിന് ഇത് അത്യാവശ്യം')],
 'ഇടപാടുകൾക്ക് എപ്പോഴും\nരസീത് സൂക്ഷിക്കുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='അഡ്വാൻസ് തുക കൈമാറുമ്പോൾ കൃത്യമായ രസീത് ചോദിച്ചു വാങ്ങാൻ ഒരിക്കലും മറക്കരുത്.',
 cap_en='Always ask for and keep a proper receipt when you make an advance payment.',
 cap_mg='Advance thuka kaimarumpol krithyamanu raseethu chodichu vaangan orikkalum marakkaruthu.')
