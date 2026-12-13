# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd139', 'first_booking', 'A', 'houseboat', 'ഫോട്ടോ പോലെ തന്നെ ആണോ ബോട്ട്?', [('A', 'wide', 'ബൈജൂ, ഫോട്ടോയിൽ കാണുന്ന ബോട്ട് അല്ലെങ്കിലോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് പലർക്കും പറ്റുന്ന അബദ്ധമാണ്.'), ('A', 'A', 'യഥാർത്ഥ ബോട്ടിന്റെ പുതിയ വീഡിയോ ചോദിക്കൂ.'), ('V', 'wide', 'ഫോട്ടോ മാത്രം പൂർണ്ണമായി വിശ്വസിക്കരുത്.')],
 'യഥാർത്ഥ വീഡിയോ ചോദിക്കുക,\nസന്തോഷത്തോടെ യാത്ര ചെയ്യുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='ബോട്ട് ഹൗസ് ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോ മാത്രം കണ്ടു വിശ്വസിക്കരുത്. പുതിയ വീഡിയോ ചോദിച്ചു ഉറപ്പുവരുത്തുക. സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't just rely on photos when booking a houseboat. Always ask for a recent video of the actual boat. Share this with your travel partners.",
 cap_mg='Houseboat book cheyyumbol photo mathram kandu viswasikkaruthu. Puthiya video chodichu ഉറപ്പുവരുത്തുക. Friends-nu ithu ayachu kodukkoo.')
