# season: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt183', 'long_weekend', 'B', 'home', '3 കാര്യം: സീസൺ യാത്രയ്ക്ക് മുൻപ്', [('A', 'wide', 'അരുണേ, തിരക്കുള്ള സീസണിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് നോക്കുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ഏതൊക്കെ പ്രധാന കാര്യങ്ങളാണ് നമ്മൾ ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കേണ്ടത്?'), ('A', 'A', 'റൂട്ട്, എസി പ്രവർത്തിക്കുന്ന സമയം, ഭക്ഷണം എന്നിവ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കിയാൽ യാത്ര സന്തോഷകരമാക്കാം.')],
 'കൃത്യമായ വിവരങ്ങൾ\nയാത്ര സന്തോഷകരമാക്കും', topics.CTAS['season'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഈ 3 കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. സമയവും റൂട്ടും വ്യക്തമായി മനസ്സിലാക്കുക. ബോട്ട് ഹൗസ് കാര്യങ്ങൾ ചോദിച്ചറിയാറുണ്ടോ?',
 cap_en='Three key things to ask before booking your Alleppey houseboat stay. Get timing, route, and menu details in writing on WhatsApp. Do you clarify details before cruise day?',
 cap_mg='3 important things to ask before your Alleppey boat house trip. Confirm menu, route and AC schedule via message. Have you checked your houseboat options yet?')

