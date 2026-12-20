# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt311', 'first_family_trip', 'A', 'home', '3 കാര്യം:\nആദ്യ ഫാമിലി യാത്രയിൽ!', [('A', 'wide', 'അരുണേ, ആദ്യ ഫാമിലി യാത്രയിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ഒന്നാമത്, എല്ലാ യാത്രക്കാർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം പ്രത്യേകം ചോദിച്ചു വാങ്ങുക.'), ('V', 'V', 'മൂന്നാമത്, എസി സമയവും റൂട്ടും വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക.'), ('A', 'wide', 'ഇനി യാത്ര പ്ലാൻ ചെയ്യാൻ എളുപ്പമാണ്.')],
 'ആദ്യ ഫാമിലി യാത്ര\nപൂർണ്ണമായും സുരക്ഷിതമാക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ.',
 cap_en='Going on your first family houseboat trip? Here are 3 essential things to check before you confirm your booking.',
 cap_mg='Aadhyamayi kutumbathodoppam houseboat trip pokunavarkku arinjirikkenda 3 karyangal enthennanu nokku.')
