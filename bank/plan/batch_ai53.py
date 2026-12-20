# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld261', 'airport_arrival', 'B', 'hotellobby', 'എയർപോർട്ടിൽ ഇറങ്ങി നേരെ പോകാമോ?', [('A', 'wide', 'ജെയ്സൺ, എയർപോർട്ടിൽ ഇറങ്ങി നേരെ പോകാമോ?'), ('V', 'V', 'നീതൂ, ലഗ്ഗേജും സമയവും നോക്കി പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'നേരെ ബോട്ട് ജെട്ടിയിലേക്ക് പോയാലോ?'), ('V', 'wide', 'യാത്രാ സമയം വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'ഒരു ദിവസം മുമ്പ് എത്തി സ്റ്റേ ചെയ്യുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ഞാൻ ഒരു സ്റ്റേ കൂടി പ്ലാൻ ചെയ്യാം.')],
 'എയർപോർട്ട് എത്തുമ്പോൾ\nസമയം പ്ലാൻ ചെയ്യുക', topics.CTAS['plan'][0], theme='crm',
 cap_ml='എയർപോർട്ടിൽ എത്തി ആലപ്പുഴയിലേക്ക് വരുമ്പോൾ അറിയേണ്ടത്. സമയം എങ്ങനെ ക്രമീകരിക്കണം? നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Things to know when reaching airport and coming to Alleppey. How to manage time? What is your opinion?',
 cap_mg='Airport-il ethi Alleppey-kku varumbol ariyendathu. Samayam engane kramarikkanam? Ningalude abhiprayam enthanu?')
