# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd216', 'village_life', 'B', 'canal', 'ഗ്രാമ കാഴ്ചകൾ കാണാൻ ഏത് വഴി നോക്കണം?', [('A', 'wide', 'സുനിലേ, ഗ്രാമ കാഴ്ചകൾ കാണാൻ ഏത് വഴി നോക്കണം?'), ('V', 'V', 'പ്രിയേ, നാട്ടിൻപുറത്തെ ചെറിയ തോടുകളിലൂടെയാണ് പോകേണ്ടത്.'), ('A', 'A', 'എല്ലാ ബോട്ടുകളും ആ വഴി പോകുമോ?'), ('V', 'wide', 'ഇല്ല, റൂട്ട് ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'യാത്രയ്ക്ക് മുൻപ് റൂട്ട് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ കൃത്യമായ റൂട്ട് ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'ഗ്രാമം കാണാൻ\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='നാട്ടിൻപുറത്തെ ചെറിയ തോടുകളിലൂടെയുള്ള യാത്ര ആസ്വദിക്കാൻ എന്ത് ചെയ്യണം? റൂട്ട് എങ്ങനെ തിരഞ്ഞെടുക്കാം?',
 cap_en='Want to explore village life through narrow canals? Here is how to check your route in advance.',
 cap_mg='Naattinpurathe cheriya thodukaliloodeyulla yathra aaswadikkan enth cheyyanam? Route engane തെരഞ്ഞെടുക്കാം?')
