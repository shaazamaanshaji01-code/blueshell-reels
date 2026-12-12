# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd091', 'college_rep', 'B', 'houseboat', 'കോളേജ് ട്രിപ്പിൽ ലൈഫ് ജാക്കറ്റ് മതിയോ?', [('A', 'wide', 'ബൈജൂ, എല്ലാ വിദ്യാർത്ഥികൾക്കും ജാക്കറ്റ് ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോരുത്തർക്കും കൃത്യമായി നൽകണം.'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉറപ്പാക്കണം.'), ('V', 'wide', 'സുരക്ഷയാണ് യാത്രയിലെ ഏറ്റവും പ്രധാനം.')],
 'സുരക്ഷയാണ്\nഒന്നാമത്തെ മുൻഗണന', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പുകളിൽ എല്ലാ വിദ്യാർത്ഥികൾക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക. സുരക്ഷയ്ക്ക് എപ്പോഴും മുൻഗണന നൽകേണ്ടതാണ്. നിങ്ങളുടെ കോളേജിൽ സുരക്ഷാ മുൻകരുതലുകൾ എങ്ങനെയാണ്?',
 cap_en='Ensure that all students have life jackets on college trips. Safety should always be given top priority. How are safety precautions handled in your college?',
 cap_mg='College tripukalil ella vidyarthikalkkum life jacket undennu urappakkuka. Surakshakkum munnuruthalkkum munnkananu kodukendathu. Ningalude collegeil ithu eppadiyanu?')

duo('scd095', 'school_teacher', 'B', 'veranda', 'സ്കൂൾ ടൂറിൽ കുട്ടികളുടെ എണ്ണം മാറിയാൽ?', [('A', 'wide', 'ബാലാ, തുടക്കത്തിൽ പറഞ്ഞ എണ്ണം മാറിയാലോ?'), ('V', 'V', 'ശാന്തേ, ബോട്ട് മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'വിവരങ്ങൾ ഉടൻ തന്നെ അറിയിക്കുക.'), ('V', 'wide', 'മാറ്റങ്ങൾ മുൻകൂട്ടി പറയേണ്ടതാണ്.')],
 'എണ്ണത്തിൽ മാറ്റം വന്നാൽ\nഉടൻ അറിയിക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='സ്കൂൾ ടൂറുകളിൽ കുട്ടികളുടെ എണ്ണത്തിൽ വ്യത്യാസം വന്നാൽ ബുദ്ധിമുട്ടാകും. ഇത് മുൻകൂട്ടി ബന്ധപ്പെട്ടവരെ അറിയിക്കുന്നത് നന്ന്. ഇതുപോലുള്ള സാഹചര്യങ്ങൾ നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='Changes in the number of children on school trips can cause issues. It is best to inform the concerned people in advance. Have you faced such situations?',
 cap_mg='School tourukalil kuttikalude ennnathil vyathyasam vannal buddhimuttakum. Ithu munkootti bandhappettavare ariyikkunnu nannu. Ithupolaaya sthithikal ningal nerittittundo?')
