# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld040', 'nri_family', 'B', 'park', 'ട്രെയിൻ ഇറങ്ങി\nനേരെ പോകാമോ?\nലഗ്ഗേജ് കൂടി പ്ലാൻ ചെയ്യണം.', [('A', 'wide', 'അനന്തു, ട്രെയിൻ മാർഗം വരുമ്പോൾ ലഗ്ഗേജുകളുമായി നേരെ ബോട്ടിലേക്ക് പോകാൻ പറ്റുമോ?'), ('V', 'V', 'ഗായത്രീ, സാധനങ്ങളും മറ്റും കൈകാര്യം ചെയ്യാൻ ബുദ്ധിമുട്ടുകൾ ഉണ്ടാകില്ലേ?'), ('A', 'A', 'യാത്ര തുടങ്ങുന്നതിന് മുൻപ് ലഗ്ഗേജിന്റെ കാര്യം കൃത്യമായി പ്ലാൻ ചെയ്യണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും ചോദിച്ചറിഞ്ഞ് വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.')],
 'ലഗ്ഗേജ് കൂടി\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ട്രെയിൻ ഇറങ്ങി നേരെ പോകാമോ? ലഗ്ഗേജ് കൂടി പ്ലാൻ ചെയ്യേണ്ടതിന്റെ പ്രാധാന്യം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en="Got off the train and heading straight to the boat? Don't forget to plan for your luggage and travel details.",
 cap_mg='Train irangi nere pokamoo? Luggage koodi plan cheyyandi varum. Ivaryellam share cheyyu.')

