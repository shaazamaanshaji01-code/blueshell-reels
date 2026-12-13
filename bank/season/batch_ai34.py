# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt163', 'festival_seeker', 'B', 'railway', '3 കാര്യം: സീസൺ സമയത്തെ ബോട്ട് യാത്ര', [('A', 'wide', 'ദിനേശേ, യാത്രയ്ക്ക് മുൻപ് തിരക്ക് അറിയുക.'), ('V', 'V', 'ഷീബേ, റൂട്ടും സമയവും ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'A', 'എസി സമയവും ബെഡ്റൂം വിവരങ്ങളും നോക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'ശരിയായ സമയം\nതിരഞ്ഞെടുക്കുക', topics.CTAS['season'][0], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ബോട്ട് യാത്ര പോകുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind when taking a boat trip during the season. Send this reel to friends planning a trip.',
 cap_mg='Season samayathu boat yatra pokumbol ee moonu karyangal sraddhikkuka. Yatra plan cheyyunna koottukarkku ee reel ayachu kodukkoo.')

