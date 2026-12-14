# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd160', 'village_life', 'B', 'homestay', 'നാട്ടിൻപുറം കാണാൻ റൂട്ട് പ്രധാനമാണ്', [('A', 'wide', 'ജോമോനേ, ഗ്രാമ കാഴ്ചകൾ കാണാൻ വഴി അറിയാമോ?'), ('V', 'V', 'ടീനേ, എല്ലാ ബോട്ടും ചെറിയ തോടുകളിൽ പോകുമോ?'), ('A', 'A', 'ചെറിയ തോടുകളിലേക്ക് ചില ബോട്ടുകൾക്ക് പ്രവേശനമില്ല.'), ('V', 'wide', 'ഏത് വഴിയിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിക്കൂ.')],
 'ഗ്രാമ കാഴ്ചകൾ\nറൂട്ട് നോക്കുക', topics.CTAS['route'][0], theme='new',
 cap_ml='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ ആസ്വദിക്കാൻ ഏത് റൂട്ട് തിരഞ്ഞെടുക്കണമെന്ന് അറിയൂ. ഈ വിവരം നിങ്ങളുടെ യാത്ര പോകുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know which route to choose to enjoy village sights. Send this useful information to your travel friend.',
 cap_mg='Nattinpurathe kazhchakal aasvadikkan ethu route theranjedukkanam ennu ariyu. Indha vivaram yatra pokunna friend-kku send cheyyu.')
