# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd115', 'two_hours_only', 'A', 'canal', 'ഷിക്കാര എന്തിനാണ് ഉപയോഗിക്കുന്നത്?', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ടുകൾ പോകാത്ത കാനലുകളിൽ പോകാനാണ് ഷിക്കാര.'), ('V', 'V', 'പ്രിയേ, സമയം കുറവാണെങ്കിൽ ഇത് വളരെ എളുപ്പമാണ്.'), ('A', 'A', 'യാത്രാ സമയം എത്രയെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'ചെറിയ കാനലുകൾ കാണാൻ ഈ യാത്ര മികച്ചതാണ്.')],
 'ചെറിയ കാനലുകൾ കാണാൻ\nഷിക്കാര തിരഞ്ഞെടുക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='വലിയ ബോട്ടുകൾ കടന്നുപോകാത്ത ഇടുങ്ങിയ കാനലുകളിലൂടെ സഞ്ചരിക്കാൻ ഷിക്കാരയാണ് ഏറ്റവും അനുയോജ്യം. നിങ്ങളുടെ യാത്രയ്ക്ക് എത്ര സമയം ലഭിക്കുമെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ചെറിയ കാനലുകൾ കണ്ടുള്ള ഈ യാത്ര നിങ്ങൾക്ക് ഇഷ്ടപ്പെടുമോ?',
 cap_en='Shikara boats are ideal for navigating narrow canals where large boats cannot go. Always check the exact ride duration in advance. Would you like to explore these small water channels?',
 cap_mg='Valiya botukal kadannupokattha idungiya kanalukalude sancharikkan shikarayanu ettavum anujojyam. Ningalude yathrakku ethra samayam labhikkumennu munkutti chodichu manassilakkuka. Cheriya kanalukal kandulla ee yatra nengalkku ishtappeduvo?')
