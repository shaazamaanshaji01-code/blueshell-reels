# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd206', 'girls_trip', 'A', 'balcony', 'പെൺകുട്ടികളുടെ യാത്രയിൽ അറിയേണ്ടത്?', [('A', 'wide', 'വിവേക്, സുരക്ഷിതമായി ഒരു യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'അമ്മൂ, ആവശ്യമായ സൗകര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും പ്രത്യേകതകൾ ചോദിച്ചറിയുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സുരക്ഷിത യാത്രയ്ക്ക്\nവിവരങ്ങൾ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='പെൺകുട്ടികളുടെ സംഘമായി ആലപ്പുഴ ബാക്ക്വാട്ടർ യാത്ര ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട ചില കാര്യങ്ങൾ. ബോട്ടിന്റെ വിവരങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Planning a girls trip to Alleppey backwaters? Know what to ask regarding safety, boat rules, and amenities before confirming.',
 cap_mg='Pennkuttikalude sangamayi Alappuzha backwater trip cheyyumpol arinjirikkaneda sila karyangal. Boat-inte vivarangal kshamyamayi chodichariyuka.')
