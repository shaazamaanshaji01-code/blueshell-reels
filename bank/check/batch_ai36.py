# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd146', 'first_booking', 'B', 'jetty', 'എസി രാത്രി മാത്രം ആണോ?', [('A', 'wide', 'അജ്മലേ, യാത്രയ്ക്ക് മുൻപ് ഇത് ചോദിക്കണം.'), ('V', 'V', 'ഫാത്തിമാ, എപ്പോഴൊക്കെ എസി പ്രവർത്തിക്കും?'), ('A', 'A', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി വെയ്ക്കുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം മുൻകൂട്ടി അറിയുക.')],
 'എസി സമയങ്ങൾ,\nഎഴുതി വാങ്ങുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='എസി രാത്രി മാത്രം ആണോ പ്രവർത്തിക്കുന്നത് എന്ന് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.',
 cap_en='Is AC working only at night? Ask these details before booking and get everything in writing on WhatsApp.',
 cap_mg='AC raathri maathram aano? Booking-nu munpu chodichu vaanguka.')

duo('ckd149', 'far_away_booker', 'B', 'home', 'ക്രൂയിസ് സമയം കുറഞ്ഞാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അരുണേ, പറഞ്ഞ സമയവും യാഥാർത്ഥ്യവും വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'സ്നേഹേ, എത്ര മണിക്കൂർ യാത്ര കിട്ടും?'), ('A', 'A', 'ടൈമിംഗ്സ് വാട്സാപ്പിൽ വാങ്ങി വെയ്ക്കുക.'), ('V', 'wide', 'സമയം കൃത്യമായി പാലിക്കുക.')],
 'യാത്രാ സമയം,\nഉറപ്പാക്കുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='ക്രൂയിസ് സമയം കുറഞ്ഞുപോയാൽ എന്ത് ചെയ്യും? യാത്രയ്ക്ക് മുൻപ് തന്നെ ടൈമിംഗ്സ് വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.',
 cap_en='What if the cruise duration is reduced? Get the exact timings on WhatsApp before starting the trip.',
 cap_mg='Cruise samayam kuranjaal? Munpe timings WhatsApp-il vaangi vekkuka.')
