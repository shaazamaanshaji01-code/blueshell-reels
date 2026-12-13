# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd111', 'budget_visitor', 'B', 'houseboat', 'ഷിക്കാര യാത്ര എന്തിനാണ് ചെയ്യുന്നത്?', [('A', 'wide', 'ബൈജൂ, വലിയ ബോട്ടുകൾക്ക് കയറാൻ പറ്റില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, ചെറിയ കനാലുകളിലൂടെ പോകാനോ?'), ('A', 'A', 'അതിന് ഇത്തരം ബോട്ടുകൾ വേണം.'), ('V', 'wide', 'റൂട്ടുകൾ കൃത്യമായി ചോദിക്കുക.')],
 'ചെറിയ കനാലുകൾ കാണാൻ\nറൂട്ട് ചോദിക്കുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='വലിയ ബോട്ടുകൾക്ക് പ്രവേശിക്കാൻ കഴിയാത്ത ചെറിയ കനാലുകൾ കാണാനാണ് ഇത്തരം ബോട്ടുകൾ ഉപയോഗിക്കുന്നത്. റൂട്ടുകളെക്കുറിച്ചുള്ള വിവരങ്ങൾ കൃത്യമായി ചോദിച്ചറിയുക. അടുത്ത യാത്രയ്ക്ക് ഇത് സഹായകരമാകുമോ?',
 cap_en='These boats are used to see small canals where large boats cannot enter. Ask clearly about the routes. Will this be helpful for your next trip?',
 cap_mg='Valiya botukalkkuprevesikkan kazhiyatha cheriya kanalukal kanananu itham botukalupayogikkunathu. Rutukalekkuriçchulla vivarangal kruthyamayi chodichariyu. Aduthayathrakku ithusahayakaramakumo?')

duo('skd114', 'two_hours_only', 'B', 'canal', 'രണ്ട് മണിക്കൂർ സമയം മാത്രമാണോ ഉള്ളത്?', [('A', 'wide', 'സുനിലേ, ചെറിയ യാത്രകൾക്ക് ഇത് മതി.'), ('V', 'V', 'പ്രിയേ, സമയം എങ്ങനെ ഉപയോഗിക്കും?'), ('A', 'A', 'റൂട്ടുകൾ ചോദിച്ചറിയുക.'), ('V', 'wide', 'കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'കുറഞ്ഞ സമയം കൊണ്ട്\nനല്ല യാത്ര ചെയ്യാം', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='കായലിൽ രണ്ട് മണിക്കൂർ സമയം മാത്രമാണുള്ളതെങ്കിൽ ചെറിയ യാത്രകൾ തിരഞ്ഞെടുക്കാം. റൂട്ടുകളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുക. ഈ യാത്ര ആർക്കാണ് ആവശ്യമായി വരുന്നത്?',
 cap_en='If you have only two hours in the backwaters, you can choose short trips. Ask about the routes in advance. Who needs this trip the most?',
 cap_mg='Kayalil randu manikoor samayam mathramanullathengil cheriya yathrakal theranjedkkanam. Rutukalekkuriçchu munkootti chodichariyu. Ee yatra arkkanu avasyamayi varunnathu?')
