# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd043', 'big_group_booking', 'B', 'canal', 'കൂടുതൽ ആളുകൾ ഒപ്പം ഉണ്ടോ?', [('A', 'wide', 'സുനിലേ, അധികം ആളുകൾ വന്നാൽ പ്രശ്നമാമോ?'), ('V', 'V', 'പ്രിയേ, റൂമുകളുടെ എണ്ണം നോക്കണം.'), ('A', 'A', 'അധികം ആളുകൾക്ക് നിയമങ്ങൾ ഉണ്ട്.'), ('V', 'wide', 'കൃത്യമായ അംഗങ്ങളെ അറിയിക്കുക.')],
 'അംഗങ്ങളുടെ എണ്ണം പറയുക.\nനിയമങ്ങൾ അറിഞ്ഞിരിക്കുക.', topics.CTAS['check'][0], theme='new',
 cap_ml='വലിയ കൂട്ടമായി യാത്ര പോകുമ്പോൾ കിടപ്പുമുറികളുടെ എണ്ണവും ആളുകളുടെ പരിധിയും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം എല്ലാവർക്കും അയച്ചു കൊടുക്കൂ.',
 cap_en='Travelling with a large group? Always check bedroom limits and extra person rules before paying. Send this to your group.',
 cap_mg='Valiya koottamayi yatra pokumpol roomukalude ennavum alugalude paridhiyum krrithyamayi chodichu manassilakkuka. Indu ellaarkkum ayachu kodukkoo.')

duo('ckd045', 'first_booking', 'B', 'sunset', 'മോശം കാലാവസ്ഥ വന്നാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ലിജോ, റദ്ദാക്കൽ നിയമങ്ങൾ അറിയാമോ?'), ('V', 'V', 'രശ്മീ, പണം തിരികെ കിട്ടുമോ?'), ('A', 'A', 'വ്യക്തമായ നിയമങ്ങൾ ചോദിക്കണം.'), ('V', 'wide', 'എഴുതി തന്നെ വാങ്ങുക.')],
 'റദ്ദാക്കൽ നിയമങ്ങൾ ചോദിക്കുക.\nമുൻകൂട്ടി വ്യക്തത വരുത്തുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='മോശം കാലാവസ്ഥയോ മറ്റ് തടസ്സങ്ങളോ ഉണ്ടായാൽ റദ്ദാക്കൽ നിയമങ്ങൾ എന്താണെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ പ്രധാന വിവരം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.',
 cap_en='What happens to your booking if the weather turns bad? Always ask about cancellation and refund rules in advance.',
 cap_mg='Moshamaaya kalavasthayo matru thadassangalo undayal raddakkal niyamangal enthanennu munkootty chodichariyuka.')
