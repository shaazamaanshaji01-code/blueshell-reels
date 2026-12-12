# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd103', 'big_gang', 'B', 'houseboat', 'വലിയ സംഘത്തിന് ഒരു ബോട്ട്\nമതിയോ എന്ന് എങ്ങനെ\nഉറപ്പിക്കും?', [('A', 'wide', 'ബൈജൂ, വലിയ സംഘങ്ങൾ വരുമ്പോൾ സംശയം സ്വാഭാവികം.'), ('V', 'V', 'ലക്ഷ്മീ, ഒരു ബോട്ട് മതിയോ എന്ന് എങ്ങനെ അറിയും?'), ('A', 'A', 'ആളുകളുടെ എണ്ണത്തിനനുസരിച്ച് ബോട്ട് മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പുവരുത്തുക.')],
 'വലിയ സംഘമാണോ?\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘങ്ങൾ യാത്ര പോകുമ്പോൾ ആളുകളുടെ എണ്ണം കൃത്യമായി പറയുക. ഓരോ ബോട്ടിനും കയറാൻ കഴിയുന്ന ആളുകളുടെ പരിധി വ്യത്യസ്തമാണ്. ഇത് വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തത വരുത്തുക.',
 cap_en='Large groups should always confirm the guest limit per boat in advance. Capacities vary by boat and day. Get all details in writing on WhatsApp.',
 cap_mg='Valiya sangangal yatra pokumbol aalude ennam chothikkuka. Oru bottil ethra perennathu vyathyasapedum. Ithil samshayam undengil Whatsappil chothikkuka.')

duo('grd104', 'college_friends', 'A', 'jetty', 'കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ\nപാട്ട് വെക്കാൻ പറ്റുമോ?', [('A', 'wide', 'അജ്മലേ, കൂട്ടുകാർ ഒന്നിക്കുമ്പോൾ സംഗീതം വേണമല്ലോ.'), ('V', 'V', 'ഫാത്തിമാ, എന്നാൽ ഇത് എല്ലായിടത്തും അനുവദനീയമാണോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യാസങ്ങളുണ്ട്.'), ('V', 'wide', 'നിയമങ്ങൾ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിക്കുക.')],
 'പാട്ട് വേണമെങ്കിൽ\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='കോളജ് കൂട്ടുകാർ യാത്ര പോകുമ്പോൾ സംഗീതം വെക്കുന്നതിനെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇക്കാര്യം ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='College friends often ask about music rules on houseboats. Rules vary by boat and operator. Always check and get confirmation in writing.',
 cap_mg='College koottukar yatra pokumbol paatu vekkunnathu kurichu chothikkuka. Oru bottileum niyamangal vyathyasamanu. Munpu thanne ithu chothichu manassilakkuka.')

duo('grd105', 'office_friends', 'B', 'office', 'ഓഫീസ് കൂട്ടായ്മയ്ക്ക്\nറൂമുകൾ എങ്ങനെ\nക്രമീകരിക്കാം?', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് സുഹൃത്തുക്കൾ ഒന്നിച്ച് പോകുമ്പോൾ.'), ('V', 'V', 'നേഹേ, എത്ര റൂമുകൾ വേണമെന്ന് എങ്ങനെ കണക്കാക്കും?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ച് ബെഡ്റൂം എണ്ണം മാറും.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വാട്സാപ്പിൽ സംസാരിച്ചുറപ്പിക്കുക.')],
 'റൂമുകളുടെ എണ്ണം\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് കൂട്ടായ്മകൾ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബെഡ്റൂം എണ്ണം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. ആളുകളുടെ എണ്ണത്തിന് അനുസരിച്ച് റൂം ലഭ്യത മാറാം. ഇത് വാട്സാപ്പിൽ സംസാരിച്ച് ഉറപ്പിക്കുക.',
 cap_en='Office groups need to check bedroom counts carefully before confirming. Room availability changes by boat. Get confirmation in writing on WhatsApp.',
 cap_mg='Office koottaymakaL yatra plan cheyyumbol bedroom ennam chothikkuka. AaLude ennam anusarichu room labhyatha marum. Ithu Whatsappil samsarichu urappikkuka.')
