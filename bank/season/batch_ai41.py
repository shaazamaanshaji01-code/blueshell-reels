# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt200', 'summer_holiday', 'B', 'railway', '3 കാര്യം: സീസൺ സമയത്തെ യാത്രാ പ്ലാൻ', [('A', 'wide', 'ദിനേശേ, ആദ്യം തീയതിയും സമയവും തീരുമാനിക്കുക.'), ('V', 'V', 'ഷീബേ, രണ്ടാമത് റൂട്ടും സൗകര്യങ്ങളും ചോദിക്കുക.'), ('A', 'A', 'മൂന്നാമത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ മറക്കരുത്.')],
 'സീസൺ യാത്ര\nസുരക്ഷിതമായി ആസ്വദിക്കൂ', topics.CTAS['season'][1], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three important things to keep in mind when planning a seasonal houseboat trip. Send this to your friend.',
 cap_mg='Season samayathu houseboat yatra cheyyumbol shraddhikkaneda pradhanapetta moonu karyangal. Send this to your friend.')

