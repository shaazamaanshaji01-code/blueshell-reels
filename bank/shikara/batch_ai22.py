# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd108', 'elders_short', 'B', 'veranda', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടോ യാത്രയിൽ?', [('A', 'wide', 'ബാലാ, കയറാനും ഇറങ്ങാനും പ്രയാസം തോന്നാറുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, മുതിർന്നവർക്ക് ഇത് ബുദ്ധിമുട്ടാകാം.'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ഉണ്ടെന്ന് നോക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി യാത്ര ചെയ്യാൻ ശ്രദ്ധിക്കുക.')],
 'മുതിർന്നവരുടെ സുരക്ഷ\nഏറ്റവും പ്രധാനം', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='കൂടെ മുതിർന്നവർ ഉണ്ടെങ്കിൽ ബോർഡിങ് സുരക്ഷിതമാണെന്ന് ഉറപ്പാക്കുക. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പുവരുത്തുക. ഈ അറിവ് പ്രയോജനപ്പെടുമോ?',
 cap_en='Ensure safe boarding when elders are travelling with you. Check if life jackets are available for everyone. Will this knowledge be useful?',
 cap_mg='Koode muthirndavar undengil boarding surakshithamanu ennu urappakkuka. Ellavarkkum life jacket undennu urappuvaruthuka. Ee arivu prayojanappedumo?')
