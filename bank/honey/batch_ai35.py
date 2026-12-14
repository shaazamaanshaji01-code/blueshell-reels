# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd175', 'budget_couple', 'A', 'canal', 'കുമരകം വേണോ ആലപ്പുഴ വേണോ ഹണിമൂണിന്?', [('A', 'wide', 'സുനിലേ, രണ്ട് സ്ഥലങ്ങളും കായൽ യാത്രയ്ക്ക് പ്രശസ്തമാണ്.'), ('V', 'V', 'പ്രിയേ, കാഴ്ചകളിലും അനുഭവങ്ങളിലും ചെറിയ മാറ്റങ്ങൾ ഉണ്ടാകാം.'), ('A', 'A', 'നിങ്ങളുടെ താല്പര്യം അനുസരിച്ച് സ്ഥലം തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് വഴികൾ ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സ്ഥലം തിരഞ്ഞെടുക്കുമ്പോൾ\nആദ്യം വഴികൾ ചോദിക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='കുമരകവും ആലപ്പുഴയും കായൽ യാത്രയ്ക്ക് പേരുകേട്ടതാണ്. ഹണിമൂണിനായി ഏതാണ് തിരഞ്ഞെടുക്കേണ്ടത് എന്ന് ചിന്തിക്കുന്നുവോ?',
 cap_en='Kumarakom and Alleppey are famous for backwater trips. Are you wondering which one to choose for your honeymoon?',
 cap_mg='Kumarakom-um Alleppey-um kayal yatrayukku perukettathanu. Honeymoon-ayi ethanu thiranjedukkendathu ennu chinthikkunnuvo?')
