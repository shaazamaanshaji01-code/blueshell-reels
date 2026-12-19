# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld207', 'train_arrival', 'A', 'railway', 'ട്രെയിൻ ലേറ്റ് ആയാൽ\nബോട്ട് യാത്ര മുടങ്ങുമോ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ വൈകി വന്നാൽ ബുക്ക് ചെയ്ത ബോട്ട് കിട്ടാതെ വരുമോ?'), ('V', 'V', 'ഷീബേ, ബോട്ടിന് നിശ്ചിത സമയമുണ്ട്, വൈകിയാൽ ക്രൂയിസിംഗ് സമയം കുറയാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അപ്പോൾ നേരത്തെ എത്താൻ പ്ലാൻ ചെയ്യുന്നതാണോ നല്ലത്?'), ('V', 'wide', 'അതെ, ട്രെയിൻ ഇറങ്ങി ജെട്ടിയിൽ എത്താനുള്ള സമയം കൂടി കണക്കാക്കണം.'), ('V', 'V', 'എത്ര സമയം വരെ ബോട്ട് കാത്തിരിക്കും എന്ന് നേരത്തെ വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ട്രെയിൻ സമയം നോക്കി നേരത്തെ എത്താൻ പ്ലാൻ ചെയ്യാം.')],
 'ട്രെയിൻ സമയം നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ട്രെയിൻ മാർഗ്ഗം ആലപ്പുഴയിൽ എത്തുന്നവർ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. സമയം വൈകിയാൽ എന്ത് സംഭവിക്കും? നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='What happens to your houseboat trip if your train is delayed? Learn how to manage your arrival time in Alleppey. Have you faced this?',
 cap_mg='Train late ayaal houseboat yathra engane manage cheyyam? Arrival time crct aayi plan cheyyanam. Ningalkku ingane sambhavichittundo?')

