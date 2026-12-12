# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd110', 'online_booker', 'B', 'houseboat', 'യാത്രയ്ക്ക് മുൻപ് വീഡിയോ ചോദിച്ചോ?', [('A', 'wide', 'ബൈജൂ, ഫോട്ടോ മാത്രം കണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ'), ('V', 'V', 'ലക്ഷ്മീ, യഥാർത്ഥ ബോട്ട് തന്നെയാണോ ഇത്?'), ('A', 'A', 'ബോട്ടിലെ പുതിയ വീഡിയോ ചോദിച്ചു നോക്കൂ.'), ('V', 'wide', 'വ്യക്തതയ്ക്കായി വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'ചിത്രങ്ങൾ മാത്രമല്ല\nവീഡിയോയും ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് ഫോട്ടോകൾ മാത്രം പോരാ, റിയൽ വീഡിയോ ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് യാത്ര കൂടുതൽ മികച്ചതാക്കാൻ സഹായിക്കും. സുഹൃത്തുക്കൾക്കായി ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en="Don't rely only on photos before booking. Ask for a recent video of the actual boat. Share this with your travel buddies.",
 cap_mg='Photos mathram kand book cheyyalle. Real video chodhichu manassilakkuka. Ithu yatra kooduthal nannakkan sahajikum. Friends inu share cheyyu.')
