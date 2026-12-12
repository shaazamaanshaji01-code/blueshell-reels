# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd130', 'kids_food', 'B', 'houseboat', 'കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം\nബോട്ടിൽ കിട്ടുമോ?\nഅറിയേണ്ടത്.', [('A', 'wide', 'ബൈജൂ, കുട്ടിക്ക് എരിവുള്ള കറി കഴിക്കാൻ പറ്റില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിലെ കുക്കിനോട് പറയാൻ പറ്റുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെ രീതികൾ വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആവശ്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nശ്രദ്ധിക്കൂ.', topics.CTAS['food'][0], theme='new',
 cap_ml='കുട്ടികളുമായി ബോട്ട് യാത്ര പോകുമ്പോൾ അവരുടെ ഭക്ഷണ ആവശ്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുന്നത് നന്നായിരിക്കും. ഈ വിവരം കുട്ടികളുള്ള മാതാപിതാക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check kids food options before the trip. Send this to parents traveling with kids.',
 cap_mg='Kids food requirements munkootti chodikkanam. Ithu parents aaya friendinu ayachukodukku.')

duo('fdd131', 'special_diet', 'A', 'veranda', 'പ്രത്യേക ഡയറ്റ് ഉള്ളവർക്ക്\nബോട്ടിലെ ഭക്ഷണം?\nശ്രദ്ധിക്കുക.', [('A', 'wide', 'ബാലാ, എനിക്ക് പ്രത്യേക ഡയറ്റ് ഭക്ഷണമേ കഴിക്കാൻ പറ്റൂ.'), ('V', 'V', 'ശാന്തേ, അത് ബോട്ടിൽ തയാറാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ബോട്ട് അനുസരിച്ച് കാര്യങ്ങൾ മാറും.'), ('V', 'wide', 'എഴുതി ചോദിച്ചു വാങ്ങി വയ്ക്കുക.')],
 'ഡയറ്റ് വിവരം\nചോദിക്കൂ.', topics.CTAS['food'][0], theme='crm',
 cap_ml='പ്രത്യേക ഡയറ്റ് പിന്തുടരുന്നവർ ബോട്ട് യാത്രയിൽ ഭക്ഷണം എങ്ങനെ ലഭിക്കുമെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='People with special diets should check options in advance. Send this to someone who needs it.',
 cap_mg='Special diet udayavar food details munkootti chodichariyanam. Ithu friendinu ayachukodukku.')
