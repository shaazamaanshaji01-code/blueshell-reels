# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd383', 'newly_married', 'B', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ രാത്രി ബോട്ട് ഓടുമോ?', [('A', 'wide', 'ബൈജൂ, രാത്രി മുഴുവൻ ഹണിമൂൺ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യാറുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ല, വൈകുന്നേരമായാൽ ബോട്ട് ഒരു സ്ഥലത്ത് നിർത്തിയിടും.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് വീണ്ടും യാത്ര തുടങ്ങുക?'), ('V', 'wide', 'രാവിലെ സൂര്യനുദിച്ച ശേഷമേ ബോട്ട് വീണ്ടും അനങ്ങുകയുള്ളൂ.'), ('V', 'V', 'രാത്രി സമയത്ത് കായലിൽ ബോട്ട് ഓടിക്കാൻ അനുവാദമില്ല.'), ('A', 'wide', 'ഈ വിവരം നേരത്തെ അറിയാൻ കഴിഞ്ഞത് നന്നായി.')],
 'രാത്രിയിൽ ബോട്ട്\nസ്ഥലത്ത് നിർത്തിയിടും', topics.CTAS['honey'][0], theme='faq',
 cap_ml='രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യാൻ പറ്റുമോ? ഇല്ല, രാത്രിയിൽ ബോട്ട് കായലോരത്ത് നിർത്തിയിടും. രാവിലെ മാത്രമാണ് യാത്ര തുടരുക.',
 cap_en='Does the houseboat cruise all night? No, boats are anchored by evening and resume the journey only in the morning.',
 cap_mg='Raathri houseboat odumo? Illa, night anchu mani kazhinjal boat nirthi idum.')
