# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct174', 'school_teacher', 'B', 'veranda', '3 കാര്യം: സ്കൂൾ ട്രിപ്പ് ഹെഡ് കൗണ്ട്', [('A', 'wide', 'ബാലാ, കുട്ടികളുടെ എണ്ണം കൃത്യമായി പറയേണ്ടത് എന്തുകൊണ്ടാണ്?'), ('V', 'V', 'ശാന്തേ, കുട്ടികളുടെയും അധ്യാപകരുടെയും കൃത്യമായ എണ്ണവും വയസ്സും ആദ്യമേ നൽകണം.'), ('A', 'A', 'എണ്ണം മാറിയാൽ എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'ബോട്ടിന്റെ ശേഷി അനുസരിച്ചുള്ള കണക്കുകൾ ആയതിനാൽ അവസാന നിമിഷം മാറ്റങ്ങൾ ബുദ്ധിമുട്ടാകും.'), ('V', 'V', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചാറ്റ് ചെയ്ത് ഉറപ്പുവരുത്തുക.'), ('A', 'wide', 'ഞാൻ കുട്ടികളുടെ ലിസ്റ്റ് ഉടൻ തയ്യാറാക്കാം.')],
 'എണ്ണം കൃത്യമാക്കുക\nയാത്ര സുഗമമാക്കുക', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ ട്രിപ്പിൽ ഹെഡ് കൗണ്ട് എത്രത്തോളം പ്രധാനമാണ്? ഈ 3 കാര്യം നോക്കൂ.',
 cap_en='How important is the head count on a school trip? Check these 3 things.',
 cap_mg='School trip-il head count ethra tholam pradhanaman? Ee 3 karyam nookku.')

duo('scd175', 'college_rep', 'A', 'jetty', 'കോളേജ് ട്രിപ്പ് റൂട്ട് എങ്ങനെ അറിയാം?', [('A', 'wide', 'അജ്മലേ, കോളേജ് ട്രിപ്പിൽ ബോട്ട് പോകുന്ന റൂട്ട് മുൻകൂട്ടി അറിയാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, റൂട്ട്, ക്രൂയിസിങ് സമയം എന്നിവ ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('A', 'A', 'അത് നമുക്ക് മാറ്റാൻ സാധിക്കുമോ?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് തന്നെ റൂട്ടിനെക്കുറിച്ച് ചോദിച്ച് ഉറപ്പുവരുത്തണം.'), ('V', 'V', 'എല്ലാ വിശദാംശങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.'), ('A', 'wide', 'ഞാൻ ഈ റീൽ നമ്മുടെ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം.')],
 'റൂട്ട് ചോദിച്ചു മനസ്സിലാക്കുക\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['school'][0], theme='new',
 cap_ml='കോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to that friend who is planning a college trip.',
 cap_mg='College trip plan cheyyunna aa suhruthinu ee reel ayachu kodukku.')

