# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd069', 'far_away_booker', 'A', 'balcony', 'ദൂരെ നിന്നെയാണോ ബുക്കിംഗ്?', [('A', 'wide', 'വിവേക്, യാത്രയ്ക്ക് ദിവസങ്ങൾ മാത്രം ബാക്കി നിൽക്കെ.'), ('V', 'V', 'അമ്മൂ, മോശം കാലാവസ്ഥ വന്നാൽ പണം തിരികെ കിട്ടുമോ?'), ('A', 'A', 'റദ്ദാക്കാനുള്ള നിയമങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഈ കാര്യങ്ങൾ ചോദിക്കണം.')],
 'റദ്ദാക്കൽ നിയമങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['check'][0], theme='new',
 cap_ml='ദൂരെ നിന്ന് ബുക്ക് ചെയ്യുമ്പോൾ കാലാവസ്ഥ മോശമായാൽ പണം തിരികെ കിട്ടുമോ എന്ന് ചോദിക്കണം. റദ്ദാക്കൽ നിയമങ്ങൾ മുൻകൂട്ടി അറിയുക. സുഹൃത്തേ, ഇത് ചോദിക്കാറുണ്ടോ?',
 cap_en='Booking from far away? Always ask about cancellation and refund rules including bad weather.',
 cap_mg='ദൂരെ നിന്ന് ബുക്ക് ചെയ്യുമ്പോൾ റീഫണ്ട് റൂൾസ് ചോദിക്കാറുണ്ടോ? ഇത് വളരെ முக்கியമാണ്.')
