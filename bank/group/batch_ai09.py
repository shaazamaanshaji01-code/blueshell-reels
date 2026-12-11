# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd042', 'big_gang', 'B', 'houseboat', 'വലിയ ഗ്രൂപ്പിൽ ബോട്ട് മാറേണ്ടി വരുമോ?', [('A', 'wide', 'ബൈജൂ, കൂടുതൽ പേരുണ്ടെങ്കിൽ ഒരു ബോട്ട് മതിയോ?'), ('V', 'V', 'ലക്ഷ്മീ, അത് ഓരോ ബോട്ടിന്റെ ശേഷി അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'ആളുകൾ കൂടുന്നതനുസരിച്ച് രണ്ട് ബോട്ട് വേണ്ടിവരാം.'), ('V', 'wide', 'ആളെണ്ണം കൃത്യമായി പറഞ്ഞ് വാട്സാപ്പിൽ ഉറപ്പാക്കൂ.')],
 'ആളെണ്ണം മുൻകൂട്ടി പറയുക\nവ്യക്തത വരുത്തുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പായി യാത്ര പോകുമ്പോൾ ആളെണ്ണം ബോട്ടിന്റെ ശേഷിയുമായി ഒത്തുപോകുന്നുണ്ടോ എന്ന് പരിശോധിക്കുന്നത് നല്ലതാണ്. രണ്ട് ബോട്ട് ആവശ്യമായി വരുമോ എന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When traveling with a large group, check if the guest count matches the boat capacity. Ask in advance if two boats are needed. Send this to your travel group.',
 cap_mg='Valiya group aayi yatra pokumbol aalennam bottinte seshiyumaayi othupokunundo ennu parisodhikkunnathu nallathaanu. Randu boat aavasyamaayi varumo ennu munkooti chodichariyuka. Ee vivaram ningalude kootukarukalukku anachu kodukkoo.')

duo('grd044', 'bachelor_trip', 'B', 'canal', 'രാത്രി താമസത്തിന് റൂം എണ്ണം എങ്ങനെ?', [('A', 'wide', 'സുനിലേ, എല്ലാവർക്കും റൂം വേണമെങ്കിൽ എങ്ങനെ പ്ലാൻ ചെയ്യും?'), ('V', 'V', 'പ്രിയേ, ഓരോ ഹൗസ്ബോട്ടിലെയും ബെഡ്റൂം കണക്കുകൾ വ്യത്യാസമാണ്.'), ('A', 'A', 'ഗ്രൂപ്പ് വലുതാണെങ്കിൽ റൂം ലഭ്യത ചോദിച്ചറിയണം.'), ('V', 'wide', 'കൃത്യമായ വിവരം വാട്സാപ്പിൽ തന്നെ എഴുതി വാങ്ങുക.')],
 'റൂം എണ്ണം നോക്കുക\nഉറപ്പുവരുത്തുക', topics.CTAS['group'][0], theme='new',
 cap_ml='രാത്രി താമസത്തിനായി എത്ര ബെഡ്റൂം ലഭ്യമാണെന്ന് ബോട്ട് അനുസരിച്ച് മാറും. ഗ്രൂപ്പിലെ എല്ലാവർക്കും സൗകര്യപ്രദമാണോ എന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വിവരം ബാച്ചിലർ ഗ്രൂപ്പിലേക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='The number of bedrooms available for overnight stay varies by boat. Check in advance if it suits everyone in the group. Send this to your bachelor group.',
 cap_mg='Rathri thaamasathinaayi ethra bedroom labhyamaanennu boat anusarichu maarum. Grouppile ellaarkkum sowkaryapradamaanoonu munkooti chodichariyuka. Ee vivaram bachelor grouppilekku anachu kodukkoo.')

duo('grd045', 'office_friends', 'B', 'office', 'സംഗീതം വെക്കുന്നതിൽ എന്താണ് നിയമം?', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ഗ്രൂപ്പിൽ പാട്ട് വെക്കാൻ അനുവാദമുണ്ടോ?'), ('V', 'V', 'നേഹേ, ബോട്ട് അനുസരിച്ച് സംഗീത നിയമങ്ങൾ മാറാറുണ്ട്.'), ('A', 'A', 'പാട്ട് വെക്കുന്നതിനുള്ള നിബന്ധനകൾ ചോദിച്ചറിയണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ മുൻകൂട്ടി എഴുതി വാങ്ങുക.')],
 'നിയമങ്ങൾ അറിയുക\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ സംഗീതം ഉപയോഗിക്കുന്നതിനുള്ള നിയമങ്ങൾ ഓരോ ബോട്ട് അനുസരിച്ചും വ്യത്യാസപ്പെടാം. അതിനാൽ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇത് ചോദിച്ചറിയുക. ഈ വിവരം ഓഫീസിലെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Rules for playing music on houseboats vary depending on the boat. Always check these conditions beforehand. Send this to your office group.',
 cap_mg='Houseboatil sangeetham upayogikkunnatheeya niyamangal oro boat anusarichum vyathyasappedaam. Athinaal book cheyyunnatheea munpu thanne ithu chodichariyuka. Ee vivaram officele kootukarukku anachu kodukkoo.')
