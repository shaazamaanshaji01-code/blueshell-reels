# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd008', 'lake_vs_canal', 'B', 'canal', 'വലിയ കായലാണോ തോടാണോ\nകൂടുതൽ ഇഷ്ടം?', [('A', 'wide', 'സുനിലേ, ചെറിയ തോടുകളിലൂടെ പോകാൻ പറ്റുയോ?'), ('V', 'V', 'പ്രിയേ, അത് ബോട്ടിന്റെ സൈസിനെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'പ്രധാന കായലിലാണോ തോടുകളിലാണോ ഓട്ടം എന്ന് നോക്കണം.'), ('V', 'wide', 'റൂട്ട് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'വലിയ കായലും\nഇടവഴികളും കാണാം', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ കായലിലൂടെയാണോ അതോ ഇടുങ്ങിയ തോടുകളിലൂടെയാണോ ബോട്ട് പോകുന്നത് എന്ന് പലർക്കും സംശയമുണ്ട്. യാത്രയ്ക്ക് മുൻപ് റൂട്ട് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Confused between the main lake and narrow canals? Always check the planned route details in advance.',
 cap_mg='Main lake-ilano narrow canals-ilano boat pokunnathu ennu chinthikkunnavarkku. Check the route details in advance.')

duo('rtd009', 'village_life', 'B', 'veranda', 'നാട്ടിൻപുറം കാണാൻ\nഏത് റൂട്ട് വേണം?', [('A', 'wide', 'ബാലാ, ഗ്രാമജീവിതം കാണാൻ എല്ലാ റൂട്ടും ശരിയാകില്ല.'), ('V', 'V', 'ശാന്തേ, അപ്പോൾ ഏത് റൂട്ടാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'ഇടുങ്ങിയ തോടുകളിലൂടെയുള്ള റൂട്ട് ചോദിക്കണം.'), ('V', 'wide', 'ഓരോ ബോട്ടിനും റൂട്ടുകൾ വ്യത്യാസപ്പെടും.')],
 'ഗ്രാമകാഴ്ചകൾ\nനല്ല അനുഭവം', topics.CTAS['route'][0], theme='new',
 cap_ml='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ കാണാൻ ആഗ്രഹിക്കുന്നവർ ഇടുങ്ങിയ തോടുകൾ ഉൾപ്പെടുന്ന റൂട്ടാണോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. ബോട്ടിന്റെ വലിപ്പത്തിനനുസരിച്ച് റൂട്ട് മാറും.',
 cap_en='Want to see village life? Ask if the route includes narrow canals before your trip starts.',
 cap_mg='Village life kanan agrahikkunnavar narrow canals ulla route anoo ennu chodikkuka.')

duo('rtd010', 'photo_route', 'B', 'sunset', 'സൂര്യൻ മറയുന്നത്\nകാണാൻ എവിടെ നിൽക്കും?', [('A', 'wide', 'ലിജോ, വൈകുന്നേരം ബോട്ട് എവിടെയാണ് നിർത്തുക?'), ('V', 'V', 'രശ്മീ, അത് ഓരോ ദിവസത്തെയും നിയമം അനുസരിച്ചാണ്.'), ('A', 'A', 'രാത്രി ബോട്ട് എവിടെയാണ് നിർത്തുന്നത് എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വൈകുന്നേര കാഴ്ച\nകണ്ടിരിക്കാം', topics.CTAS['route'][0], theme='faq',
 cap_ml='വൈകുന്നേരത്തെ സൂര്യാസ്തമയ കാഴ്ചകൾ കാണാൻ ബോട്ട് എവിടെ നിർത്തും എന്ന് പലരും ചോദിക്കാറുണ്ട്. റൂട്ടും രാത്രി നിർത്തുന്ന സ്ഥലവും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Wondering where the boat stops for the evening? Always check the night halt location in writing.',
 cap_mg='Evening sunset kanan boat evide nirttum ennu chodikkuka. Check the night halt spot in writing.')
