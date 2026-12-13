# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct100', 'ncc_nss', 'B', 'park', '3 കാര്യം: എൻസിസി ട്രിപ്പ് പ്ലാൻ', [('A', 'wide', 'അനന്തു, എൻസിസി യാത്രകൾക്ക് ചില കാര്യങ്ങൾ വേണം.'), ('V', 'V', 'ഗായത്രീ, ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'പെർമിഷൻ ലെറ്റർ, ലൈഫ് ജാക്കറ്റ്, ഒറ്റ കോൺടാക്റ്റ്.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഉറപ്പായും ചെയ്യുക.')],
 'മൂന്ന് കാര്യങ്ങൾ\nസുരക്ഷിത യാത്ര', topics.CTAS['school'][0], theme='tip',
 cap_ml='എൻസിസി യാത്രകൾക്ക് അനുമതി കത്തുകളും സുരക്ഷാ മുൻകരുതലുകളും വേണം. ഒരു കോൺടാക്റ്റ് വഴി കാര്യങ്ങൾ ഏകോപിപ്പിക്കുക. ഈ ട്രിപ്പ് ടിപ്പ് ഉപയോഗപ്രദമാണോ?',
 cap_en='NCC trips need permission letters and safety gear. Coordinate through a single contact person. Is this tip useful?',
 cap_mg='NCC trip-nu permission letterum safety gearum venam. Single contact vazhi karyangal nokku. Ithupole plan cheyyunundo?')

duo('scd101', 'school_teacher', 'B', 'houseboat', 'സ്കൂൾ ട്രിപ്പിൽ പെർമിഷൻ ലെറ്റർ വേണോ?', [('A', 'wide', 'ബൈജൂ, സ്ഥാപനത്തിന്റെ അനുമതി കത്ത് ആവശ്യമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എന്തിനാണ് നിർബന്ധമാക്കുന്നത്?'), ('A', 'A', 'നിയമപരമായ കാര്യങ്ങൾക്ക് ഇത് ആവശ്യമാണ്.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഇത് കൈയിൽ കരുതുക.')],
 'അനുമതി കത്ത്\nകൈയിൽ കരുതുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='സ്കൂൾ യാത്രകളിൽ സ്ഥാപനത്തിന്റെ അനുമതി കത്ത് നിർബന്ധമാണ്. ആവശ്യമായ രേഖകൾ മുൻകൂട്ടി ശരിയാക്കുക. ഈ കാര്യം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Institution permission letters are a must for school trips. Keep all necessary documents ready. Do you check this beforehand?',
 cap_mg='School trip-nu permission letter venam. Documents ellam munpute ready akku. Ithu sradhikkunundo?')
