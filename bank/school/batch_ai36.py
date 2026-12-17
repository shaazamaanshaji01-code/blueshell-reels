# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd161', 'pta_planner', 'B', 'home', 'സ്കൂൾ ട്രിപ്പ് ആര് പ്ലാൻ ചെയ്യും?', [('A', 'wide', 'അരുണേ, പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ആരെയാണ് ബന്ധപ്പെടേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, ഒരു പ്രധാന സംഘാടകൻ അല്ലെങ്കിൽ അധ്യാപകൻ മാത്രം ഒഫിഷ്യൽ ആയി സംസാരിക്കുക.'), ('A', 'A', 'പലരും മാറി മാറി വിളിച്ചാൽ പ്രശ്നമാണോ?'), ('V', 'wide', 'ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരേയൊരു കോൺടാക്റ്റ് വഴി കാര്യങ്ങൾ സംസാരിക്കുന്നതാണ് നല്ലത്.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ ഈ ട്രിപ്പിന്റെ കാര്യങ്ങൾ ഒറ്റയ്ക്ക് നോക്കിക്കോളാം.')],
 'ഒറ്റ കോൺടാക്റ്റ്\nവ്യക്തത ഉറപ്പ്', topics.CTAS['school'][0], theme='faq',
 cap_ml='പിടിഎ ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാൾ മാത്രം കോൺടാക്റ്റ് ആയി നിൽക്കുക. ഇത് ആശയക്കുഴപ്പം ഒഴിവാക്കും. ഈ റീൽ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep a single contact person when planning PTA trips to avoid confusion. Send this reel to that friend who plans trips.',
 cap_mg='PTA trip plan cheyyumbol oral mathram contact aayi nikkuka. Ithu confusion ozhivakkum. Ithu trip plan cheyyunna antha friend-nu ayachu kodukkuka.')

