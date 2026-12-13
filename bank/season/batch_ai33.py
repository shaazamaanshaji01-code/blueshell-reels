# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt161', 'summer_holiday', 'B', 'homestay', 'ഗൾഫ് സ്കൂൾ അവധിയിൽ നാട്ടിൽ വരുമ്പോൾ', [('A', 'wide', 'ജോമോനേ, അവധി ദിവസങ്ങളിൽ യാത്ര ചെയ്യാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'ടീനേ, എങ്ങനെയാണ് മികച്ച യാത്രാ പദ്ധതി തയ്യാറാക്കുന്നത്?'), ('A', 'A', 'ആവശ്യമായ കാര്യങ്ങൾ നേരത്തെ ചോദിക്കുക.'), ('V', 'wide', 'സമയം നഷ്ടപ്പെടുത്താതെ പ്ലാൻ ചെയ്യൂ.')],
 'അവധി യാത്രകൾ\nനേരത്തെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='ഗൾഫ് സ്കൂൾ അവധി കാലത്ത് നാട്ടിലെത്തി യാത്രകൾ പ്ലാൻ ചെയ്യുന്നവർ നിരവധിയാണ്. തിരക്കുള്ള ഈ സമയത്ത് ബോട്ട് വിവരങ്ങൾ നേരത്തെ തന്നെ ചോദിച്ചറിയുക. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.',
 cap_en='Many travelers plan backwater trips during Gulf school vacation periods. Since this is a busy time, check boat details well in advance. Get all important confirmations in writing.',
 cap_mg='Gulf school avadhi kaalathu naattilethi yathrakal plan cheyyunnavar niravadiyanu. Thirakkulla ee samayathu boat vivarangal neratthe thanne chodichariyuka. Ella karyangalum WhatsApp-il ezhuthi vanguka.')
