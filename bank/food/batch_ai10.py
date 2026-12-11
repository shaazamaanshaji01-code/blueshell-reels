# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt047', 'kids_food', 'B', 'home', '3 കാര്യം: കുട്ടികളുടെ ഭക്ഷണത്തിൽ', [('A', 'wide', 'അരുണേ, കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണം.'), ('V', 'V', 'സ്നേഹേ, ഇത് ബോട്ടിൽ കിട്ടുമോ?'), ('A', 'A', 'മുൻകൂട്ടി പറഞ്ഞാൽ തയാറാക്കാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി വയ്ക്കുക.')],
 'കുട്ടികളുടെ ഫുഡ്\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='കുട്ടികൾക്കൊപ്പമുള്ള യാത്രകളിൽ ഭക്ഷണത്തിന്റെ കാര്യം മുൻകൂട്ടി സംസാരിക്കണം. എരിവില്ലാത്ത ഭക്ഷണങ്ങൾ ലഭിക്കാൻ വാട്സാപ്പിൽ മെനു ചോദിക്കുക. ഇത് യാത്ര കൂടുതൽ എളുപ്പമാക്കും.',
 cap_en='Talk about food in advance when traveling with kids. Ask for non-spicy food options on WhatsApp to make your trip easier.',
 cap_mg='Kuttikalkkoppamulla yathrakalil ഭക്ഷണത്തിന്റെ karayam munpu samsarikkanam. Erivillatha bhashanangal labhikkan WhatsAppil menu chodikkuka.')
