# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt290', 'festival_seeker', 'A', 'jetty', '3 കാര്യം: വള്ളംകളി കാണാൻ പോകുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകാൻ പ്ലാൻ ഉണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് സാധാരണ മത്സരം നടക്കാറുള്ളത്.'), ('A', 'A', 'തീയതികൾ മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ചില വർഷങ്ങളിൽ തീയതി മാറാം, ഔദ്യോഗിക വിവരങ്ങൾ നോക്കണം.'), ('V', 'V', 'ആ ദിവസത്തെ റൂട്ടും സമയവും മാറിയേക്കാം, ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ശരി, തീയതിയും റൂട്ടും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കാം.')],
 'വള്ളംകളി ദിവസം\nതീയതി കൃത്യമായി നോക്കണം', topics.CTAS['season'][0], theme='tip',
 cap_ml='വള്ളംകളി കാണാൻ പോകുന്നുണ്ടോ? തീയതിയും സമയവും മുൻകൂട്ടി അറിയുക. വള്ളംകളി കാണാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Going to watch the boat race? Know the date and time in advance. Send this to a friend who wants to see the boat race.',
 cap_mg='Vallamkali kanan pokunundo? Theethiyum samayum munkootty ariyuka. Vallamkali kanan agrahikkunna koottukaranu ithu ayachu kodukkoo.')

duo('snd291', 'summer_holiday', 'B', 'sunset', 'സമ്മർ സീസണിൽ എസി സമയം എങ്ങനെ അറിയാം?', [('A', 'wide', 'ലിജോ, സമ്മർ സീസണിൽ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'രശ്മീ, എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് മുൻകൂട്ടി അറിയുക?'), ('V', 'wide', 'ചില ബോട്ടുകളിൽ രാത്രി മുഴുവൻ എസി ഉണ്ടാകില്ല.'), ('V', 'V', 'അതുകൊണ്ട് എസി സമയം വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ശരി, ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇക്കാര്യം ചോദിച്ചുറപ്പിക്കാം.')],
 'സമ്മർ യാത്ര\nഎസി സമയം ചോദിച്ചുറപ്പിക്കുക', topics.CTAS['season'][0], theme='new',
 cap_ml='സമ്മർ സീസണിൽ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? എസി സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a houseboat trip in the summer season? Clear about the AC timing. Send this info to your friends.',
 cap_mg='Summer season-il houseboat trip plan cheyyunundo? AC samayam krithyamayi chodichu manassilakkuka. Ee vivaram koottukarkku ayachu kodukkoo.')
