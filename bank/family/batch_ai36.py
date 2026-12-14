# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd158', 'elders_trip', 'A', 'veranda', 'അമ്മച്ചിക്ക് ഹൗസ്ബോട്ടിൽ\nകയറാൻ എളുപ്പമാണോ?', [('A', 'wide', 'ബാലാ, പ്രായമായവർക്ക് ബോട്ടിനും ജെട്ടിക്കും ഇടയിലുള്ള ഗ്യാപ് കടക്കാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിലും കയറുന്ന രീതി വ്യത്യസ്തമാണ്. ഇത് മുൻകൂട്ടി അന്വേഷിക്കണം.'), ('A', 'A', 'ബോർഡിംഗ് സമയത്ത് സഹായം ഉണ്ടാകുമോ എന്നും ബാത്ത്റൂം സൗകര്യവും ചോദിക്കണോ?'), ('V', 'wide', 'അതെ, കയറാനുള്ള എളുപ്പവും ബാത്ത്റൂം ആക്സസും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.')],
 'പ്രായമായവരുടെ യാത്ര\nനേരത്തെ ചോദിച്ചുറപ്പിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവർക്കൊപ്പം ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് സൗകര്യങ്ങൾ ചോദിച്ചറിയാൻ മറക്കരുത്. മുതിർന്നവർക്ക് കയറാൻ എളുപ്പമാണോ എന്ന് ചോദിക്കാറുണ്ടോ?',
 cap_en='Check boarding facilities in advance when planning a houseboat trip with elders. Do you ask about boarding ease for seniors?',
 cap_mg='Prayamayavarkkoppam houseboat yathra plan cheyyumpol boarding saukaryangal chodikkaan marakkallu. Muthirnavarkku kayaraan eluppamaano ennu chodikkaarundo?')
