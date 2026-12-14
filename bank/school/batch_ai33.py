# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd148', 'ncc_nss', 'A', 'jetty', 'എൻസിസി ട്രിപ്പിന് അനുമതി വേണോ?', [('A', 'wide', 'അജ്മലേ, എൻസിസി ഗ്രൂപ്പായി ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'ഫാത്തിമാ, ആവശ്യമായ അനുമതി പത്രങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'സ്ഥാപനത്തിന്റെ നിയമപ്രകാരമുള്ള പെർമിഷൻ വേണം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഇത് നിർബന്ധമായും ഉറപ്പാക്കുക.')],
 'പെർമിഷൻ ലെറ്റർ\nഉറപ്പാക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='എൻസിസി ഗ്രൂപ്പുകൾ ബോട്ട് യാത്ര പോകുമ്പോൾ സ്ഥാപനം ആവശ്യപ്പെടുന്ന പെർമിഷൻ ലെറ്ററുകൾ കരുതുക. യാത്ര സുഖകരമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='When NCC groups go for a boat trip, keep the permission letters required by the institution. Ensure this before starting.',
 cap_mg='NCC groups boat trip-nu pokumbol institution theerumanikkunna permission letter karuthuka. Trip-nu munpu ithu urappu varuthuka.')

