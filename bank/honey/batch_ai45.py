# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd216', 'surprise_planner', 'B', 'hotellobby', 'ഹണിമൂൺ യാത്രയിൽ ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ജെയ്സൺ, സുഹൃത്തിന് ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യാൻ എന്താണ് നൽകേണ്ടത്?'), ('V', 'V', 'നീതൂ, ഈ വിവരം അദ്ദേഹത്തിന് അയച്ചു കൊടുക്കൂ.'), ('A', 'A', 'ഇത് എന്ത് കാര്യത്തിനാണ് സഹായിക്കുന്നത്?'), ('V', 'wide', 'ആരോഗ്യമുള്ള ഒരു യാത്ര പ്ലാൻ ചെയ്യാൻ ഇത് ഉപകരിക്കും.'), ('V', 'V', 'തെറ്റായ തീരുമാനങ്ങൾ ഒഴിവാക്കാൻ ഇത് കാണുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ അയച്ചു കൊടുക്കാം.')],
 'സുഹൃത്തിന് അയക്കൂ\nയാത്ര എളുപ്പമാക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ. ചെറിയ കാര്യങ്ങൾ പോലും ശ്രദ്ധിക്കാൻ ഇത് സഹായിക്കും. ഈ വീഡിയോ ആർക്കാണ് അയച്ചുകൊടുക്കുന്നത്?',
 cap_en='Send this to your friend who is planning a honeymoon trip. It helps them plan better. Who are you sharing this with?',
 cap_mg='Honeymoon plan cheyyunna koottukaaranaayi ithu ayachu kodukkuka. Aarkkaanu ithu send cheyyunnathe?')

