# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd144', 'online_booker', 'A', 'balcony', 'മഴ വന്നാൽ റദ്ദാക്കൽ നിയമം എന്താണ്?', [('A', 'wide', 'വിവേക്, മോശം കാലാവസ്ഥ വന്നാൽ പണം തിരികെ കിട്ടുമോ?'), ('V', 'V', 'അമ്മൂ, ഇത് പലരും ബുക്ക് ചെയ്യുമ്പോൾ ചോദിക്കാറില്ല.'), ('A', 'A', 'റദ്ദാക്കൽ നിയമങ്ങൾ ആദ്യമേ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞിരിക്കുന്നത് നല്ലതാണ്.')],
 'റദ്ദാക്കൽ നിയമങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക.', topics.CTAS['check'][0], theme='new',
 cap_ml='മോശം കാലാവസ്ഥ വന്നാൽ ക്യാൻസലേഷൻ നിയമങ്ങൾ എന്താണെന്ന് ചോദിക്കുക. ഇത് യാത്രയ്ക്ക് മുൻപ് അറിയുന്നത് നന്നായിരിക്കും. നിങ്ങൾ കാലാവസ്ഥ നോക്കിയാണോ യാത്ര ചെയ്യാറുള്ളത്?',
 cap_en='Ask about cancellation rules if bad weather happens. Knowing this before the trip is helpful. Do you check the weather before traveling?',
 cap_mg='Mosham kaalavastha vannal cancellation niyamangal enthanennu chodikkuka. Ithu yathrakku munpu ariyunnathu nannayirikkum. Ningal kaalavastha nokkiyanu yathra cheyyarullathu?')
