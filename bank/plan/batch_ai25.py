# plan: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld123', 'train_arrival', 'A', 'railway', 'ആലപ്പുഴ ട്രെയിൻ ഷെഡ് വൈകിയാൽ?', [('A', 'wide', 'ദിനേശേ, റെയിൽവേ സ്റ്റേഷനിൽ നിന്ന് ജെട്ടിക്ക് സമീപം എത്താൻ സമയം വേണം.'), ('V', 'V', 'ഷീബേ, ട്രെയിൻ വൈകിയാൽ ബോട്ടിൽ കാത്തിരിക്കുമോ?'), ('A', 'A', 'സ്റ്റേഷൻ എത്തിയ ശേഷം ബോട്ട്ഡ് വിവരങ്ങൾ ഉറപ്പാക്കൂ. വിശദാംശങ്ങൾ വാട്സ്ആപ്പിൽ ലഭിക്കുന്നു.'), ('V', 'wide', 'ലാഗ് സമയം കണക്കിലെടുത്ത് യാത്ര തീരുമാനിക്കൂ.')],
 'ട്രെയിൻ വൈകിയാൽ,\nവിവരങ്ങൾ ചോദിക്കൂ.', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷൻ ഉണ്ട്. ട്രെയിൻ വൈകിയാൽ ബോട്ട് യാത്ര സ്വാധീനിക്കപ്പെടാൻ സാധ്യതയുണ്ട്. സ്റ്റേഷൻ എത്തിയ ശേഷം ബോട്ട്ഡ് വിവരങ്ങൾ ഉറപ്പാക്കുന്നത് നല്ലതാണ്. നിങ്ങളുടെ ട്രെയിൻ ഷെഡ് ഫൈനൽ ആണോ?',
 cap_en='Alappuzha has a railway station. If the train is delayed, your boat trip might be affected. Confirm boat details after reaching the station. Is your train schedule final?',
 cap_mg='Alappuzha ra railway station undu. Train delay aavumbol boat trip affect aakam. Station eethiy shesham boat detail confirm cheyyam. Nee train schedule final ah?')

duo('plt128', 'airport_arrival', 'B', 'jetty', '3 കാര്യം: എയർപോർട്ട് എത്തിയ ശേഷം', [('A', 'wide', 'അജ്മലേ, 1. ലാൻഡിംഗ് ടൈം ശ്രദ്ധിക്കുക.'), ('V', 'V', 'ഫാത്തിമാ, 2. ലഗ്ഗേജ് ക്ലയറൻസ് സമയം പ്ലാൻ ചെയ്യുക.'), ('A', 'A', '3. ബോട്ട്ഡ് വിവരങ്ങൾ നേരത്തേ ചോദിക്കുക.'), ('V', 'wide', 'ഈ 3 ഘട്ടങ്ങൾ അവലോകനം ചെയ്യുക.')],
 'ലാൻഡിംഗ്, ലഗ്ഗേജ്, വിവരങ്ങൾ.\nഇത് ഏറ്റവും പ്രധാനം.', topics.CTAS['plan'][0], theme='tip',
 cap_ml='എയർപോർട്ട് എത്തിയ ശേഷം ഇത് ചെയ്യുക: 1. ലാൻഡിംഗ് ടൈം ശ്രദ്ധിക്കുക. 2. ലഗ്ഗേജ് ക്ലയറൻസ് സമയം പ്ലാൻ ചെയ്യുക. 3. ബോട്ട്ഡ് വിവരങ്ങൾ നേരത്തേ ചോദിക്കുക. നിങ്ങളുടെ ലാൻഡിംഗ് ടൈം എപ്പോഴാണ്?',
 cap_en='After landing at the airport: 1. Note your landing time. 2. Plan for luggage clearance time. 3. Ask for boat details in advance. What is your landing time?',
 cap_mg='Airport eethiy shesham idu cheyyu: 1. Landing time shradhikkuk. 2. Luggage clearance time plan cheyyuk. 3. Boat detail neraathe chodikku. Nee landing time eppozh?')

