# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd039', 'big_gang', 'B', 'jetty', 'കൂടുതൽ ആളുകൾ വരുമ്പോൾ ബോട്ട് മാറുമോ?', [('A', 'wide', 'അജ്മലേ, വലിയ ഗ്രൂപ്പായി യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ'), ('V', 'V', 'ഫാത്തിമാ, ആളെണ്ണം കൂടിയാൽ ഒരു ബോട്ട് മതിയോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും കയറാൻ പറ്റുന്ന ആളുകളുടെ പരിധി മാറും.'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് ആളെണ്ണം കൃത്യമായി ചോദിച്ചുറപ്പിക്കുക.')],
 'ആളുകൾ കൂടുന്നതിന് മുൻപ്\nവ്യക്തത വരുത്തൂ സുഹൃത്തേ', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ ഗ്രൂപ്പായി പോകുമ്പോൾ ആളെണ്ണം വളരെ പ്രധാനമാണ്. ഓരോ ബോട്ടിന്റെയും ശേഷി വ്യത്യസ്തമാണ്. വാട്സാപ്പിൽ ഇത് ചോദിച്ചുറപ്പിക്കുക.\nഈ വിവരം നിങ്ങളുടെ കൂട്ടത്തിലെ യാത്ര പ്ലാൻ ചെയ്യുന്ന ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en='Group size limits vary by boat. Always ask before confirming.\nSend this to someone in your group planning the trip.',
 cap_mg='Valiya group ayi pokumbol aalennam mukhyamanu. WhatsApp-il chodichu urappikkuka.\nSend this to your friend planning the trip.')

duo('grd041', 'office_friends', 'A', 'office', 'ഗ്രൂപ്പ് യാത്രയിൽ റൂം എണ്ണം എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് സുഹൃത്തുക്കൾ ഒന്നിച്ച് യാത്ര പോകുമ്പോൾ'), ('V', 'V', 'നേഹേ, രാത്രി താമസത്തിന് എത്ര റൂം ആവശ്യമുണ്ട്?'), ('A', 'A', 'ഓരോ ബോറ്റിലെയും ബെഡ്റൂം കൗണ്ട് വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'അതുകൊണ്ട് റൂം വിവരം മുൻകൂട്ടി ചോദിച്ചറിയുക.')],
 'റൂമുകളുടെ എണ്ണം അറിഞ്ഞുമാത്രം\nയാത്ര പ്ലാൻ ചെയ്യുക', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് ഗ്രൂപ്പായി പോകുമ്പോൾ ബെഡ്റൂം എണ്ണം വളരെ പ്രധാനമാണ്. ഇത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.\nഈ വിവരം ഒഫീസിലെ ഗ്രൂപ്പ് ലീഡർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Bedroom counts vary for overnight stays. Always check beforehand.\nSend this to your office group leader.',
 cap_mg='Office group ayi pokumbol bedroom ennam mukhyaamanu. Munkootti chodichariyyuka.\nSend this to your office group leader.')
