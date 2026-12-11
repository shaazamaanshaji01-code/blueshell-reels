# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd063', 'office_friends', 'A', 'office', 'ഓഫീസ് കൂട്ടായ്മയ്ക്ക് എസി സമയം എത്ര?', [('A', 'wide', 'രാഹുലേ, എസി പ്രവർത്തിക്കുന്ന സമയം എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('V', 'V', 'നേഹേ, അത് ഓരോ ബോട്ടിനെയും ആശ്രയിച്ച് മാറാറുണ്ടോ?'), ('A', 'A', 'സമയം എത്രയെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കൂ.')],
 'എസി സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് യാത്രകളിൽ എസി സമയത്തെക്കുറിച്ച് കൃത്യമായ ധാരണ വേണം. ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യാസമുണ്ടാകാം. സഹപ്രവർത്തകർക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Clear understanding of AC time is needed for office trips. This can vary for each boat. Send this reel to your colleagues.',
 cap_mg='Office yatrakalil AC samayathekkurichu kruthyaya dharana venum. Oro botinum ithil vyathyasamundakam. Sahapravarthakarkku ee reel ayachu kodukku.')

duo('grd065', 'girls_trip', 'A', 'balcony', 'പെൺകുട്ടികളുടെ യാത്രയിൽ റൂമുകൾ എങ്ങനെ?', [('A', 'wide', 'വിവേക്, രാത്രി താമസത്തിന് എത്ര റൂം ആവശ്യമായി വരും?'), ('V', 'V', 'അമ്മൂ, അത് അംഗങ്ങളുടെ എണ്ണത്തിനനുസരിച്ച് മാറുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും റൂം സൗകര്യം ചോദിച്ചറിയുക.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ ചാറ്റിൽ എഴുതി വാങ്ങുക.')],
 'റൂം വിവരങ്ങൾ\nചാറ്റിൽ ചോദിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='പെൺകുട്ടികളുടെ സംഘം യാത്ര പോകുമ്പോൾ റൂമുകളുടെ വിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക. സുരക്ഷിതമായ യാത്രയ്ക്ക് ഇത് ആവശ്യമാണ്. ഗ്രൂപ്പിലുള്ളവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask for room details in advance when girls travel in groups. This is needed for a safe trip. Send this to group members.',
 cap_mg='Penkuttikalude sangham yatra pokumbol roomkalude vivarangal munkootty chodikkuka. Surakshithamaya yatraykku ithu avasyamanu. Groupilullavarkku ithu ayachu kodukku.')
