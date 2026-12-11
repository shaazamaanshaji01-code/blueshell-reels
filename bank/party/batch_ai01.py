# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd001', 'birthday', 'B', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ പ്ലാൻ,\nകേക്ക് എവിടെ കിട്ടും?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ ആഘോഷിക്കാൻ പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, കേക്കും ഡെക്കറേഷനും ആര് ചെയ്യും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് മുൻകൂട്ടി അറിയാം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'കൃത്യമായി ചോദിക്കുക,\nസമാധാനമായി ആഘോഷിക്കാം.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം എന്ന് അറിയാമോ? ഡെക്കറേഷനും കേക്കും ആര് ക്രമീകരിക്കും എന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്താണ് തോന്നുത്?',
 cap_en='Wondering how to plan a birthday on a houseboat? Always ask the operator in advance about arrangements and get details in writing. What are your thoughts on this?',
 cap_mg='Housboat-il birthday plan cheyyumpol entokke sredhikkanam? Arrangements aaru cheyyum ennu munkootti chodikkuka. Itha patti ningalkkulla abhiprayam entha?')

duo('ptd002', 'anniversary', 'B', 'canal', 'ആനിവേഴ്സറിക്ക് സർപ്രൈസ്,\nസമയം എപ്പോൾ?', [('A', 'wide', 'സുനിലേ, സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ സമയം പ്രധാനമാണ്.'), ('V', 'V', 'പ്രിയേ, യാത്രാവേളയിൽ ഇത് എങ്ങനെ നടപ്പാക്കും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് സംസാരിച്ച് സമയം നിശ്ചയിക്കാം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ഉറപ്പിച്ചു പറയുക.')],
 'സർപ്രൈസ് സമയം\nകൃത്യമായി ചോദിക്കുക.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ കൃത്യമായ സമയം വളരെ പ്രധാനമാണ്. ഓപ്പറേറ്ററോട് സംസാരിച്ച് കാര്യങ്ങൾ മുൻകൂട്ടി ഉറപ്പിക്കുക. നിങ്ങളുടെ അനുഭവം എന്താണ്?',
 cap_en='Planning an anniversary surprise needs precise timing on the water. Discuss the schedule with the operator beforehand. Have you tried this before?',
 cap_mg='Anniversary surprise plan cheyyumpol timing romba mukhyamanu. Operator-odu samsarichu karyangal urappikkuka. Ningalude anubhavm entha?')

duo('ptd003', 'proposal', 'B', 'sunset', 'വള്ളത്തിൽ പ്രൊപ്പോസ്,\nമൂഡ് എങ്ങനെ ശരിയാകും?', [('A', 'wide', 'ലിജോ, സൂര്യസ്തമയ സമയത്ത് പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'രശ്മീ, റൂട്ട് ആ സമയത്ത് എവിടെയായിരിക്കും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് സമയം മാറ്റാം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സൂര്യസ്തമയം കാണാൻ\nറൂട്ട് ചോദിക്കുക.', topics.CTAS['party'][0], theme='new',
 cap_ml='സൂര്യസ്തമയ സമയത്ത് പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർ റൂട്ടിനെക്കുറിച്ച് ചോദിച്ചു മനസ്സിലാക്കുക. ഓപ്പറേറ്ററോട് സംസാരിക്കുന്നത് വഴി കാര്യങ്ങൾ എളുപ്പമാകും. ഇത് ഉപകാരപ്രദമായി തോന്നിയോ?',
 cap_en='Want to propose during sunset on the backwaters? Check the route and timing with your operator in advance. Did you find this tip useful?',
 cap_mg='Sunset time-il propose cheyyan agrahikkunnavar route-um timing-um operator-odu chodikkuka. Ithu upayogapradamayi thonniyo?')

duo('ptd004', 'baby_shower', 'B', 'homestay', 'വളകാപ്പ് ആഘോഷം,\nസുരക്ഷ എങ്ങനെ?', [('A', 'wide', 'ജോമോനേ, കുടുംബത്തോടൊപ്പമുള്ള ആഘോഷങ്ങൾക്ക് സുരക്ഷ പ്രധാനം.'), ('V', 'V', 'ടീനേ, കുട്ടികൾക്കും മുതിർന്നവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ?'), ('A', 'A', 'എല്ലാവർക്കും ജാക്കറ്റ് ലഭ്യമെന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'സുരക്ഷയാണ് ഏറ്റവും പ്രധാനം.')],
 'സുരക്ഷ ഉറപ്പാക്കാൻ\nമുൻകരുതലുകൾ എടുക്കുക.', topics.CTAS['party'][0], theme='faq',
 cap_ml='കുടുംബത്തോടൊപ്പമുള്ള ആഘോഷങ്ങളിൽ സുരക്ഷയ്ക്കാണ് എപ്പോഴും മുൻഗണന നൽകേണ്ടത്. എല്ലാവർക്കും അനുയോജ്യമായ ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പുവരുത്തുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Prioritize safety during family celebrations on boats. Ensure everyone has access to proper life jackets. Share this awareness with others.',
 cap_mg='Family celebrations-il safety-kku munnഗണന nalkuka. Ellavarkkum life jacket undennu urappu varuthuka. Ithaoralukku send cheyyoo.')

duo('ptd005', 'reunion', 'A', 'jetty', 'കൂട്ടുകാരു ഒത്തുകൂടൽ,\nഅംഗങ്ങൾ എത്ര പേരാകാം?', [('A', 'wide', 'അജ്മലേ, സുഹൃത്തുക്കളുമൊത്തുള്ള യാത്രയിൽ ആൾക്കാരുടെ എണ്ണം കൂടാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിന്റെ ശേഷി എത്രയാണെന്ന് അറിയാമോ?'), ('A', 'A', 'അംഗങ്ങളുടെ പരിധി ഓപ്പറേറ്ററോട് ചോദിക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ബോട്ടിലെ അംഗങ്ങളുടെ പരിധി\nമുൻകൂട്ടി ചോദിക്കുക.', topics.CTAS['party'][0], theme='crm',
 cap_ml='സുഹൃത്തുക്കളുമൊത്ത് യാത്ര ചെയ്യുമ്പോൾ ബോട്ടിന്റെ അതിഥികളുടെ പരിധി എത്രയെന്ന് അറിഞ്ഞിരിക്കണം. ഓരോ ബോട്ടിനും ഇത് വ്യത്യാസപ്പെടാം. കൂട്ടുകാരോട് ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='Friend reunions on boats need careful planning about guest limits. This varies by boat. Share this info with your friends.',
 cap_mg='Friends-nodoppam yatra cheyyumpol guest limit-ne patti arinjirikkuka. Ee vivaram friends-nu send cheyyoo.')

duo('ptd006', 'birthday', 'B', 'balcony', 'പാർട്ടിക്ക് കയറുമ്പോൾ,\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ?', [('A', 'wide', 'വിവേക്, ആഘോഷങ്ങൾക്കിടയിൽ ഡെക്കിലെ സുരക്ഷ ഓർക്കണം.'), ('V', 'V', 'അമ്മൂ, കുട്ടികൾ അരികിൽ പോകാതെ നോക്കേണ്ടേ?'), ('A', 'A', 'എല്ലാവരും ഒപ്പമുള്ളവർ ശ്രദ്ധ പുലർത്തുക.'), ('V', 'wide', 'ലൈഫ് ജാക്കറ്റുകൾ ധരിക്കാൻ മറക്കരുത്.')],
 'ഡെക്കിൽ നിൽക്കുമ്പോൾ\nസുരക്ഷ ഉറപ്പാക്കുക.', topics.CTAS['party'][0], theme='new',
 cap_ml='പാർട്ടി മൂഡിൽ ഡെക്കിൽ നിൽക്കുമ്പോൾ കുട്ടികളുടെ സുരക്ഷ ഉറപ്പാക്കാൻ ശ്രദ്ധിക്കുക. ഒപ്പമുള്ള മുതിർന്നവർ ഇക്കാര്യത്തിൽ കരുതൽ കാട്ടണം. ഇത് ആർക്കാണ് ആവശ്യം എന്ന് ഓർത്തു നോക്കൂ?',
 cap_en='Ensure supervision near edges and upper decks during celebrations. Keep safety a priority. Who needs to see this right now?',
 cap_mg='Celebrations-il kids-ne sredhikkuka. Safety aanu mukhya urappu. Ithu arkkadapole thevaiyullathu ennu nokkuka.')

duo('ptt007', 'anniversary', 'A', 'houseboat', '3 കാര്യം:\nപാർട്ടിക്ക് ബോട്ട് എടുക്കുമ്പോൾ', [('A', 'wide', 'ബൈജൂ, ആഘോഷങ്ങൾക്കായി ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ മൂന്ന് കാര്യങ്ങളുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ആദ്യം ക്രമീകരണങ്ങളെക്കുറിച്ച് ചോദിച്ചറിയുക.'), ('A', 'A', 'രണ്ടാമത് സുരക്ഷാ മുൻകരുതലുകൾ ഉറപ്പാക്കുക.'), ('V', 'wide', 'മൂന്നാമത് എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ഈ മൂന്ന് കാര്യങ്ങൾ\nഓർമ്മയിൽ വെക്കുക.', topics.CTAS['party'][0], theme='tip',
 cap_ml='ആഘോഷങ്ങൾക്കായി ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ. ഡെക്കറേഷൻ, സുരക്ഷ, വാട്സാപ്പ് ഉറപ്പ് എന്നിവ ഒരിക്കലും മറക്കരുത്. ഈ ടിപ്പ് കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='3 essential things to keep in mind when planning a celebration trip. Ask about arrangements, safety, and get everything in writing. Send this to a friend.',
 cap_mg='3 karyangal celebration trip plan cheyyumpol sredhikkuka. Arrangements, safety, written confirmation. Ee tip oru friend-nu send cheyyoo.')

