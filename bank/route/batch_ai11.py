# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd050', 'first_timer_route', 'A', 'houseboat', 'റൂട്ട് ഫിക്സ്ഡ് ആണോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ട് എങ്ങോട്ടാ പോകുന്നേ എന്ന് ചോദിച്ചേ.'), ('V', 'V', 'ലക്ഷ്മീ, റൂട്ട് ഫിക്സ്ഡ് ആണെന്നാണോ കരുതിയത്?'), ('A', 'A', 'അത് ഓരോ ബോട്ടിനെയും ആശ്രയിച്ചിരിക്കും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക.')],
 'ചോദിച്ച് മനസ്സിലാക്കൂ\nസുരക്ഷിതമായി യാത്ര ചെയ്യൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന് കരുതുന്നുണ്ടോ? ഇല്ല, അത് ഓരോ ബോട്ടിനെയും ആശ്രയിച്ചിരിക്കുന്നു. റൂട്ടിനെക്കുറിച്ച് ചോദിച്ച് മനസ്സിലാക്കുക.',
 cap_en='Do you think the houseboat route is fixed? No, it depends on each boat. Always ask and get the details.',
 cap_mg='Houseboat route fixed aanenn karuthunundo? Illa, athu oro boatineyum asrayichirikunnu. Chodichu manasilaakuka.')

duo('rtt052', 'village_life', 'B', 'homestay', '3 കാര്യം: നാട്ടിൻപുറം കാണാൻ', [('A', 'wide', 'ജോമോനേ, ഗ്രാമകാഴ്ചകൾ കാണാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'ടീനേ, ഏത് വഴിയിലൂടെയാണ് പോകുന്നതെന്ന് നോക്കണം.'), ('A', 'A', 'തോടുകളിലൂടെയുള്ള യാത്രയാണ് നല്ലത്.'), ('V', 'wide', 'റൂട്ട് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ഗ്രാമകാഴ്ചകൾ ആസ്വദിക്കാൻ\nവഴി നോക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ ആസ്വദിക്കാൻ ആഗ്രഹമുണ്ടോ? ബോട്ട് പോകുന്നത് ഏത് വഴിയിലൂടെയാണെന്ന് ചോദിച്ചറിയുക.',
 cap_en='Want to enjoy village views? Ask which route the boat takes.',
 cap_mg='Naatinpurathe kaazhchakal aashvadikan aagrahamundo? Boat pokunnathu ethu vazhiyilaanennu chodichariyuka.')

duo('rtd053', 'photo_route', 'A', 'sunset', 'നല്ല ഫോട്ടോ കിട്ടാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ലിജോ, ഫോട്ടോകൾക്കായി റൂട്ട് നോക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'രശ്മീ, എല്ലാ വഴികളും ഒരുപോലെ ആകണമെന്നില്ല.'), ('A', 'A', 'സൂര്യൻ മറയുന്നത് കാണാൻ പറ്റുന്ന സ്ഥലം നോക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'നല്ല ദൃശ്യങ്ങൾക്കായി\nറൂട്ട് ചോദിക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='നല്ല ഫോട്ടോകൾ കിട്ടാൻ ഏത് റൂട്ടാണ് നല്ലതെന്ന് ചോദിച്ചറിയുക. കാഴ്ചകൾ ഓരോ റൂട്ടിലും മാറും.',
 cap_en='Ask which route is best for good photos. Scenery changes with each route.',
 cap_mg='Nalla photokal kittan ethu route aanu nallathennu chodichariyuka. Kazhchakal oro routilum maarum.')
