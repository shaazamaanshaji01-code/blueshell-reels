# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct104', 'tuition_centre', 'A', 'veranda', '3 കാര്യം: ട്യൂഷൻ ട്രിപ്പിന് ഇത് അറിയണം', [('A', 'wide', 'ബാലാ, ട്യൂഷൻ കുട്ടികളുമായി ട്രിപ്പ് പോകുന്നുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, എണ്ണവും ഭക്ഷണ ആവശ്യങ്ങളും മുൻകൂട്ടി പറയണം.'), ('A', 'A', 'ഒറ്റ കോൺടാക്റ്റ് വഴി മാത്രം കാര്യങ്ങൾ സംസാരിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ശരിയായ തയ്യാറെടുപ്പ്\nവിജയകരമായ യാത്ര', topics.CTAS['school'][0], theme='tip',
 cap_ml='ട്യൂഷൻ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഒരൊറ്റ കോൺടാക്റ്റ് വഴി മാത്രം കാര്യങ്ങൾ സംസാരിക്കുക. ഈ വിവരം ട്രിപ്പ് കോർഡിനേട്ടർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind when planning a tuition trip. Communicate through a single contact. Send this to the trip coordinator.',
 cap_mg='Tuition trip plan cheyyumbol ee moonnu karyangal shraddhikkuka. Orottya contact vazhi mathram karyangal samsarikuka. Ee vivaram trip coordinator-kku ayachu kodukku.')
