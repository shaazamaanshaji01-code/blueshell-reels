# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd175', 'short_time', 'B', 'homestay', 'റൂട്ട് മാറുന്നത് എപ്പോഴൊക്കെയാണ്?', [('A', 'wide', 'ജോമോനേ, ചില ദിവസങ്ങളിൽ റൂട്ട് മാറാറുണ്ട്.'), ('V', 'V', 'ടീനേ, ഇത് എതൊക്കെ കാരണങ്ങളാലാണ്?'), ('A', 'A', 'ജലനിരപ്പും മറ്റ് നിയമങ്ങളും അനുസരിച്ചാണിത്.'), ('V', 'wide', 'കൃത്യമായ വിവരം ചോദിച്ചറിയുക.')],
 'മാറ്റങ്ങൾ അറിയുക.\nയാത്ര സുരക്ഷിതമാക്കുക.', topics.CTAS['route'][0], theme='faq',
 cap_ml='കാലാവസ്ഥയും മറ്റ് നിയന്ത്രണങ്ങളും അനുസരിച്ച് റൂട്ട് മാറാം. ഇക്കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക.',
 cap_en='Routes can change due to water levels and rules. Always check with your boat operator.',
 cap_mg='Kaalavasthayum matru niyanthanangalum anusarichu route maaram. Ikkaryangal munkooti chodikkuka.')
