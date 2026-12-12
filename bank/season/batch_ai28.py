# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd126', 'winter_visitor', 'B', 'jetty', 'വിന്റർ സീസണിൽ യാത്ര ചെയ്യുമ്പോൾ\nറൂട്ടും സമയവും അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, പലർക്കും വിന്റർ സീസണിലെ യാത്രാ സമയം സംശയമാണ്.'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെയാണ് ഇത് കൃത്യമായി മനസ്സിലാക്കുക?'), ('A', 'A', 'ഓരോ ദിവസവും റൂട്ടും സമയവും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് രേഖാമൂലം വാങ്ങുക.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nവാങ്ങാൻ മറക്കരുത്', topics.CTAS['season'][0], theme='new',
 cap_ml='വിന്റർ സീസണിൽ യാത്ര ചെയ്യുമ്പോൾ റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിച്ചറിയുക. ഓരോ ബോട്ടിനും ഇത് വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ എഴുതി വാങ്ങി യാത്ര പ്ലാൻ ചെയ്യൂ.',
 cap_en='Winter season backwater trips need careful planning for routes and timings. Ask your operator on WhatsApp and get it in writing. Plan your trip wisely.',
 cap_mg='Winter seasonil yathra cheyyumbol route-um samayavum maaram. boat-ukal anusrichu ithu vyathyasappadum. whatsapp-il chodichu urappu varuthuka.')

duo('snd127', 'festival_seeker', 'B', 'canal', 'വള്ളംകളി ദിവസങ്ങളിൽ\nയാത്ര പോകുമ്പോൾ\nഈ കാര്യം അറിയാമോ?', [('A', 'wide', 'സുനിലേ, വള്ളംകളി ദിവസങ്ങളിൽ വലിയ തിരക്ക് അനുഭവപ്പെടാറുണ്ട്.'), ('V', 'V', 'പ്രിയേ, തീയതികളിൽ മാറ്റങ്ങൾ വരാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ആഗസ്റ്റിലെ നെഹ്റു ട്രോഫി തീയതി മാറാം.'), ('V', 'wide', 'പ്രഖ്യാപിച്ച തീയതികൾ നോക്കി മനസ്സിലാക്കുക.')],
 'വള്ളംകളി തീയതികൾ\nമുൻകൂട്ടി നോക്കുക', topics.CTAS['season'][1], theme='crm',
 cap_ml='വള്ളംകളി ദിവസങ്ങളിൽ യാത്ര പോകുമ്പോൾ തീയതികൾ പരിശോധിക്കുക. ഔദ്യോഗിക തീയതികൾ വർഷത്തിൽ മാറാറുണ്ട്. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Boat race dates can change depending on the year. Always check announced dates before planning your trip. Share this important update with others.',
 cap_mg='Vallamkali divasangalil yathra cheyyunnavar theeyathi urappu varuthuka. Nehru trophy theeyathi maaran sadhyathayundu. ee vivaram share cheyyoo.')

duo('snd128', 'summer_holiday', 'B', 'sunset', 'സമ്മർ അവധിക്ക് പോകുമ്പോൾ\nഎസി സമയം എങ്ങനെ\nക്രമീകരിക്കണം?', [('A', 'wide', 'ലിജോ, സമ്മർ സീസണിൽ എസി പ്രവർത്തിക്കുന്ന സമയം പലർക്കും സംശയമാണ്.'), ('V', 'V', 'രശ്മീ, എല്ലാ ഹൗസ്ബോട്ടുകളിലും ഇത് ഒരേപോലെയാണോ?'), ('A', 'A', 'ബോട്ടിന് അനുസരിച്ച് എസി സമയങ്ങൾ മാറാറുണ്ട്.'), ('V', 'wide', 'ആവശ്യമായ വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചറിയുക.')],
 'എസി സമയം\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='സമ്മർ അവധിക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ എസി സമയം ശ്രദ്ധിക്കുക. ഓരോ ബോട്ടിനും ഇത് വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ ചോദിച്ച് രേഖാമൂലം ഉറപ്പാക്കൂ.',
 cap_en='Summer holiday backwater trips need clear confirmation on AC hours. AC timings vary by boat and day. Always ask and get it in writing on WhatsApp.',
 cap_mg='Summer avadhikku pokumbol AC samayam vyathyasappadum. ella boat-ilum ithu poleyalla. whatsapp-il chodichu manassilakkuka.')

duo('snt129', 'long_weekend', 'A', 'balcony', '3 കാര്യം:\nലോങ് വീക്കൻഡ് യാത്രകളിൽ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'വിവേക്, ലോങ് വീക്കൻഡ് ദിവസങ്ങളിൽ വലിയ തിരക്ക് ഉണ്ടാകാറുണ്ട്.'), ('V', 'V', 'അമ്മൂ, എങ്ങനെയാണ് ഈ തിരക്ക് മുൻകൂട്ടി ഒഴിവാക്കുക?'), ('A', 'A', 'മുൻകൂട്ടി ബുക്ക് ചെയ്ത് റൂട്ട് ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങി വെയ്ക്കുക.')],
 'ലോങ് വീക്കൻഡ് യാത്ര\nഇങ്ങനെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='ലോങ് വീക്കൻഡ് ദിവസങ്ങളിൽ യാത്ര ചെയ്യുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. തിരക്ക് ഒഴിവാക്കാൻ മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക. വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ചുറപ്പുവരുത്തുക.',
 cap_en='Three key things to remember during long weekend backwater trips. Plan early to avoid rush and confirm all details in writing. Share this tip with friends.',
 cap_mg='Long weekend yathrayil sradhikkenda 3 karyangal ithaanu. thirakku ozhivakkan munkootti planning cheyyuka. vivarangal whatsapp-il vanguka.')

duo('snd131', 'monsoon_lover', 'A', 'homestay', 'മഴക്കാല യാത്രകളിൽ\nറൂട്ടും സമയവും\nമാറുമോ?', [('A', 'wide', 'ജോമോനേ, മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ റൂട്ട് മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ടീനേ, എങ്ങനെയാണ് ഇത് കൃത്യമായി മനസ്സിലാക്കുക?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും സാഹചര്യം അനുസരിച്ച് ഇത് വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'യാത്രാ റൂട്ട്\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ റൂട്ടും സമയവും മാറാം. കാലാവസ്ഥയും ബോട്ടിന്റെ നിയമങ്ങളും അനുസരിച്ചാണിത്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Monsoon backwater trips might have changes in routes and timings. Always check with your operator on WhatsApp. Send this video to your friend planning a trip.',
 cap_mg='Mazhakkalathu yathrayil route-um samayavum maram. ithu boat-ineyum sthalatheyum asrayichirikkunnu. ee reel unmayaaya oru kootukaranu anuppuka.')

