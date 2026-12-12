# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd045', 'school_teacher', 'A', 'classroom', 'സ്കൂൾ ട്രിപ്പിൽ എണ്ണം പറയാൻ മടിയാണോ?', [('A', 'wide', 'ആദർശേ, കുട്ടികളുടെ എണ്ണം കൃത്യമായി പറയണം'), ('V', 'V', 'നിമ്മീ, അവസാനം എണ്ണം മാറിയാലോ?'), ('A', 'A', 'പ്രായം കൂടെ മുൻകൂട്ടി പറയണം'), ('V', 'wide', 'എല്ലാം കൃത്യമായി വാട്സാപ്പിൽ ചോദിക്കുക')],
 'എണ്ണം കൃത്യമാക്കുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ടൂറിന് കുട്ടികളുടെ എണ്ണവും പ്രായവും കൃത്യമായി പറയുക. ഇത് ബോട്ട് യാത്ര സുഗമമാക്കാൻ സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.',
 cap_en='Share the exact count and age of students for school tours. This helps ensure a smooth boat trip. Share this information with others.',
 cap_mg='School tour-il kuttikalude ennavum prayavum kshipamayi parayuka. Ith boat yatra sugamakkan sahayamakum. ee vivaram share cheyyuka.')
