# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd178', 'office_friends', 'B', 'office', 'ഓഫീസ് കൂട്ടായ്മയ്ക്ക് റൂമുകൾ എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, ഓഫീസിൽ നിന്ന് ഒരുപാട് പേർ വരുമ്പോൾ റൂം തികയാതെ വരാം.'), ('V', 'V', 'നേഹേ, എത്ര പേർക്ക് ഒരു ബോട്ട് ലഭിക്കും?'), ('A', 'A', 'ബെഡ്റൂം എണ്ണം ഓരോ ബോട്ടിനും മാറും.'), ('V', 'wide', 'കൃത്യമായ വിവരം വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'റൂം എണ്ണം\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് യാത്രകളിൽ ആളുകൾ കൂടുമ്പോൾ റൂം തികയാതെ വരാതിരിക്കാൻ ശ്രദ്ധിക്കുക. ബെഡ്റൂം എണ്ണം ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടും. ഇത് ഓഫീസിലെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When office colleagues travel, check the room count in advance. Bedroom limits vary by boat. Send this to your office buddy.',
 cap_mg='Office yathrakalil alukal koodumbol room thikathe varathirikkan shradhikkuka. Bedroom ennam oru boatinum vyathyasappadum. Ithu officile suhruthinu ayachu kodukkoo.')
