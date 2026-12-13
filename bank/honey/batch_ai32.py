# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd164', 'budget_couple', 'A', 'jetty', 'കിടപ്പുമുറി ഫോട്ടോ പോലെ തന്നെയാണോ?', [('A', 'wide', 'അജ്മലേ, ചിത്രങ്ങളിൽ കാണുന്നതുപോലെ മുറികൾ ഉണ്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, പലർക്കും ഈ സംശയമുണ്ട്.'), ('A', 'A', 'പുതിയ വീഡിയോ ചോദിച്ചു നോക്കാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ദൃശ്യങ്ങൾ വാങ്ങി ഉറപ്പിക്കുക.')],
 'മുറിയുടെ വ്യക്തമായ ചിത്രം\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='കണ്ട ഫോട്ടോ പോലെ തന്നെയാണോ മുറി? ഏറ്റവും പുതിയ വീഡിയോ ചോദിച്ചു നോക്കൂ. ഈ വിവരം ആർക്കാണ് ആവശ്യമായിട്ടുള്ളത്?',
 cap_en='Is the bedroom exactly like the photo? Ask for a recent video. Who needs this information?',
 cap_mg='Bedroom photo pole thanne aano? Oru recent video chodikkuka. Ithu arkkanu send cheyyendathu?')
