# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd143', 'newly_married', 'B', 'homestay', 'യാത്രയ്ക്ക് മുൻപ് എന്തൊക്കെ ചോദിക്കണം?', [('A', 'wide', 'ജോമോനേ, ബോട്ടിലെ സൗകര്യങ്ങൾ എന്തൊക്കെയാണ്'), ('V', 'V', 'ടീനേ, എല്ലാ വിവരങ്ങളും അറിയേണ്ടേ'), ('A', 'A', 'റൂട്ടും സമയവും ചോദിച്ചു മനസ്സിലാക്കുക'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതിവാങ്ങുക')],
 'സംശയങ്ങൾ എല്ലാം\nതുടക്കത്തിൽ തന്നെ തീർക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് ബോട്ടിലെ സൗകര്യങ്ങളെക്കുറിച്ച് ചോദിച്ചറിയുക. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.',
 cap_en='Ask about all facilities before the trip and get details in writing on WhatsApp.',
 cap_mg='Yathraykku munpu ellam chodhichu manasilaakkuka.')

duo('hnt144', 'surprise_planner', 'A', 'hotellobby', '3 കാര്യം: ഹണിമൂൺ യാത്രയിൽ ശ്രദ്ധിക്കുക', [('A', 'wide', 'ജെയ്സൺ, റൂട്ട് സമയവും ഭക്ഷണവും അറിയണം'), ('V', 'V', 'നീതൂ, സ്വകാര്യത ഉറപ്പാക്കേണ്ടേ'), ('A', 'A', 'എല്ലാം ഓപ്പറേറ്ററോട് ചോദിക്കുക'), ('V', 'wide', 'വാട്സാപ്പിൽ കൺഫർമേഷൻ വാങ്ങുക')],
 'ശരിയായ വിവരങ്ങൾ\nനേരത്തെ ചോദിച്ചറിയുക', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്ക് മുൻപ് 3 കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക. റൂട്ടും റൂമും സമയവും വളരെ പ്രധാനമാണ്.',
 cap_en='Check 3 things on WhatsApp before your honeymoon trip: route, room, and timings.',
 cap_mg='3 karyam: route, room, timing vachu WhatsApp-il chodhikkuka.')

