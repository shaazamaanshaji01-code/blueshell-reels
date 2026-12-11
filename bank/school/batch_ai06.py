# school: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd028', 'pta_planner', 'A', 'ferry', 'പെർമിഷൻ ലെറ്റർ ഇല്ലാതെ പറ്റുമോ?', [('A', 'wide', 'ടോണീ, പി.ടി.എ. ട്രിപ്പിന് പെർമിഷൻ ലെറ്റർ വേണ്ടിവരുമോ എന്ന് ചോദിക്കാൻ പലരും മറക്കും.'), ('V', 'V', 'മീരേ, അതെ, ഇത് സ്കൂളിന്റെ നിയമങ്ങൾ അനുസരിച്ച് മാറും.'), ('A', 'A', 'സ്കൂളിന്റെ ആവശ്യകത എന്തെന്ന് ട്രിപ്പ് മുമ്പ് സ്ഥാപനത്തിൽ നിന്ന് ചോദിക്കണം.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ നിയമം അനുസരിച്ച് ചെയ്യുക.')],
 'സ്ഥാപന നിയമം\nഅനുസരിച്ച് ചെയ്യൂ', topics.CTAS['school'][0], theme='new',
 cap_ml='പി.ടി.എ. ട്രിപ്പിന് പെർമിഷൻ ലെറ്റർ ആവശ്യമുണ്ടോ എന്ന് സ്കൂളിന്റെ നിയമങ്ങൾ അനുസരിച്ച് മാറുന്നു. ട്രിപ്പ് മുമ്പ് സ്ഥാപനത്തിൽ നിന്ന് ഇത് വ്യക്തമാക്കണം. നിങ്ങളുടെ സ്കൂളിൽ ഇതിനായി നിയമമുണ്ടോ?',
 cap_en='Whether a permission letter is needed for PTA trips varies according to school rules. Clarify this with the institution before the trip. Does your school have a rule for this?',
 cap_mg='PTA tripil permission letter aavashyamundo annu school rules anusarichu marrunnu. Trip mumbol sthapnanathil ninnu idh vyakthamakkanam. Ningingara schoolil idhinayayi niyamam undo?')

duo('scd029', 'school_teacher', 'A', 'canal', 'എൻ.സി.സി. ട്രിപ്പിൽ ലൈഫ് ജാക്കറ്റ്', [('A', 'wide', 'സുനിലേ, എൻ.സി.സി. ട്രിപ്പിൽ ലൈഫ് ജാക്കറ്റുകൾ എങ്ങനെ ലഭിക്കും?'), ('V', 'V', 'പ്രിയേ, ഓരോരുത്തർക്കും ലൈഫ് ജാക്കറ്റ് വേണോ?'), ('A', 'A', 'ആവശ്യമായ എണ്ണം ലൈഫ് ജാക്കറ്റുകൾക്ക് വേണ്ടി മുമ്പ് ചോദിക്കണം, കുട്ടികൾക്കായുള്ള വലിപ്പം കൂടി.'), ('V', 'wide', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് മുന്നോടിയായി ചോദിക്കുക.')],
 'എല്ലാവർക്കും ലൈഫ്\nജാക്കറ്റ് ചോദിക്കൂ', topics.CTAS['school'][0], theme='faq',
 cap_ml='എൻ.സി.സി. ട്രിപ്പിൽ എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ആവശ്യമാണ്. ആവശ്യമായ എണ്ണവും വലിപ്പവും മുമ്പ് ചോദിക്കുക. നിങ്ങളുടെ എൻ.സി.സി. യൂണിറ്റ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='In NCC trips, life jackets are needed for everyone. Ask for the required number and size in advance. Is your NCC unit planning a trip?',
 cap_mg='NCC tripil ellavarukku life jacket aavashyanane. Aavashyamaaya ennumum valippumum mumbol cheodikkuka. Ningingara NCC unit trip plan cheyyunundo?')

duo('scd030', 'school_teacher', 'A', 'sunset', 'ഈ റീൽ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ലിജോ, സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന അധ്യാപകർക്ക് ഈ വിവരങ്ങൾ ആവശ്യമാണ്.'), ('V', 'V', 'രശ്മീ, എന്താ, ഏത് വിവരങ്ങൾ?'), ('A', 'A', 'ഓർഗണൈസർ കോൺടാക്റ്റും, ലൈഫ് ജാക്കറ്റ് ആവശ്യകതയും, പെർമിഷൻ ലെറ്റർ നിയമങ്ങളും.'), ('V', 'wide', 'സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')],
 'സ്കൂൾ ട്രിപ്പ് പ്ലാൻ\nചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക്', topics.CTAS['school'][0], theme='crm',
 cap_ml='സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന അധ്യാപകർക്ക് ഈ വിവരങ്ങൾ ആവശ്യമാണ്. ഓർഗണൈസർ കോൺടാക്റ്റും, ലൈഫ് ജാക്കറ്റ് ആവശ്യകതയും, പെർമിഷൻ ലെറ്റർ നിയമങ്ങളും. സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='This information is needed by teachers planning a school trip. Organizer contact, life jacket requirement, and permission letter rules. Please share this with friends planning a school trip.',
 cap_mg='Skool trip plan cheyyunna adhyaapakarkku ee vivarangal aavashyanane. Organizer contact, life jacket aavashyakatha, permission letter niyamangalum. Skool trip plan cheyyunna suhruhthukkalkku ayyachu kodukku.')

duo('sct031', 'college_rep', 'A', 'beach', '3 കാര്യം: കോളേജ് ട്രിപ്പിന്', [('A', 'wide', 'നിഖിലേ, കോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.'), ('V', 'V', 'ദിവ്യേ, എന്തൊക്കെ?'), ('A', 'A', '1. ഓർഗണൈസർ കോൺടാക്റ്റ്. 2. ലൈഫ് ജാക്കറ്റ് എണ്ണം. 3. പെർമിഷൻ ലെറ്റർ.'), ('V', 'wide', 'ഇത് മറക്കരുത്.')],
 'ഈ മൂന്ന് കാര്യം\nമറക്കരുത്', topics.CTAS['school'][0], theme='tip',
 cap_ml='കോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഓർഗണൈസർ കോൺടാക്റ്റ്, ലൈഫ് ജാക്കറ്റ് എണ്ണം, പെർമിഷൻ ലെറ്റർ എന്നിവ ശ്രദ്ധിക്കുക. ഇത് ട്രിപ്പ് സുഗമമാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ കോളേജ് ട്രിപ്പ് ആരംഭിക്കുന്നുണ്ടോ?',
 cap_en='When planning a college trip, focus on organizer contact, life jacket count, and permission letter. This helps make the trip smooth. Is your college trip starting?',
 cap_mg='College trip plan cheyyumbol organizer contact, life jacket ennum, permission letter ennuv shradhikkuka. Idh trip sugamamaanu sahayikkum. Ningingara college trip aarambhikkunundo?')

