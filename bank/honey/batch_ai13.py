# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd063', 'newly_married', 'B', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ ഒരുമിച്ചുള്ള സമയം?', [('A', 'wide', 'ബൈജൂ, രണ്ടുപേർക്ക് മാത്രമുള്ള ബോട്ട് വേണം.'), ('V', 'V', 'ലക്ഷ്മീ, മറ്റുള്ളവർ കൂടെ കാണുമോ?'), ('A', 'A', 'ബോട്ടുകളുടെ എണ്ണം മാറാം, ചോദിക്കൂ.'), ('V', 'wide', 'എഴുതി വാട്സാപ്പിൽ ഉറപ്പിക്കുക.')],
 'സ്വകാര്യതയ്ക്കായി\nചോദിച്ചുറപ്പിക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്രകളിൽ പ്രൈവസി ഉറപ്പാക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ആപ്പിൽ ബുക്ക് ചെയ്യും മുൻപ് ഈ കാര്യം അറിയൂ. ഈ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want privacy on your honeymoon trip? Know what to ask before booking. Send this to a friend planning a trip.',
 cap_mg='Honeymoon yatrayil privacy kittan entokke cheyyanam? Appil book cheyyum munp ithu ariyoo. ee yatra plan cheyyunna koottukaranu ithu ayachu kodukkoo.')

duo('hnd066', 'nri_couple', 'A', 'balcony', 'മുറിയിലെ എസി പ്രവർത്തിക്കുന്ന സമയം?', [('A', 'wide', 'വിവേക്, മുറിയിൽ എസി എപ്പോൾ കിട്ടും?'), ('V', 'V', 'അമ്മൂ, സമയം എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും സമയം മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'എസി സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='മുറിയിലെ എസി എത്ര സമയം പ്രവർത്തിക്കും എന്ന് അറിയാമോ? ശ്രദ്ധിക്കേണ്ട ഒരു കാര്യം. ഈ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know how long the AC in the room works? Something important to note. Send this to a friend planning a trip.',
 cap_mg='Muriyile AC etra samayam pravartikkum ennu ariyamo? Sradhikkenda oru karyam. ee yatra plan cheyyunna koottukaranu ithu ayachu kodukkoo.')
