# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd084', 'college_rep', 'B', 'homestay', 'കോളേജ് ട്രിപ്പിൽ വയസ്സ് പറയേണ്ടതുണ്ടോ?', [('A', 'wide', 'ജോമോനേ, കുട്ടികളുടെ വയസ്സ് ചോദിക്കുമ്പോൾ പലരും പറയാറില്ല.'), ('V', 'V', 'ടീനേ, വയസ്സ് കൃത്യമായി പറയേണ്ടത് എന്തുകൊണ്ടാണ്?'), ('A', 'A', 'സുരക്ഷാ കാര്യങ്ങൾക്ക് വയസ്സ് അറിയേണ്ടതുണ്ട്.'), ('V', 'wide', 'അതുകൊണ്ട് കൃത്യമായ വിവരങ്ങൾ നൽകുക.')],
 'വയസ്സ് കൃത്യമായി പറയുക\nസുരക്ഷ ഉറപ്പാക്കാം', topics.CTAS['school'][0], theme='faq',
 cap_ml='കോളേജ് ട്രിപ്പുകളിൽ കുട്ടികളുടെ വയസ്സ് കൃത്യമായി നൽകുന്നത് സുരക്ഷാ ക്രമീകരണങ്ങൾക്ക് വളരെ പ്രധാനമാണ്. ഇത് ബോട്ട് യാത്രയിൽ വലിയ മാറ്റങ്ങൾ ഉണ്ടാക്കും. നിങ്ങളുടെ കോളേജ് കൂട്ടുകാരോട് ഇത് ചോദിച്ചു നോക്കൂ.',
 cap_en='Providing exact ages for college trips is very important for safety arrangements. This makes a big difference during the boat trip. Ask your college friends about this.',
 cap_mg='കോളേജ് ട്രിപ്പുകളിൽ കുട്ടികളുടെ വയസ്സ് കൃത്യമായി നൽകുന്നത് സുരക്ഷാ ക്രമീകരണങ്ങൾക്ക് വളരെ പ്രധാനമാണ്. ഇത് ബോട്ട് യാത്രയിൽ വലിയ മാറ്റങ്ങൾ ഉണ്ടാക്കും. നിങ്ങളുടെ കോളേജ് കൂട്ടുകാരോട് ഇത് ചോദിച്ചു നോക്കൂ.')
