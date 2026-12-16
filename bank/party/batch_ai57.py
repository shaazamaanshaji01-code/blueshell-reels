# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptt252', 'baby_shower', 'B', 'balcony', '3 കാര്യം: വളകാപ്പ് ചടങ്ങ്', [('A', 'wide', 'വിവേക്, വളകാപ്പ് ചടങ്ങ് ഹൗസ്ബോട്ടിൽ നടത്താമോ?'), ('V', 'V', 'അമ്മൂ, തീർച്ചയായും നടത്താം, പക്ഷേ സുരക്ഷയാണ് പ്രധാനം.'), ('A', 'A', 'ആളുകളുടെ എണ്ണം എത്രയാകാം?'), ('V', 'wide', 'ബോട്ടിന്റെ ধারণശേഷി അനുസരിച്ച് ഇത് വ്യത്യാസപ്പെടും.'), ('V', 'V', 'കുട്ടികളും മുതിർന്നവരും സുരക്ഷിതരായിരിക്കാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'സുരക്ഷയാണ് പ്രധാനം\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['party'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിലെ വളകാപ്പ് ആഘോഷങ്ങൾക്കായി അറിയേണ്ട പ്രധാന കാര്യങ്ങൾ. സുരക്ഷ മുൻനിർത്തി മാത്രം പ്ലാൻ ചെയ്യുക. ഈ വിവരം കൂട്ടുകാർക്ക് പങ്കുവെക്കൂ.',
 cap_en='Key things to know for baby shower celebrations on a houseboat. Plan safely. Share this useful information with friends.',
 cap_mg='Houseboat-ile valakkappu aaghosangalkkaayi arinjirikkanam mukhyakaryangal. Suraksha munnniruthi mathram plan cheyyuka. Ee vivaram koottukarkku pankuvekkoo.')
