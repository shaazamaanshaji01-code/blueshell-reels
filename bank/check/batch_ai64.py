# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd293', 'online_booker', 'B', 'canal', 'യാത്രയിൽ എന്തൊക്കെ കിട്ടും?', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ട് യാത്രയിൽ എന്തൊക്കെയാണ് ഉൾപ്പെടുത്തിയിരിക്കുന്നത്?'), ('V', 'V', 'പ്രിയേ, ഭക്ഷണം, ക്രൂയിസ് സമയം, എസി സമയം എന്നിവ വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'ഇവയെല്ലാം എങ്ങനെ കൃത്യമായി അറിയാൻ കഴിയും?'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'വാഗ്ദാനങ്ങൾ വെബ്\u200dസൈറ്റിൽ കണ്ടാൽ മാത്രം പോരാ.'), ('A', 'wide', 'ഞാൻ എല്ലാം എഴുതി ചോദിച്ച് ഉറപ്പിക്കാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി ചോദിച്ചു വാങ്ങുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണവും മറ്റ് സേവനങ്ങളും എന്തൊക്കെയാണെന്ന് മുൻകൂട്ടി അറിയണം. വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് എപ്പോഴും സുരക്ഷിതമാണ്. ഈ വിവരം കൂട്ടുകാർക്ക് അയക്കൂ.',
 cap_en='Make sure you know what is included in your houseboat trip. Get everything confirmed in writing. Share this with your friends.',
 cap_mg='Houseboat trip-il enthenkilum include cheythittundo ennariyuka. Ellaam WhatsApp-il ezhuthi vaanguka. Ithu friends-nu share cheyyoo.')
