# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd206', 'festival_seeker', 'B', 'canal', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട് യാത്ര പോകാം', [('A', 'wide', 'സുനിലേ, ഓണം അവധിക്ക് തിരക്ക് കൂടുതലാണ്.'), ('V', 'V', 'പ്രിയേ, അന്ന് റൂട്ടുകൾ മാറുമോ?'), ('A', 'A', 'ആ സമയത്തെ വിവരങ്ങൾ ചോദിച്ചറിയുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കൂ.')],
 'ഓണം ആഘോഷങ്ങൾ\nകൂടുതൽ മനോഹരമാക്കാം.', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഓണം സമയത്ത് ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. റൂട്ടും സമയവും അന്നേ ദിവസം മാറിയേക്കാം. ഈ വിശേഷങ്ങൾ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to know when taking a houseboat during Onam. Routes and timings might change. Send this to your friend.',
 cap_mg='Onam samayathu houseboat yatra pokumbol sradhikenda karyangal. Routes and timings chodhichariyam. Send this to your friend.')

duo('snt209', 'long_weekend', 'A', 'balcony', '3 കാര്യം: സീസൺ യാത്രകളിൽ അറിയേണ്ടത്', [('A', 'wide', 'വിവേക്, റൂട്ടും സമയവും ഓരോ ദിവസവും മാറാം.'), ('V', 'V', 'അമ്മൂ, എസി പ്രവർത്തിക്കുന്ന സമയം ചോദിക്കുക.'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'സുരക്ഷിതമായി യാത്രകൾ ആസ്വദിക്കൂ.')],
 'കൃത്യമായ വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിച്ചറിയുക.', topics.CTAS['season'][1], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. റൂട്ടും സമയവും എഴുതി വാങ്ങാൻ മറക്കരുത്. ഈ ടിപ്പ് നിങ്ങളുടെ യാത്രാ കൂട്ടാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind during season trips. Get routes and timings in writing. Send this tip to your travel partner.',
 cap_mg='Season samayathu houseboat trip pokumbol ee 3 karyam sradhikkuka. Get details in writing. Send this tip to your travel partner.')

