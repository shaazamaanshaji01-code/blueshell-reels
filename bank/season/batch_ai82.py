# season: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd388', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി തീയതി ഉറപ്പാണോ?', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നു, തീയതി വേണ്ട.'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ ഓഗസ്റ്റ് മാസത്തിലെ രണ്ടാമത്തെ ശനിമാഴ്ച ആണ്.'), ('A', 'A', 'എല്ലാ വർഷവും അതൊക്കെയുണ്ടോ?'), ('V', 'wide', 'ചില വർഷങ്ങളിൽ തീയതി മാറാം, 2025-ൽ ഓഗസ്റ്റ് 30-ന് നടന്നു.'), ('V', 'V', 'ആദ്യം അധികൃതരുടെ അറിയിപ്പ് പരിശോധിക്കുക.'), ('A', 'wide', 'കാലിണ്ടറിൽ സ്റ്റാർ മാർക്ക് ചെയ്യുന്നു.')],
 'തീയതി ഉറപ്പാക്കി\nയാത്രയ്ക്ക് പോകൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ? തീയതി മാറാൻ സാധ്യതയുണ്ട്. നിങ്ങളുടെ യാത്ര തീയതി എപ്പോഴാണ്?',
 cap_en='Planning to watch the Nehru Trophy Boat Race? Dates can change. When is your trip scheduled?',
 cap_mg='Nehru Trophy vallam kali kaanan plan cheyyunna ennodu? Thiyathi maaran saadhyathay undo. Ninge yaara thiyathi eppozhan?')

duo('snd389', 'winter_visitor', 'A', 'hotellobby', 'ഒക്ടോബർ മാർച്ച് യാത്ര സുരക്ഷിതമാണോ?', [('A', 'wide', 'ജെയ്സൺ, ശീതകാലത്ത് യാത്ര പോകാൻ പ്ലാൻ ചെയ്തിരിക്കുന്നു.'), ('V', 'V', 'നീതൂ, ഒക്ടോബർ മുതൽ മാർച്ച് വരെ സന്ദർശകർ കൂടുതലായി ഉണ്ടാകും.'), ('A', 'A', 'തിരക്ക് കൂടുമോ എന്ന് ഭയങ്കുന്നു.'), ('V', 'wide', 'തിരക്കുള്ള സമയങ്ങളിൽ റൂട്ട് അല്ലെങ്കിൽ സമയം മാറാം.'), ('V', 'V', 'യാത്രയ്ക്ക് മുൻപ് വരുന്ന ടൈമിംഗ്സ് ചോദിക്കുക.'), ('A', 'wide', 'വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നു.')],
 'തിരക്കിനിടയിലും\nസുഖമായി യാത്ര ചെയ്യാം', topics.CTAS['season'][0], theme='faq',
 cap_ml='ശീതകാലത്ത് ആലപ്പുഴ സന്ദർശിക്കാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ? തിരക്കുള്ള സമയങ്ങളിൽ ടൈമിംഗ്സ് മാറാം. നിങ്ങൾക്ക് ഏത് മാസമാണ് ഇഷ്ടമാണ്?',
 cap_en='Planning a winter visit to Alleppey? Timings may change during busy seasons. Which month is your favourite?',
 cap_mg='Sithakala Alleppey visit plan cheyyunna ennodu? Thirakulla samayangalil timings maarum. Ninge ekkada maasam ishtamaa?')

duo('snd390', 'summer_holiday', 'B', 'balcony', 'ഈദ് ഹോലിഡേസിൽ യാത്ര പോകണോ?', [('A', 'wide', 'വിവേക്, ഈദ് ഹോലിഡേസിൽ കുടുംബത്തോടൊപ്പം പോകാൻ പ്ലാൻ ചെയ്തിരിക്കുന്നു.'), ('V', 'V', 'അമ്മൂ, ഫെസ്റ്റിവൽ ദിവസങ്ങളിൽ തിരക്ക് കൂടുതലായി ഉണ്ടാകാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'എന്നാൽ ഏത് സമയമാണ് നല്ലത്?'), ('V', 'wide', 'ഫെസ്റ്റിവൽ ദിവസങ്ങളിൽ റൂട്ട് അല്ലെങ്കിൽ സമയം മാറാം.'), ('V', 'V', 'യാത്രയ്ക്ക് മുൻപ് അധികൃതരോട് ചോദിക്കുക.'), ('A', 'wide', 'കൃത്യമായ വിശദാംശങ്ങൾ ചോദിക്കുന്നു.')],
 'പെട്ടെന്നുള്ള\nപ്ലാൻ മാറ്റുന്നത് നല്ലത്', topics.CTAS['season'][0], theme='new',
 cap_ml='ഈദ് ഹോലിഡേസിൽ യാത്ര ചെയ്യാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ? തിരക്ക് കൂടുതലായി ഉണ്ടാകാം. നിങ്ങളുടെ യാത്ര തീയതി എപ്പോഴാണ്?',
 cap_en='Planning a trip during Eid holidays? Crowds may be heavy. When is your trip date?',
 cap_mg='Eid holidays travel plan cheyyunna ennodu? Thirakku kuduthaayi undaakam. Ninge travel thiyathi eppozhan?')
