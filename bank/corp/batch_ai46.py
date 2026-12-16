# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd194', 'award_trip', 'B', 'sunset', 'അവാർഡ് വിന്നേഴ്സിന് വേണ്ടി\nബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ', [('A', 'wide', 'ലിജോ, കമ്പനിയിലെ മികച്ച പെർഫോമൻസ് ഉള്ളവർക്കായി ഹൗസ് ബോട്ട് ബുക്ക് ചെയ്യുകയാണ്.'), ('V', 'V', 'രശ്മീ, അവർക്ക് പ്രൈവസി കിട്ടുന്ന രീതിയിലുള്ള ബെഡ്റൂം സൗകര്യങ്ങൾ ചോദിക്കണം.'), ('A', 'A', 'ബെഡ്റൂം എണ്ണം മാത്രം നോക്കിയാൽ പോരെ?'), ('V', 'wide', 'പോരാ, ഓരോ റൂമിലും എത്ര പേർക്ക് നിൽക്കാം എന്നത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ക്രൂയിസിംഗ് സമയം അവർക്ക് എൻജോയ് ചെയ്യാൻ പറ്റുന്ന രീതിയിൽ പ്ലാൻ ചെയ്യണം.'), ('A', 'wide', 'ബെഡ്റൂം ലിമിറ്റും സമയവും ഞാൻ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ബെഡ്റൂം സൗകര്യങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='അവാർഡ് വിന്നേഴ്സിനായി ആലപ്പുഴയിൽ ഒരു യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ബെഡ്റൂം സൗകര്യങ്ങളും അതിഥികളുടെ എണ്ണവും മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പാക്കണം. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Planning a reward trip for your top performers in Alleppey? Always confirm bedroom capacity and guest limits in writing before booking. Any questions?',
 cap_mg='Award winnersinu vendi Alleppeyil oru yathra plan cheyyukayaano? Bedroom saukaryangalum guest limitum munkootti chodikkanam. Doubts chodikkoo.')
