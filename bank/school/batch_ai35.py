# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd154', 'school_teacher', 'B', 'classroom', 'സ്കൂൾ ട്രിപ്പ്-നു ലൈഫ് ജാക്കറ്റ് വേണോ?', [('A', 'wide', 'ആദർശേ, സ്കൂൾ ട്രിപ്പിൽ കുട്ടികൾക്ക് ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും വേണോ?'), ('V', 'V', 'നിമ്മീ, തീർച്ചയായും, ബോട്ട് യാത്രയിൽ എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണ്.'), ('A', 'A', 'കുട്ടികളുടെ സൈസ് കിട്ടുമോ?'), ('V', 'wide', 'അത് ബോട്ടുമായി സംസാരിച്ച് ഉറപ്പാക്കണം.'), ('V', 'V', 'എല്ലാ കുട്ടികൾക്കും കറക്റ്റ് സൈസ് ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'ശരി, ഇത് ഞാൻ വാട്സാപ്പിൽ ചോദിച്ച് എഴുതിയെടുക്കാം.')],
 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്\nസുരക്ഷിത യാത്ര', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ട്രിപ്പിൽ സുരക്ഷ വളരെ പ്രധാനമാണ്. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Student safety on trips is important. Ensure life jackets for everyone. Share this with your friends.',
 cap_mg='School trip-il safety romba mukhyam aanu. Ellarkum life jacket undennu urappakkuka. Friends-nu send cheyyu.')
