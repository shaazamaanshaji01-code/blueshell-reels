# route: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd141', 'first_timer_route', 'B', 'balcony', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട് റൂട്ട് മാറുമോ?', [('A', 'wide', 'വിവേക്, മഴ പെയ്യുമ്പോൾ സാധാരണ പോകുന്ന വഴിയിൽ മാറ്റം വരുമോ?'), ('V', 'V', 'അമ്മൂ, അതെ, കാറ്റും കായലിലെ വെള്ളവും അനുസരിച്ച് വഴി മാറ്റാറുണ്ട്.'), ('A', 'A', 'സുരക്ഷയ്ക്കാണ് എപ്പോഴും മുൻഗണന നൽകുന്നത്.'), ('V', 'wide', 'യാത്ര തുടങ്ങുന്നതിന് മുൻപ് അന്നത്തെ റൂട്ട് ചോദിക്കുക.')],
 'സുരക്ഷിതമായ യാത്രയ്ക്കായി\nവഴി മാറ്റങ്ങൾ മനസ്സിലാക്കൂ.', topics.CTAS['route'][0], theme='crm',
 cap_ml='മഴക്കാലത്ത് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രകളിൽ കാലാവസ്ഥ അനുസരിച്ച് റൂട്ടുകൾ മാറ്റാറുണ്ട്. കാറ്റും വെള്ളത്തിന്റെ ഒഴുക്കും നോക്കിയാണ് യാത്ര. മഴയുള്ളപ്പോൾ യാത്ര ചെയ്യാറുണ്ടോ?',
 cap_en='During monsoon, Alleppey houseboat routes might be modified for safety based on wind and water levels. Always safety first. Are you planning a monsoon cruise?',
 cap_mg='Mazhakkalathu Alappuzha houseboat route maaraam. Suraksha nokkiyaane boat sodhikkkunnathu. Mazhayathu yathra cheythittundo?')
