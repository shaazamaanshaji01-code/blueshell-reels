# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd209', 'anniversary_couple', 'A', 'homestay', 'ബോട്ടിലെ മുറി ഫോട്ടോ പോലെയാണോ?', [('A', 'wide', 'ജോമോനേ, ബോട്ടിലെ ബെഡ്റൂം ഫോട്ടോയിൽ കാണുന്നതുപോലെ തന്നെയാണോ?'), ('V', 'V', 'ടീനേ, ഓരോ ബോട്ടിന്റെയും മുറികൾ വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'വ്യാജ ചിത്രങ്ങൾ ആകാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ചിലപ്പോൾ പഴയ ചിത്രങ്ങൾ ആയിരിക്കാം ആളുകൾ കാണിക്കുന്നത്.'), ('V', 'V', 'അതുകൊണ്ട് മുറിയുടെ പുതിയ വീഡിയോ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ വീഡിയോ അയച്ചു തരാൻ പറയാം.')],
 'പുതിയ വീഡിയോ\nചോദിച്ചു വാങ്ങുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിലെ മുറികൾ ഫോട്ടോയിൽ കാണുന്നതുപോലെ തന്നെയാണോ? ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are the houseboat bedrooms exactly like the photos? Send this to someone planning a trip.',
 cap_mg='Bedroom photo pole thanne aano? Oru friend-nu ithu send cheyyoo.')
