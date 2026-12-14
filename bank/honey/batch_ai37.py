# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd181', 'budget_couple', 'A', 'kitchen', 'ഷെയറിങ് ബോട്ടിൽ കേക്കുണ്ടോ? ചോദിച്ചോ?', [('A', 'wide', 'രാജേഷേ, ഞങ്ങൾ ഷെയറിങ് ബോട്ടിലാണ്. കേക്ക് ആരാണ് കരുതുന്നതെന്ന് ചോദിച്ചില്ല.'), ('V', 'V', 'ബിന്ദൂ, അത് ദുർബലത. മറ്റുള്ളവർ ഇരിക്കുമ്പോൾ സർപ്രൈസ് ബോൾട്ട് പോകും.'), ('A', 'A', 'കേക്ക് ഉണ്ടോ, ആര് ഒരുക്കും എന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിക്കൂ.'), ('V', 'wide', 'സ്വകാര്യത വേണമെങ്കിൽ സോളോ ബോട്ട് തന്നെ നോക്കൂ.')],
 'കേക്ക് സ്വപ്നം അല്ല,\nയഥാർത്ഥമാക്കേണ്ടത്.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഷെയറിങ് ബോട്ടിൽ കേക്ക് ഉണ്ടോ എന്ന് ചോദിക്കാൻ മറന്നു. ഇത് സർപ്രൈസ് പ്ലാനിന്റെ ഗുരുതരമായ പിഴവാണ്. ഈ വിഡിയോ നിങ്ങളുടെ സഹയാത്രാക്കാരനോട് അയയ്ക്കൂ.',
 cap_en='Forgot to ask about cake on a sharing boat? That ruins the surprise. Send this to your travel partner.',
 cap_mg='Sharing boat-il cake undo ennodu chodikkaan marnnu. Ith sarpuraize plan-nte guru tharama pillavo. Ith video ninge sahayaathrakaraano ayaykoo.')

