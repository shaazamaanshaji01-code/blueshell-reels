# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd054', 'college_friends', 'B', 'homestay', 'കോളജ് കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ എന്ത്?', [('A', 'wide', 'ജോമോനേ, കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ എണ്ണം കൂടും.'), ('V', 'V', 'ടീനേ, പെട്ടെന്ന് ആളെണ്ണം മാറിയാലോ?'), ('A', 'A', 'ചിലപ്പോൾ ബോട്ട് തന്നെ മാറ്റേണ്ടി വരാം.'), ('V', 'wide', 'ആളെണ്ണം കൃത്യമായി പറഞ്ഞുറപ്പിക്കുക.')],
 'എണ്ണം മാറിയാൽ\nകാര്യങ്ങൾ ശ്രദ്ധിക്കുക.', topics.CTAS['group'][0], theme='crm',
 cap_ml='കോളജ് ഫ്രണ്ട്സ് ഒത്തുകൂടുമ്പോൾ എണ്ണത്തിൽ വ്യത്യാസം വരാം. ഇത് ബോട്ടിൽ എന്ത് മാറ്റമുണ്ടാക്കും എന്ന് നോക്കണം. കൂട്ടുകാർക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='College reunions can change numbers at the last minute. See how that affects the boat choice. Share this with your friends.',
 cap_mg='College friends othukudumbol ennathil vyathyasam varam. Ithu friendsethellarum ariyuka.')
