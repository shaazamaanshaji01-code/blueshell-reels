# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd055', 'day_trip', 'A', 'canal', 'ഒരു ദിവസം മുഴുവൻ കായലിലാണോ?', [('A', 'wide', 'സുനിലേ, വലിയ യാത്രാ പ്ലാനുകൾ പലപ്പോഴും ആശയക്കുഴപ്പം ഉണ്ടാക്കാറുണ്ട്.'), ('V', 'V', 'പ്രിയേ, എവിടെയെല്ലാം പോകുമെന്ന് മുൻകൂട്ടി അറിയേണ്ടേ?'), ('A', 'A', 'റൂട്ടും സമയവും ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങി ഉറപ്പാക്കുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ഒരു ദിവസം മുഴുവൻ കായലിൽ ചുറ്റിക്കറങ്ങുമ്പോൾ റൂട്ടുകളെക്കുറിച്ച് ചോദിക്കുക. വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ യാത്രകൾ എങ്ങനെയാണ്?',
 cap_en='Ask about routes when planning a full day. Get details in writing on WhatsApp. How do you plan your trips?',
 cap_mg='Oru divasam muzhuvan kayalil chuttikkarangumbol route-ukaleppatti chodikkukal. Vivarangal WhatsApp-il ezhuthi vangaan marakkarathu. Ningalude yathrakal enganeyaanu?')
