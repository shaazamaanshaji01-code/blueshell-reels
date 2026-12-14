# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd159', 'first_booking', 'A', 'houseboat', 'യാത്രയിൽ എന്തൊക്കെ ഉൾപ്പെടുന്നു?', [('A', 'wide', 'ബൈജൂ, ആദ്യമായിട്ടാണോ ബോട്ട് ബുക്ക് ചെയ്യുന്നത്?'), ('V', 'V', 'ലക്ഷ്മീ, ഭക്ഷണവും എസിയും ഒക്കെ ഉണ്ടോ?'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'വ്യക്തതയോടെ മാത്രം പണം നൽകുക.')],
 'എല്ലാം ചോദിക്കുക\nസമാധാനത്തോടെ യാത്ര ചെയ്യുക', topics.CTAS['check'][0], theme='new',
 cap_ml='ആദ്യമായി ബുക്ക് ചെയ്യുമ്പോൾ ഭക്ഷണവും സമയവും ഉൾപ്പെടെയുള്ള കാര്യങ്ങൾ എഴുതി വാങ്ങുക.',
 cap_en='Know what is included in your trip before making any payments.',
 cap_mg='Boat book cheyyum munpu enthellam ulppedunnu ennu ezhuthi vangunna nallathanu.')
