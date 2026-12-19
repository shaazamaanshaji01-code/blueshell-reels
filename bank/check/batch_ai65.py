# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd298', 'far_away_booker', 'A', 'home', 'ക്രൂയിസ് സമയം കുറഞ്ഞാൽ?', [('A', 'wide', 'അരുണേ, ബോട്ടിംഗ് സമയം പറഞ്ഞതിലും കുറഞ്ഞുപോയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, അത് യാത്രയ്ക്ക് മുൻപ് തന്നെ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'എങ്ങനെയാണ് കൃത്യമായ സമയം ഉറപ്പാക്കുന്നത്?'), ('V', 'wide', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('V', 'V', 'സമയം കുറഞ്ഞാൽ ചോദിക്കാൻ ഈ ചാറ്റ് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾത്തന്നെ സമയം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങാം.')],
 'കൃത്യമായ സമയം\nവാട്സാപ്പിൽ വാങ്ങി വെക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ബോട്ടിംഗ് സമയം കുറഞ്ഞുപോകാതിരിക്കാൻ ചെക്ക് ഇൻ സമയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.',
 cap_en='Get the exact cruising hours and check-in times in writing on WhatsApp to avoid any confusion later.',
 cap_mg='Boating samayam kuranjupokatirikkan check-in samayangal WhatsApp-il chodichu vanguka.')

