# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd089', 'college_rep', 'A', 'balcony', 'കോളേജ് ട്രിപ്പിൽ ബോർഡിങ് പോയിന്റ്?', [('A', 'wide', 'വിവേക്, യാത്ര തുടങ്ങുന്ന സ്ഥലം കൃത്യമായി അറിയണം.'), ('V', 'V', 'അമ്മൂ, ബോർഡിങ് പോയിന്റ് മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് കൃത്യമായ സ്ഥലം ഉറപ്പിക്കുക.'), ('V', 'wide', 'തുടക്കത്തിലെ ചെറിയ ശ്രദ്ധ യാത്ര സുഖകരമാക്കും.')],
 'ബോർഡിങ് പോയിന്റ് കൃത്യമാക്കുക\nഎല്ലാം എഴുതി വാങ്ങുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='കോളേജ് ട്രിപ്പിൽ ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Clarify boarding points and timings for college trips. This helps avoid last minute confusion. Share this with your friends.',
 cap_mg='College trip boarding point um time um chodhichu manassilakkanam. Last minute confusion ozhivakkan idhu sahajikkum. Idhu friendsinu ayachu kodukku.')
