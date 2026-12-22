# family: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt360', 'first_family_trip', 'A', 'home', '3 കാര്യം: കുടുംബ യാത്രയ്ക്ക് മുൻപ്!', [('A', 'wide', 'അരുണേ, ആദ്യമായി കുടുംബവുമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'സ്നേഹേ, പ്രധാനമായും 3 കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്ന്, ബോർഡിംഗ് സമയവും റൂട്ടും. രണ്ട്, ഭക്ഷണ രീതിയും സമയവും.'), ('V', 'V', 'മൂന്ന്, എല്ലാവർക്കും ആവശ്യമായ ലൈഫ് ജാക്കറ്റ് ലഭ്യത.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്താം.')],
 'കുടുംബ യാത്രകൾക്ക്\n3 കാര്യങ്ങൾ ഉറപ്പാക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റുകൾ എന്നിവ മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പാക്കുക. വിവരങ്ങൾ അറിയാൻ FAMILY എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things to ask before booking your Alleppey houseboat trip with family: route, meal timings, and life jackets. Comment FAMILY for tips.',
 cap_mg='Family trip-nu munpu ee 3 karyangal chodichu urappaakkuka. Houseboat tips-nu FAMILY ennu comment cheyyuu.')

