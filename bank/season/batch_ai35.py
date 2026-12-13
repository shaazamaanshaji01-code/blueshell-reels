# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd169', 'monsoon_lover', 'A', 'hotellobby', 'ജൂൺ സെപ്റ്റംബർ മാസങ്ങളിൽ യാത്ര പോകാമോ?', [('A', 'wide', 'ജെയ്സൺ, ഈ മാസങ്ങളിൽ മഴ ഉണ്ടാകാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'നീതൂ, യാത്രയ്ക്ക് മുൻപ് എവിടെയാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'കാലാവസ്ഥാ മുന്നറിയിപ്പ് കൃത്യമായി പരിശോധിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി മാത്രം യാത്രകൾ പ്ലാൻ ചെയ്യൂ.')],
 'മഴക്കാല യാത്ര\nസുരക്ഷിതമാക്കൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='ജൂൺ മുതൽ സെപ്റ്റംബർ വരെയുള്ള മാസങ്ങളിൽ ആലപ്പുഴ യാത്ര പോകുമ്പോൾ കാലാവസ്ഥ നോക്കുക. മഴക്കാല യാത്ര ഇഷ്ടപ്പെടുന്ന കൂട്ടുകാർക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Check the weather when planning Alleppey trips between June and September. Send this reel to friends who love monsoon travel.',
 cap_mg='June muthal September vare ulla masangalil Alleppey trip pokumbol climate nokkuka. Send this reel to friends who love monsoon travel.')

