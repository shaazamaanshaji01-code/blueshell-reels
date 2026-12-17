# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd225', 'award_trip', 'B', 'houseboat', 'അവാർഡ് യാത്രയിൽ സെഷനുകൾ ഉണ്ടോ?', [('A', 'wide', 'ബൈജൂ, അവാർഡ് യാത്രയിൽ മീറ്റിംഗ് സെഷനുകൾ ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, അത് നിങ്ങളുടെ പ്ലാൻ അനുസരിച്ച് മുൻകൂട്ടി പറയണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും ഇതിനുള്ള സൗകര്യം ഉണ്ടോ?'), ('V', 'wide', 'ഇല്ല, ബോട്ടുകൾക്ക് അനുസരിച്ച് സൗകര്യങ്ങൾ മാറും.'), ('V', 'V', 'ആഹാര മെനുവും മറ്റ് ആവശ്യങ്ങളും കൃത്യമായി ചോദിച്ചറിയുക.'), ('A', 'wide', 'ഞാൻ ഇക്കാര്യം വിശദമായി സംസാരിച്ചുറപ്പിക്കാം.')],
 'സെഷൻ വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് യാത്രകളിൽ മീറ്റിംഗ് സെഷനുകൾ ഉണ്ടെങ്കിൽ അത് മുൻകൂട്ടി ചോദിച്ചറിയുക. ബോട്ടുകളുടെ സൗകര്യങ്ങൾ വ്യത്യസ്തമായിരിക്കും.',
 cap_en='Planning a meeting session on an award trip? Check facilities and confirm in advance.',
 cap_mg='Award trip-il meeting sessions undengil munpe chodichu manasilaakkuka.')
