# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd354', 'winter_visitor', 'B', 'homestay', 'ഗൾഫ് അവധിക്ക് വരുമ്പോൾ  ആലപ്പുഴ യാത്ര', [('A', 'wide', 'ജോമോനേ, ഗൾഫ് സ്കൂൾ അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ കുടുംബത്തോടൊപ്പം ആലപ്പുഴ പോകാൻ നോക്കുകയാണ്.'), ('V', 'V', 'ടീനേ, നല്ല തീരുമാനമാണ്, ഈ സമയത്ത് തണുപ്പുള്ള കാലാവസ്ഥയായതുകൊണ്ട് യാത്ര ആസ്വദിക്കാൻ എളുപ്പമാണ്.'), ('A', 'A', 'പക്ഷേ ഈ സമയത്ത് തിരക്ക് കൂടുതലായിരിക്കുമല്ലോ?'), ('V', 'wide', 'അതെ, സ്കൂൾ അവധി ആയതുകൊണ്ട് നല്ല തിരക്ക് അനുഭവപ്പെടാം.'), ('V', 'V', 'അതുകൊണ്ട് താമസിയാതെ തന്നെ വാട്സാപ്പിൽ ബന്ധപ്പെട്ട് കാര്യങ്ങൾ ഉറപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ എന്റെ സഹോദരന് ഈ വിവരം അയച്ചു കൊടുക്കാം.')],
 'അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ\nഈ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഗൾഫ് സ്കൂൾ അവധിക്കാലത്ത് നാട്ടിൽ വരുമ്പോൾ കുടുംബത്തോടൊപ്പം ആലപ്പുഴയിലേക്ക് ഒരു യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who is planning a trip to Alleppey with family when coming home for Gulf school holidays.',
 cap_mg='Gulf school avadhikkalathu nattil varumbol kutumbathodoppam Alleppey-ilekku oru yathra plan cheyyunna ningalude suhruthinu ee video ayachu kodukku.')

