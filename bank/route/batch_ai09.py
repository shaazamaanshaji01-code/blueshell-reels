# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd041', 'first_timer_route', 'A', 'houseboat', 'ബോട്ട് എങ്ങോട്ടൊക്കെയാണ് പോകുന്നത്?\nആദ്യം അറിയേണ്ട കാര്യം.', [('A', 'wide', 'ബൈജൂ, റൂട്ട് ഓരോ ബോട്ടിനും മാറും.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ട് എങ്ങോട്ടാ പോകുന്നത്?'), ('A', 'A', 'ഏത് വഴി പോകുമെന്ന് ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'റൂട്ട് ഒരിക്കലും\nസ്ഥിരമല്ല.', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് എപ്പോഴും ഒരേപോലെ ആയിരിക്കില്ല. ഓരോ ബോട്ടിനും ഇത് മാറും. വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പുവരുത്തുക.\nഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Houseboat routes are never fixed and vary by boat. Always confirm the exact route details in writing. Send this to a friend.',
 cap_mg='ഹൗസ്ബോട്ട് റൂട്ട് ഫിക്സഡ് അല്ല. ഓരോ ബോട്ടിനും മാറും. വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.\nഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')

duo('rtd043', 'village_life', 'A', 'veranda', 'നാട്ടിൻപുറം കാണാൻ\nഏത് വഴി?', [('A', 'wide', 'ബാലാ, എല്ലാ വഴികളും ഒരേപോലെയല്ല.'), ('V', 'V', 'ശാന്തേ, ഗ്രാമങ്ങൾ കാണാൻ പറ്റുമോ?'), ('A', 'A', 'തോടുകളിലൂടെയാണോ യാത്ര എന്ന് നോക്കണം.'), ('V', 'wide', 'കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'നാട്ടിൻപുറം കാണാൻ\nശരിയായ വഴി ചോദിക്കുക.', topics.CTAS['route'][0], theme='new',
 cap_ml='ഗ്രാമകാഴ്ചകൾ കാണാൻ ആഗ്രഹിക്കുന്നവർ തോടുകൾ വഴിയുള്ള റൂട്ട് ആണോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കണം.\nനാട്ടിൻപുറം കാണാൻ ആഗ്രഹിക്കുന്ന ആരെങ്കിലും ഉണ്ടോ?',
 cap_en='Want to see village life? Ask if the route includes narrow canals.\nDo you love village views?',
 cap_mg='ഗ്രാമ ജീവിതം കാണാൻ തോടുകൾ വഴിയുള്ള റൂട്ട് ആണോ എന്ന് ചോദിക്കണം.\nനാട്ടിൻപുറം കാണാൻ ആഗ്രഹിക്കുന്നവർ ഉണ്ടോ?')

duo('rtd044', 'photo_route', 'B', 'sunset', 'നല്ല ഫോട്ടോ കിട്ടാൻ\nഏത് റൂട്ട്?', [('A', 'wide', 'ലിജോ, കാഴ്ചകൾ ഓരോ റൂട്ടിലും മാറും.'), ('V', 'V', 'രശ്മീ, എവിടെയാണ് നിർത്തുക?'), ('A', 'A', 'രാത്രി എവിടെയാണ് ബോട്ട് എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങുക.')],
 'നല്ല കാഴ്ചകൾക്കായി\nറൂട്ട് ചോദിക്കുക.', topics.CTAS['route'][0], theme='faq',
 cap_ml='നല്ല ഫോട്ടോകളും കാഴ്ചകളും കിട്ടാൻ ബോട്ട് എവിടെയെല്ലാം നിർത്തു എന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക.\nഏത് സ്ഥലത്താണ് നിങ്ങൾക്ക് ഫോട്ടോ എടുക്കാൻ കൂടുതൽ ഇഷ്ടം?',
 cap_en='Want great photos? Ask where the boat stops for the best views.\nWhere do you love taking pictures?',
 cap_mg='നല്ല ഫോട്ടോസ് കിട്ടാൻ ബോട്ട് എവിടെയൊക്കെ നിർത്തുമെന്ന് ചോദിക്കുക.\nഏത് സ്ഥലത്താണ് ഫോട്ടോ എടുക്കാൻ ഇഷ്ടം?')
