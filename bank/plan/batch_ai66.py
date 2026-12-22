# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld335', 'out_of_state', 'A', 'railway', 'തമിഴ്\u200cനാട് കർണാടക ആളുകൾ\nബോട്ടിലേക്ക് വരുമ്പോൾ', [('A', 'wide', 'ദിനേശേ, ബാംഗ്ലൂരിൽ നിന്ന് വരുന്നവർക്ക് ട്രെയിൻ ഇറങ്ങി നേരെ ബോട്ടിൽ കയറാമോ?'), ('V', 'V', 'ഷീബേ, റെയിൽവേ സ്റ്റേഷൻ അടുത്താണ്, പക്ഷെ ട്രെയിൻ വൈകാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അപ്പോൾ ബോട്ട് കാത്തിരിക്കില്ലേ?'), ('V', 'wide', 'ഇല്ല, ബോട്ട് സാധാരണ സമയത്തിന് പുറപ്പെടും. അതുകൊണ്ട് നേരത്തെ എത്താൻ പ്ലാൻ ചെയ്യണം.'), ('V', 'V', 'യാത്ര തുടങ്ങുന്നതിന് മുൻപ് വാട്സാപ്പിൽ ലൊക്കേഷനും സമയവും ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അറിയാതെ വന്നാൽ പണി കിട്ടും, ഞാൻ സമയം ചോദിക്കാം.')],
 'ട്രെയിൻ സമയം\nമുൻകൂട്ടി നോക്കുക', topics.CTAS['plan'][0], theme='new',
 cap_ml='കർണാടകയിൽ നിന്നോ തമിഴ്\u200cനാട്ടിൽ നിന്നോ ട്രെയിനിൽ ആലപ്പുഴയ്ക്ക് വരുമ്പോൾ സമയം കൃത്യമായി പ്ലാൻ ചെയ്യുക. ലൊക്കേഷൻ മുൻകൂട്ടി വാങ്ങുക. പ്ലാൻ ചെയ്യാൻ കൂടെയുണ്ട്.',
 cap_en="Coming from Karnataka or Tamil Nadu by train? Plan your arrival time carefully to match the boat's schedule. Need help planning?",
 cap_mg='Karnataka-il ninno Tamil Nadu-il ninno varunnavar samayam shradhikkanam. Location mumpu chodichu vaanganam. Plan cheyyan sahayikkam.')

