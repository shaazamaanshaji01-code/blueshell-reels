# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd055', 'big_gang', 'B', 'jetty', 'വലിയ സംഘം യാത്ര പോകുമ്പോൾ?', [('A', 'wide', 'അജ്മലേ, വലിയ സംഘം പോകുമ്പോൾ ഒരു ബോട്ട് മതിയോ?'), ('V', 'V', 'ഫാത്തിമാ, ആളുകൾ കൂടിയാൽ എന്ത് ചെയ്യണം?'), ('A', 'A', 'എണ്ണം കൃത്യമായി ചോദിച്ച് ഉറപ്പാക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് നന്ന്.')],
 'ആളുകൾ മാറുമ്പോൾ\nഉടൻ ചോദിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘമായി പോകുമ്പോൾ ബോട്ടിൽ കയറാവുന്ന ആളുകളുടെ എണ്ണം ചോദിക്കണം. ഇത് ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെട്ടിരിക്കും. നിങ്ങളുടെ ഗ്രൂപ്പിന് അനുയോജ്യമായ ബോട്ട് കണ്ടെത്താൻ ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When traveling with a large group, always check the capacity limit. This varies by boat. Send this to someone planning a group trip.',
 cap_mg='Valiya sanghamayi pokumbol boatil kayravunna alukalude ennam chodikkanam. Ethu oru bottinum vyathyasappettirikkum. Ningalude groupinu anuroopyamya boat kandethan ithu ayachu kodukkoo.')

duo('grd057', 'bachelor_trip', 'A', 'canal', 'കൂട്ടുകാർ ഒന്നിച്ച് പോകുമ്പോൾ റൂം?', [('A', 'wide', 'സുനിലേ, രാത്രി താമസത്തിന് എത്ര റൂം വേണം?'), ('V', 'V', 'പ്രിയേ, ഗ്രൂപ്പ് വലുതായാൽ റൂം തികയുമോ?'), ('A', 'A', 'ബെഡ്റൂം കൗണ്ട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങുക.')],
 'റൂമുകളുടെ എണ്ണം\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['group'][0], theme='new',
 cap_ml='കൂട്ടുകാരുമായി രാത്രി തങ്ങുമ്പോൾ ബെഡ്റൂം കൗണ്ട് വളരെ പ്രധാനമാണ്. ബോട്ടുകൾക്ക് അനുസരിച്ച് ഇത് മാറും. ബാച്ചിലർ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When staying overnight with friends, the bedroom count is crucial. This changes depending on the boat. Send this to your travel group.',
 cap_mg='Koottukarumayi rathri thangumbol bedroom count valiya pradhanamanu. Bottukalkku anusarichu ethu maarum. Bachelor trip plan cheyyunna koottukarkku ithu ayachu kodukkoo.')

duo('grd059', 'big_gang', 'B', 'railway', 'വലിയ സംഘത്തിന് രണ്ട് ബോട്ട്?', [('A', 'wide', 'ദിനേശേ, വലിയ ഗ്രൂപ്പിന് രണ്ട് ബോട്ട് വേണോ?'), ('V', 'V', 'ഷീബേ, എങ്ങനെ ഇത് കോർഡിനേറ്റ് ചെയ്യും?'), ('A', 'A', 'ബോട്ട് ഓപ്പറേറ്ററോട് നേരിട്ട് ചോദിക്കൂ.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'രണ്ട് ബോട്ട് എങ്കിൽ\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘം യാത്ര പോകുമ്പോൾ രണ്ട് ബോട്ട് ആവശ്യമായി വന്നേക്കാം. ഇത് എങ്ങനെ കൈകാര്യം ചെയ്യണമെന്ന് ചോദിച്ചറിയണം. വലിയ ഗ്രൂപ്പായി യാത്ര പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Large groups might need two boats instead of one. Learn how to coordinate this by asking in advance. Send this to a friend who needs it.',
 cap_mg='Valiya sanghamayi yatra pokumbol randu boat avashyamayi vannekam. Ethu engane kaikaryam cheyyanamennu chodichariyanam. Valiya groupayi yatra pokunna suhruthinu ithu ayachu kodukkoo.')

duo('grd060', 'college_friends', 'A', 'park', 'കോളജ് കൂട്ടുകാർ യാത്ര പോകുമ്പോൾ?', [('A', 'wide', 'അനന്തു, ആളുകൾ കൂടുമ്പോൾ ബോട്ട് മാറുമോ?'), ('V', 'V', 'ഗായത്രീ, എല്ലാ കാര്യങ്ങളും മുൻകൂട്ടി ചോദിക്കൂ.'), ('A', 'A', 'എഴുതി വാങ്ങി സംശയങ്ങൾ തീർക്കൂ.'), ('V', 'wide', 'സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.')],
 'ഇത് കൂട്ടുകാർക്ക്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='കോളജ് കൂട്ടുകാർ ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട ചില കാര്യങ്ങളുണ്ട്. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to know when college friends plan a group trip. Send this to a friend starting a trip.',
 cap_mg='College koottukarkku group trip plan cheyyumbol arinjirikkenda sila karyangal undu. Ethu koottukarkku ayachu kodukkoo.')

