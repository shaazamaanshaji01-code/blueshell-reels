# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd072', 'pta_planner', 'A', 'veranda', 'പിടിഎ ട്രിപ്പിൽ സമയം തെറ്റിയാൽ?', [('A', 'wide', 'ബാലാ, ബോർഡിങ് പോയിന്റിൽ എത്താൻ വൈകിയാൽ?'), ('V', 'V', 'ശാന്തേ, പിന്നെ സമയം കുറഞ്ഞു പോകില്ലേ?'), ('A', 'A', 'കൃത്യമായ സമയം വാട്സാപ്പിൽ വാങ്ങുക.'), ('V', 'wide', 'ആദ്യം തന്നെ സമയം ഉറപ്പിക്കണം.')],
 'സമയവും ബോർഡിങ് പോയിന്റും\nഎഴുതി വാടസാപ്പിൽ വാങ്ങുക.', topics.CTAS['school'][0], theme='new',
 cap_ml='പിടിഎ ട്രിപ്പിൽ ബോർഡിങ് പോയിന്റും സമയവും വളരെ പ്രധാനമാണ്. ഇത് അവസാന നിമിഷം മാറാൻ സാധ്യതയുണ്ട്. കൃത്യമായ സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Boarding points and timings are crucial for PTA trips. Confirm these in writing via WhatsApp to avoid last minute confusion. Share this with other parents.',
 cap_mg='പിടിഎ ട്രിപ്പിൽ ബോർഡിങ് പോയിന്റും സമയവും വളരെ പ്രധാനമാണ്. ഇത് അവസാന നിമിഷം മാറാൻ സാധ്യതയുണ്ട്. കൃത്യമായ സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')

duo('scd073', 'tuition_centre', 'B', 'park', 'ട്യൂഷൻ ട്രിപ്പിൽ കുട്ടികളുടെ എണ്ണം?', [('A', 'wide', 'അനന്തു, വയസ്സും എണ്ണവും കൃത്യമായി പറയണം.'), ('V', 'V', 'ഗായത്രീ, അതിന് എന്താണ് കുഴപ്പം?'), ('A', 'A', 'ബോട്ടുകളുടെ നിയമങ്ങൾ മാറാം.'), ('V', 'wide', 'എല്ലാം മുൻകൂട്ടി ചോദിച്ചറിയുക.')],
 'എണ്ണവും വയസ്സും കൃത്യമായി\nതുടക്കത്തിൽ തന്നെ പറയുക.', topics.CTAS['school'][0], theme='crm',
 cap_ml='ട്യൂഷൻ ട്രിപ്പുകൾക്ക് കുട്ടികളുടെ എണ്ണവും വയസ്സും കൃത്യമായി പറയുക. ബോട്ടുകൾ അനുസരിച്ച് നിയമങ്ങൾ വ്യത്യാസപ്പെടാം. ഈ വിവരം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.',
 cap_en='Provide exact head count and ages for tuition centre trips. Rules and boat limits vary. Share this useful information with others.',
 cap_mg='ട്യൂഷൻ ട്രിപ്പുകൾക്ക് കുട്ടികളുടെ എണ്ണവും വയസ്സും കൃത്യമായി പറയുക. ബോട്ടുകൾ അനുസരിച്ച് നിയമങ്ങൾ വ്യത്യാസപ്പെടാം. ഈ വിവരം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.')

duo('sct074', 'school_teacher', 'A', 'houseboat', '3 കാര്യം: സ്കൂൾ ട്രിപ്പ് പ്ലാൻ', [('A', 'wide', 'ബൈജൂ, ഒരാൾ മാത്രം കാര്യങ്ങൾ സംസാരിക്കുക.'), ('V', 'V', 'ലക്ഷ്മീ, എണ്ണവും വയസ്സും കൃത്യമായി പറയുക.'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'യാത്ര സുരക്ഷിതമാക്കാൻ ഇത് സഹായിക്കും.')],
 'ഈ മൂന്ന് കാര്യങ്ങൾ\nഓർമ്മയിൽ വെക്കുക.', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഒരാൾ മാത്രം സംസാരിക്കുക, എണ്ണം പറയുക, എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഈ വിവരം എല്ലാവർക്കും അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these 3 things in mind when planning a school trip. One communicator, exact numbers, and written confirmation on WhatsApp. Share this tip with others.',
 cap_mg='സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഒരാൾ മാത്രം സംസാരിക്കുക, എണ്ണം പറയുക, എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഈ വിവരം എല്ലാവർക്കും അയച്ചു കൊടുക്കൂ.')

