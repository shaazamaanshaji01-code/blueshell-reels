# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd032', 'school_teacher', 'B', 'classroom', 'സ്കൂൾ ട്രിപ്പിന് അനുമതി കത്തുകൾ വേണോ?', [('A', 'wide', 'ആദർശേ, സ്കൂൾ ട്രിപ്പിന് പെർമിഷൻ ലെറ്റർ ആവശ്യമുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, അത് സ്കൂൾ അധികൃതരുടെ നിയമം അനുസരിച്ചല്ലേ?'), ('A', 'A', 'സ്ഥാപനത്തിന്റെ ആവശ്യപ്രകാരം ലെറ്റർ കരുതുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും കൃത്യമായി മുൻകൂട്ടി ചെയ്യുക.')],
 'കൃത്യമായ അനുമതി,\nയാത്ര സുരക്ഷിതം.', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ട്രിപ്പുകൾക്ക് പെർമിഷൻ ലെറ്റർ എങ്ങനെ തയ്യാറാക്കണം എന്ന് നോക്കാം. സ്ഥാപനത്തിന്റെ ആവശ്യങ്ങൾ അറിഞ്ഞ് പ്രവർത്തിക്കുക. നിങ്ങളുടെ സ്കൂളിൽ പെർമിഷൻ ലെറ്റർ നിർബന്ധമാണോ?',
 cap_en='Check school rules for permission letters when planning a trip. Always keep documents ready. Is permission letter mandatory in your school?',
 cap_mg='സ്കൂൾ ട്രിപ്പുകൾക്ക് പെർമിഷൻ ലെറ്റർ ആവശ്യമുണ്ടോ? കമന്റ് ചെയ്യൂ.')
