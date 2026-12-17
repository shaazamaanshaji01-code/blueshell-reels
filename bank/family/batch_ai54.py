# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd236', 'kids_small', 'B', 'houseboat', 'കുട്ടികൾക്ക് എസി സമയം മാറുമോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് ഹൗസ്ബോട്ടിലെ എസി സമയം മാറുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ ബോട്ടിന്റെയും നയത്തിനനുസരിച്ച് എസി സമയം വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'അപ്പോൾ നമ്മൾ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എസി പ്രവർത്തിക്കുന്ന സമയം ചോദിക്കണം.'), ('V', 'V', 'അത് വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഞാൻ ഇതുപോലെ ഡീറ്റെയിൽസ് ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'എസി സമയം മുൻകൂട്ടി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിലെ എസി പ്രവർത്തിക്കുന്ന സമയം ബോട്ട് അനുസരിച്ച് മാറും. കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ ഇത് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക.',
 cap_en='AC operating hours on Alleppey houseboats vary by boat. Check and confirm them on WhatsApp for the kids.',
 cap_mg='AC working hours boat-inanusarichu marum. Kuttikumayi pokumbol idhu whatsapp-il chodhichu ഉറപ്പുവരുത്തുക.')
