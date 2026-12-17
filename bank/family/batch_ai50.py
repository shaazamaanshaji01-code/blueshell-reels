# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd215', 'kids_small', 'A', 'veranda', 'കുട്ടികളുമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ\nഈ 3 കാര്യങ്ങൾ ചോദിച്ചോ?', [('A', 'wide', 'ബാലാ, കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ സുരക്ഷിതമാണോ എന്ന് പേടിയുണ്ട്.'), ('V', 'V', 'ശാന്തേ, പേടി വേണ്ട, പക്ഷെ കുട്ടികൾക്കുള്ള ലൈഫ് ജാക്കറ്റ് ബോട്ടിലുണ്ടോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും കുട്ടികളുടെ സൈസ് ലൈഫ് ജാക്കറ്റ് കാണുമോ?'), ('V', 'wide', 'ഇല്ല, അതുകൊണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ കുട്ടികളുടെ എണ്ണവും സൈസും പറയണം.'), ('V', 'V', 'മുകളിലത്തെ ഡെക്കിലും വശങ്ങളിലും കുട്ടികൾ നിൽക്കുമ്പോൾ കൂടെ ഒരാൾ വേണം.'), ('A', 'wide', 'ശരിയാണ്, ഇത് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കാം.')],
 'കുട്ടികളുടെ സുരക്ഷയ്ക്ക്\nലൈഫ് ജാക്കറ്റ് ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര കുട്ടികളുമായി പ്ലാൻ ചെയ്യുകയാണോ? കുട്ടികളുടെ ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുന്നത് എങ്ങനെ? യാത്രയ്ക്ക് മുൻപ് ചോദിക്കേണ്ട കാര്യങ്ങൾ ഇതാ.',
 cap_en='Planning an Alleppey houseboat trip with kids? Here is how to ensure their safety. Ask about life jackets before you book.',
 cap_mg="Kuttikalumayi houseboat yaathra plan cheyyukayaano? Safety urappaakkan ee karyangal chodikkoo. Have you asked for kids' life jackets?")

duo('fmd216', 'elders_trip', 'B', 'jetty', 'പ്രായമായവർക്ക് ജെട്ടിയിൽ നിന്നും\nബോട്ടിലേക്ക് കയറാൻ എളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിയെയും കൂട്ടി ഹൗസ്ബോട്ട് വരാനുണ്ട്, ബോട്ട് കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗാപ് ചിലപ്പോൾ പ്രായമായവർക്ക് പ്രയാസമാകും.'), ('A', 'A', 'അതിന് എന്തെങ്കിലും സഹായം അവിടെ കിട്ടുമോ?'), ('V', 'wide', 'ബോർഡിംഗ് സമയത്ത് സ്റ്റെപ്പുകൾ ഉണ്ടോ എന്നും സഹായം കിട്ടുമോ എന്നും ചോദിക്കണം.'), ('V', 'V', 'അതുപോലെ മുറികളിലേക്കും ടോയ്ലറ്റിലേക്കും തടസ്സമില്ലാതെ പോകാൻ പറ്റുമോ എന്ന് നോക്കണം.'), ('A', 'wide', 'എങ്കിൽ ഇതൊക്കെ വാട്സാപ്പിൽ ചോദിച്ച് കൺഫേം ചെയ്തിട്ട് വരാം.')],
 'മുതിർന്നവരുടെ യാത്ര\nകൂടുതൽ എളുപ്പമാക്കാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവരുമായി ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര വരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബോർഡിംഗ് സൗകര്യങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കൂ.',
 cap_en='Is boarding a houseboat easy for elders? Check about the gap between the jetty and the boat before your trip.',
 cap_mg='Elders-u boarding easy aano? Alleppey houseboat trip-nu munpu ee karyangal chodikkaam. Do you check this before booking?')

duo('fmd219', 'joint_family', 'B', 'balcony', 'വലിയ കുടുംബമാണോ?\nഎല്ലാവർക്കും ഒരേ ബോട്ട് കിട്ടുമോ?', [('A', 'wide', 'വിവേക്, ഞങ്ങൾ പത്തു പന്ത്രണ്ട് പേരുണ്ട്, എല്ലാവർക്കും ഒരേ ഹൗസ്ബോട്ടിൽ പോകാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, പറ്റും, മുറികളുടെ എണ്ണവും ആൾക്കാരുടെ എണ്ണവും മുൻകൂട്ടി പറയണം.'), ('A', 'A', 'എത്ര മുറികളുള്ള ബോട്ട് വേണമെന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും കയറാവുന്ന ആളുകളുടെ എണ്ണത്തിൽ മാറ്റമുണ്ടാകും.'), ('V', 'V', 'റൂട്ട്, സമയം, ആകെ എത്ര പേർക്ക് കയറാം എന്നിവ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, ഗ്രൂപ്പ് യാത്രയാകുമ്പോൾ ഇത് നേരത്തെ തീരുമാനിക്കാം.')],
 'ഗ്രൂപ്പ് യാത്രകൾക്ക്\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='വലിയ കുടുംബവുമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബോട്ടിലെ സൗകര്യങ്ങൾ നേരത്തെ ചോദിച്ചറിയൂ.',
 cap_en='Planning a houseboat trip for a large family? Check the guest limits and bedroom availability before you book.',
 cap_mg='Valiya kudumbathinu oru boat mathiyo? Guest limits munnkootti chodikkaam. Planning a big family trip?')

