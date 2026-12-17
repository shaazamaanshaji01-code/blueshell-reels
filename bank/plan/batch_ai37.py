# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld181', 'nri_family', 'B', 'canal', 'ബോട്ട് ബുക്കിംഗിന് മുൻപ് ഈ 3 കാര്യം', [('A', 'wide', 'സുനിലേ, ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് പ്രധാനമായും അറിയേണ്ട മൂന്ന് കാര്യങ്ങൾ ഏവ?'), ('V', 'V', 'പ്രിയേ, ഒന്ന്, ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ എല്ലാ ബോട്ടിലും ഒരുപോലെയല്ല.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'രണ്ട്, എസി പ്രവർത്തിക്കുന്ന സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'V', 'മൂന്ന്, റൂട്ടും ബെഡ്റൂം വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇനി മുതൽ ബുക്കിംഗിന് മുൻപ് ഉറപ്പായും നോക്കാം.')],
 'മൂന്ന് കാര്യങ്ങൾ ചോദിക്കുക\nഎഴുതി വാങ്ങി ഉറപ്പാക്കുക', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. ചെക്ക് ഇൻ സമയം, എസി സമയം എന്നിവ ചോദിക്കുക. ഈ വിവരം എല്ലാവർക്കും ഷെയർ ചെയ്യൂ.',
 cap_en='Three things to know before booking a boat. Check in times, AC hours, and getting things in writing. Share this post.',
 cap_mg='Boat book cheyyunnathu munpu arinjirikkenda moonnu karyangal. Check in samayam, AC samayam enniva chodikkuka. Ee vivaram ellarkkum share cheyyoo.')

