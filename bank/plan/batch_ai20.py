# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('plt101', 'train_arrival', 'B', 'railway', '3 കാര്യം:\nട്രെയിൻ വഴി വരുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'ദിനേശേ, റെയിൽവേ സ്റ്റേഷനിൽ എത്തിയാൽ ലഗ്ഗേജ് സൂക്ഷിക്കണം.'), ('V', 'V', 'ഷീബേ, ബോട്ടിലേക്ക് പുറപ്പെടും മുൻപ് സമയം നോക്കാറുണ്ടോ?'), ('A', 'A', 'യാത്രാ വിവരങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.')],
 'സമയവും ലഗ്ഗേജും നോക്കൂ\nവാട്സാപ്പിൽ വാങ്ങൂ', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ട്രെയിൻ വഴി വരുമ്പോൾ ലഗ്ഗേജും സമയവും മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക. ആവശ്യമായ വിവരങ്ങൾ ചോദിച്ചറിയൂ. ഈ ടിപ്പ് സഹായകരമായോ?',
 cap_en='Plan luggage and time in advance when coming by train. Ask for necessary details. Was this tip helpful?',
 cap_mg='Train vazhi varumbol luggage-um samayam munkootti plan cheyyuka. Vvarangal chodichariyuka. Indhe tip helpful ayirunno?')
