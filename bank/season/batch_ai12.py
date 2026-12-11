# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd058', 'festival_seeker', 'A', 'canal', 'വള്ളംകളി തീയതി മാറുമോ?', [('A', 'wide', 'സുനിലേ, ആഗസ്റ്റിലെ നെഹ്റു ട്രോഫി തീയതി പലപ്പോഴും മാറാം.'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും മാറ്റങ്ങൾ ഉണ്ടാകാറുണ്ടോ?'), ('A', 'A', 'ഔദ്യോഗിക തീയതി വെബ്\u200cസൈറ്റിൽ നോക്കി ഉറപ്പുവരുത്തണം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് കൃത്യമായ വിവരം തേടുക.')],
 'തീയതി കൃത്യമായി അറിയുക\nയാത്ര പ്ലാൻ ചെയ്യുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='വള്ളംകളി കാണാൻ പോകുമ്പോൾ തീയതി കൃത്യമാണോ എന്ന് നോക്കണം. ഔദ്യോഗിക വിവരങ്ങൾ മുൻകൂട്ടി പരിശോധിക്കുക. വള്ളംകളി കാണാൻ പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always check the exact race dates before planning your trip. Official websites have the latest updates. Send this reel to a friend who loves boat races.',
 cap_mg='Vallamkali date marumo ennariyamo? Official details check cheyyuka. Vallamkali കാണാൻ പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

duo('snd061', 'festival_seeker', 'B', 'sunset', 'ഓണം ദിവസങ്ങളിൽ തിരക്കാണോ?', [('A', 'wide', 'ലിജോ, ഓണം പോലുള്ള വിശേഷ ദിവസങ്ങളിൽ വലിയ തിരക്ക് ഉണ്ടാകും.'), ('V', 'V', 'രശ്മീ, റൂട്ടുകളും സമയവും അന്ന് മാറിയേക്കാം.'), ('A', 'A', 'വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കുക.'), ('V', 'wide', 'യാത്രകൾ പ്ലാൻ ചെയ്ത് തുടങ്ങുക.')],
 'വിശേഷ ദിവസങ്ങളിലെ യാത്ര\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം സീസണിൽ കായലുകളിൽ വലിയ തിരക്ക് അനുഭവപ്പെടാറുണ്ട്. അന്ന് റൂട്ടുകളും സമയവും മാറിയേക്കാം. ഓണത്തിന് യാത്ര പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Festive days like Onam see huge crowds on backwaters. Routes and timings can change on those days. Send this reel to a friend traveling for Onam.',
 cap_mg='Onam daysil thirakku kooduthal aanu. Routum timingum maarandirikkan chodhikkuka. ഓണത്തിന് യാത്ര പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

