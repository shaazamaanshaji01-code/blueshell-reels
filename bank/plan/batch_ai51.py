# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld252', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ വൈകിയാൽ ബോട്ടിൽ കയറാൻ പറ്റുമോ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ വൈകിയാൽ ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ഷീബേ, ചെക്ക്-ഇൻ സമയത്തെ ബാധിക്കും, ഉടൻ വിളിച്ചറിയിക്കുക.'), ('A', 'A', 'സ്റ്റേഷനിൽ നിന്ന് ജെട്ടിയിലേക്ക് എത്ര ദൂരമുണ്ട്?'), ('V', 'wide', 'ആലപ്പുഴ സ്റ്റേഷനിൽ നിന്ന് റോഡ് മാർഗം വേണം പോകാൻ.'), ('V', 'V', 'യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ടൈം ഗ്യാപ്പ് ഇടുക.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ സമയം മുൻകൂട്ടി നോക്കാം.')],
 'സമയം ശ്രദ്ധിക്കുക\nയാത്ര മുടങ്ങാതെ നോക്കാം', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ വൈകിയാൽ ആലപ്പുഴ ബോട്ട് യാത്രയെ എങ്ങനെ ബാധിക്കും എന്ന് നോക്കാം.',
 cap_en='How train delays can affect your Alleppey boat trip schedule.',
 cap_mg='Train vayakaayaal Alleppey boat yathraye engane baadhikkum ennu nokkaam.')
