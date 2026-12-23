# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd423', 'elders_trip', 'A', 'jetty', 'അമ്മച്ചിക്ക് ബോട്ടിലേക്ക്\nകയറാൻ ബുദ്ധിമുട്ട് ഉണ്ടാകുമോ?', [('A', 'wide', 'അജ്മലേ, പ്രായമായവരെ കൂട്ടി വരുമ്പോൾ ബോട്ടിലേക്ക് കയറാൻ പ്രയാസമാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള അകലം നോക്കി കയറാൻ സഹായം ചോദിക്കാവുന്നതാണ്.'), ('A', 'A', 'അവർക്ക് നടക്കാൻ പടികൾ ഉണ്ടാവുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും ബോർഡിംഗ് രീതികൾ വ്യത്യസ്തമായിരിക്കും, അത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'മുതിർന്നവർക്ക് നടക്കാൻ എളുപ്പമുള്ള സൗകര്യമുണ്ടോ എന്ന് മുൻകൂട്ടി എഴുതി വാങ്ങുക.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, എന്നാൽ അങ്ങനെ തന്നെ ചോദിക്കാം.')],
 'ബോർഡിംഗ് സൗകര്യം\nനേരത്തെ ചോദിക്കുക', topics.CTAS['family'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ബോട്ട് ഹൗസ് യാത്രയിൽ മുതിർന്നവർക്ക് കയറാൻ എളുപ്പമാണോ എന്ന് ഉറപ്പാക്കണം. ബോർഡിംഗ് സൗകര്യങ്ങളെ കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചറിയൂ. യാത്ര സുഖകരമാകട്ടെ.',
 cap_en='Ensure easy boarding for elders on your Alleppey boat house trip. Ask about the boarding facilities in advance. Have a comfortable journey.',
 cap_mg='Alleppey boat house yathrayil muthirnnvarkku kayaran eluppamano ennu urappakkanam. Boarding saukaryangal chodhikku. Yathra sugahakaramakatte?')
