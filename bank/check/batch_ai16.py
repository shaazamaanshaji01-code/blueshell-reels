# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd066', 'first_booking', 'A', 'houseboat', 'ഫോട്ടോ കണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ\nഅബദ്ധം പറ്റാറുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, പലപ്പോഴും ഫോട്ടോയിലെ ബോട്ട് ആയിരിക്കില്ല നേരിട്ട് കിട്ടുക.'), ('V', 'V', 'ലക്ഷ്മീ, അപ്പോൾ പിന്നെ എന്ത് ചെയ്യണം?'), ('A', 'A', 'യഥാർത്ഥ ബോട്ടിന്റെ പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'വ്യക്തത ഉറപ്പാക്കാൻ വാട്സാപ്പ് ചാറ്റ് ഉപയോഗിക്കൂ.')],
 'കണ്ട് ഉറപ്പാക്കൂ\nചാറ്റിൽ ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഫോട്ടോ മാത്രം കണ്ട് ബോട്ട് ബുക്ക് ചെയ്യരുത്. പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Do not book a boat seeing photos alone. Always ask for a recent video. Did you find this helpful?',
 cap_mg='Photo mathram kand boat book cheyyaruth. Puthiya video chodichu vanguka. Ivide nokku.')
