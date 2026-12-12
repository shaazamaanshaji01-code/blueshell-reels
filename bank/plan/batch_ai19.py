# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld095', 'multi_day_kerala', 'B', 'homestay', '3 കാര്യം:\nയാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ\nഈ വിവരങ്ങൾ അറിയാമോ?', [('A', 'wide', 'ജോമോനേ, കേരള യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാനമായും മൂന്ന് കാര്യങ്ങൾ നോക്കണം.'), ('V', 'V', 'ടീനേ, റൂട്ടും എസി സമയവും എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?'), ('A', 'A', 'ഇവയെല്ലാം ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('V', 'wide', 'എല്ലാം ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'ചോദിച്ചറിയൂ\nഎല്ലാം ഉറപ്പാക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന മൂന്ന് കാര്യങ്ങൾ. വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ അറിവ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to know while planning your trip. Get all details confirmed via WhatsApp.',
 cap_mg='Trip plan cheyyumbol arinjirikkanulla 3 karyangal. Details WhatsApp-il confirm cheyyu.')
