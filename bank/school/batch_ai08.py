# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct037', 'ncc_nss', 'B', 'park', '3 കാര്യം: എൻ.സി.സി. ട്രിപ്പിൽ സുരക്ഷ', [('A', 'wide', 'അനന്തു, വലിയ ഗ്രൂപ്പുകൾ യാത്ര ചെയ്യുമ്പോൾ'), ('V', 'V', 'ഗായത്രീ, സുരക്ഷ ഉറപ്പാക്കാൻ എന്തൊക്കെ വേണം?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണ്'), ('V', 'wide', 'ഡെക്കിൽ കുട്ടികൾ ശ്രദ്ധയോടെ ഇരിക്കണം')],
 'സുരക്ഷയാണ്\nഏറ്റവും പ്രധാനം', topics.CTAS['school'][0], theme='tip',
 cap_ml='എൻ.സി.സി അല്ലെങ്കിൽ എൻ.എസ്.എസ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ കുട്ടികളുടെ സുരക്ഷയ്ക്കായി ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.',
 cap_en='Keep these three safety points in mind while planning group trips for youth organizations.',
 cap_mg='NCC trip plan cheyyumbol sradhikkendaya mmoonnu karyangal inganeaanu. Ningal ithu sradhichaaro?')
