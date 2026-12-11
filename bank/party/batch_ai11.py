# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd052', 'proposal', 'B', 'canal', 'പ്രൊപ്പോസൽ പ്ലാൻ,\nസമയം എപ്പോൾ?', [('A', 'wide', 'സുനിലേ, ഏത് സമയത്താണ് സർപ്രൈസ് നൽകേണ്ടത്?'), ('V', 'V', 'പ്രിയേ, ബോട്ട് യാത്രയിൽ സമയം വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് സംസാരിച്ച് സമയം തീരുമാനിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്േകണം.')],
 'സമയം കൃത്യമായാൽ,\nആഘോഷം മനോഹരമാകും.', topics.CTAS['party'][0], theme='new',
 cap_ml='പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ചെയ്യുമ്പോൾ സമയം വളരെ പ്രധാനമാണ്. ബോട്ട് യാത്രയിലെ സമയക്രമം ഓപ്പറേറ്ററോട് ചോദിച്ചറിയുക. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു നൽകൂ.',
 cap_en='Timing is crucial when planning a proposal on a boat. Discuss the schedule with the operator. Share this useful tip.',
 cap_mg='Propose cheyyan plan cheyyumbol samayam valiya pradhanamanu. Boat yathrayile samayakramam operatorodu chodichariyuka.')
