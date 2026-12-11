# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd013', 'winter_visitor', 'B', 'jetty', 'ജട്ടியில் എത്തുമ്പോൾ സമയം മാറുമോ?', [('A', 'wide', 'അജ്മലേ, അവധി ദിവസങ്ങളിൽ ജെട്ടികളിൽ തിരക്ക് കൂടാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, അതുകൊണ്ട് സമയം മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'റൂട്ടും സമയവും ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക.')],
 'സമയം ചോദിച്ചു\nഉറപ്പുവരുത്തുക.', topics.CTAS['season'][0], theme='crm',
 cap_ml='അവധി ദിവസങ്ങളിൽ ജെട്ടികളിൽ എത്തുമ്പോൾ സമയം മാറാൻ സാധ്യതയുണ്ട്. ഓരോ ബോട്ടിന്റെയും റൂട്ടും സമയവും ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Timings may change on holidays due to rush at jetties. Confirm routes and timings for each boat. Get it in writing on WhatsApp.',
 cap_mg='Avadhi divasangalil jettikalil ethumbol samayam maran sadhyatund. Oru boatinteyum rootum samayamum chodichu manassilakkuka. WhatsAppil ezhuthi vanguka.')

duo('snd014', 'festival_seeker', 'A', 'houseboat', 'വള്ളംകളി കാണാൻ തീയതി മാറാറുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, നെഹ്റു ട്രോഫി വള്ളംകളി തീയതി മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഈ വർഷത്തെ തീയതി കൃത്യമായി അറിയാമോ?'), ('A', 'A', 'ഔദ്യോഗിക അറിയിപ്പ് നോക്കി തീയതി ഉറപ്പാക്കുക.'), ('V', 'wide', 'മാറിയ തീയതികൾ പിന്നീട് പ്രഖ്യാപിക്കാറുണ്ട്.')],
 'തീയതി കൃത്യമായി\nപരിശോധിക്കുക.', topics.CTAS['season'][0], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി തീയതി ചില വർഷങ്ങളിൽ മാറാൻ സാധ്യതയുണ്ട്. ഔദ്യോഗിക വെബ്സൈറ്റ് വഴി കൃത്യമായ തീയതി പരിശോധിക്കുക. ഈ റീൽ വള്ളംകളി കാണാൻ പോകുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Nehru Trophy boat race dates can change in some years. Always check the official website for the exact date. Send this reel to friends who love boat races.',
 cap_mg='Nehru Trophy vallamkali theeyati chila varshangalil maran sadhyatund. ഔദ്യോഗിക website vazhi krithyaya theeyati parishodhikkuka. Send this reel to someone who is planning to watch the boat race.')

duo('snt016', 'long_weekend', 'A', 'balcony', '3 കാര്യം: അവധി ദിവസത്തെ യാത്ര', [('A', 'wide', 'വിവേക്, അവധി ദിവസങ്ങളിൽ യാത്ര ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അമ്മൂ, റൂട്ടും സമയവും എസി സമയവും മാറാം.'), ('A', 'A', 'ഇതെല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'സുരക്ഷയ്ക്കായി ലൈഫ് ജാക്കറ്റ് നിർബന്ധമായും ഇടുക.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nഉറപ്പാക്കുക.', topics.CTAS['season'][0], theme='tip',
 cap_ml='അവധി ദിവസങ്ങളിൽ യാത്ര ചെയ്യുമ്പോൾ 3 പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. റൂട്ട്, എസി സമയം, മറ്റ് വിവരങ്ങൾ എന്നിവ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. സുരക്ഷാ മുൻകരുതലുകൾ എടുക്കുക.',
 cap_en='Keep these 3 things in mind when traveling on long weekends. Get routes, AC hours, and other details in writing on WhatsApp. Take safety precautions.',
 cap_mg='Avadhi divasangalil yatra cheyumbol 3 pradhana karyangal shraddikkuka. Root, AC samayam, matta vivarangal enniva WhatsAppil chodichu vanguka. Suraksha munkaruthalukal edukkuka.')

duo('snd018', 'festival_seeker', 'A', 'canal', 'വള്ളംകളി ദിവസത്തെ തിരക്ക് അറിയാമോ?', [('A', 'wide', 'സുനിലേ, വള്ളംകളി ദിവസങ്ങളിൽ കായലിൽ വലിയ തിരക്കായിരിക്കും.'), ('V', 'V', 'പ്രിയേ, ഈ സമയത്ത് യാത്രാ സമയം മാറുമോ?'), ('A', 'A', 'ബോട്ട് യാത്രയുടെ സമയവും റൂട്ടും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'തിരക്കുള്ള ദിവസങ്ങളിൽ\nജാഗ്രത പാലിക്കുക.', topics.CTAS['season'][0], theme='new',
 cap_ml='വള്ളംകളി ദിവസങ്ങളിൽ കായലിൽ കനത്ത തിരക്ക് അനുഭവപ്പെടാം. സമയത്തിലും റൂട്ടിലും മാറ്റങ്ങൾ വരാൻ സാധ്യതയുണ്ട്. ഈ റീൽ വള്ളംകളി കാണാൻ പോകുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Expect heavy rush in the backwaters during boat race days. Timings and routes are subject to change. Send this reel to a friend planning to attend the boat race.',
 cap_mg='Vallamkali divasangalil kayalil kanatha thirakku anubhavappedaam. Samayathum rootilum mattangal varan sadhyatund. Send this reel to your friend who is planning for the boat race trip.')

