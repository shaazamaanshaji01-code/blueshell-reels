# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd151', 'veg_family', 'A', 'veranda', 'ഞങ്ങൾ വെജാണ്. ബോട്ടിൽ ഫുഡ് കിട്ടുമോ?', [('A', 'wide', 'ബാലാ, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമാണോ ആവശ്യം?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടിലും ഇത് കിട്ടുമോ?'), ('A', 'A', 'മുൻകൂട്ടി പറഞ്ഞാൽ ഒരുക്കാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിക്കുന്നത് നന്ന്.')],
 'വെജ് ഫുഡ്\nഉറപ്പാക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫുഡ് ചോദിക്കാൻ മറക്കരുത്. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുക. ഇത് വെജ് ഫ്രണ്ടിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Vegetarian families must confirm their meal preferences on WhatsApp before an Alleppey houseboat trip. Send this to your veg friend.',
 cap_mg='Veg family alleppey boatil pokumbo food chothichariyanam.ee reel veg aaya frndnu aykku.')

