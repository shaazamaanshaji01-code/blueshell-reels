# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd248', 'anniversary_couple', 'B', 'homestay', 'ബേസ്\u200cമെൻറ് ഫോട്ടോ പോലെ തന്നെയാണോ മുറി?', [('A', 'wide', 'ജോമോനേ, ഫോട്ടോയിൽ കണ്ട മുറി തന്നെയാണോ അകത്ത് കിട്ടുക?'), ('V', 'V', 'ടീനേ, ബോട്ടിലെ മുറികൾ ഫോട്ടോ പോലെ ആകണമെന്നില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഉറപ്പുവരുത്തുക?'), ('V', 'wide', 'പുതിയ വീഡിയോ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('V', 'V', 'ഓരോ ബോട്ടിന്റെയും മുറികൾ വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'ഞാൻ പുതിയ വീഡിയോ അയച്ചു തരാൻ പറയാം.')],
 'ഫോട്ടോ മാത്രമല്ല\nവീഡിയോ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിലെ മുറി ഫോട്ടോയിൽ കാണുന്നത് പോലെ തന്നെയാണോ? സംശയങ്ങൾ തീർക്കാൻ ഈ വീഡിയോ പങ്കിടൂ.',
 cap_en='Is the boat room exactly like the photo? Check recent videos before booking. Share this tip.',
 cap_mg='Bottil muri photoyil kaanunathu pole thanneyano? Samshayangal theerkkan ee video pangidoo.')
