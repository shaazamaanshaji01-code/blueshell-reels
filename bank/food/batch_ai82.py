# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd381', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ ഫ്രൈ ബോട്ടിൽ ഉറപ്പ് കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, ബോട്ടിൽ കരിമീൻ ഫ്രൈ ഉറപ്പായും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, അങ്ങനെ ഉറപ്പ് പറയാൻ പറ്റില്ല. മെനു ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'എല്ലാ ദിവസവും ഒരേ മീൻ കിട്ടില്ലേ?'), ('V', 'wide', 'ഇല്ല, ലഭ്യത അനുസരിച്ചായിരിക്കും വിഭവങ്ങൾ തയ്യാറാക്കുന്നത്.'), ('V', 'V', 'ചിലപ്പോൾ കരിമീൻ ഉണ്ടാകണമെന്നില്ല.'), ('A', 'wide', 'ഞാൻ വാട്സാപ്പിൽ മെനു ചോദിച്ചു നോക്കാം.')],
 'കരിമീൻ ചോദിക്കുക\nഉറപ്പ് നൽകില്ല', topics.CTAS['food'][0], theme='new',
 cap_ml='കരിമീൻ ഇഷ്ടമാണോ? എല്ലാ ബോട്ടിലും ഒരേ മെനു ആകണമെന്നില്ല. ആവശ്യമായ വിഭവങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. കരിമീൻ ഫ്രൈ ബോട്ടിൽ ഉറപ്പ് കിട്ടുമോ?',
 cap_en='Love Karimeen? Menu varies by boat, so always ask beforehand.',
 cap_mg='Karimeen ishtamo? Ellaa boat-ilum ore menu aakanamennilla.')
