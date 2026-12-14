# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt157', 'kids_food', 'A', 'park', '3 കാര്യം: ബോട്ട് യാത്രയിലെ ഭക്ഷണക്രമം', [('A', 'wide', 'അനന്തു, ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ ചെറിയ കാര്യങ്ങൾ ശ്രദ്ധിക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'ഗായത്രീ, ഏതൊക്കെ മീൽസ് ആണ് ലഭിക്കുന്നത് എന്ന് ചോദിക്കുക.'), ('A', 'A', 'കുട്ടികൾക്കും പ്രത്യേക ആവശ്യങ്ങൾക്കും മുൻഗണന നൽകുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി സേവ് ചെയ്യുക.')],
 'എല്ലാം എഴുതി\nഉറപ്പുവരുത്തുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിലെ ഭക്ഷണ കാര്യത്തിൽ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. യാത്ര പോകുന്ന ആ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind regarding food on a houseboat. Send this to your travel partner.',
 cap_mg='Houseboat food-il ee 3 karyam sradhikkuka. Send this to your travel partner.')

