# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd104', 'newly_married', 'B', 'houseboat', 'സ്വകാര്യത വേണമെങ്കിൽ\nരണ്ട് പേർക്ക് മാത്രം\nബോട്ട് കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, ഹണിമൂണിന് ആളുകൾ ഒപ്പം ഉണ്ടാകുമോ എന്ന് പേടിയുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, മറ്റ് യാത്രക്കാർ ഒപ്പം ഉണ്ടാകുമോ എന്നാണോ സംശയം?'), ('A', 'A', 'മുഴുവൻ ബോട്ട് രണ്ട് പേർക്ക് മാത്രമായി ചോദിച്ചു വാങ്ങാം.'), ('V', 'wide', 'സ്വകാര്യത ഉറപ്പാക്കാൻ യാത്രയ്ക്ക് മുൻപ് തന്നെ ചോദിച്ചു അറിയുക.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രകളിൽ സ്വകാര്യത ലഭിക്കാൻ എന്തൊക്കെ ചോദിക്കണം എന്ന് അറിയാമോ? മുഴുവൻ ബോട്ട് ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി സംസാരിക്കുക. ഈ കാര്യം മറ്റുള്ളവരിലേക്ക് എത്തിക്കാൻ ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en='Want privacy on your honeymoon trip? Know how to book the full boat just for two. Send this to someone who is planning a trip soon.',
 cap_mg='Honeymoon yatrayil swakaryata labikkan entokke chodikkanam? Full boat kittumo ennryam. Ethu pennungalullarku ayachu kodukku.')

duo('hnd105', 'surprise_planner', 'B', 'jetty', 'ബോട്ടിൽ കേക്ക്\nആര് ഒരുക്കും?', [('A', 'wide', 'അജ്മലേ, സർപ്രൈസിനായി കേക്ക് കരുതിയെന്ന് കരുതി വഞ്ചിക്കപ്പെടരുത്.'), ('V', 'V', 'ഫാത്തിമാ, കേക്ക് ആര് തരുമെന്ന് ചോദിക്കാൻ മറന്നുപോയോ?'), ('A', 'A', 'ഓപ്പറേറ്റർ തരുമോ അതോ നമ്മൾ വാങ്ങേണ്ടതാണോ എന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി കൃത്യത വരുത്തുക.')],
 'സർപ്രൈസ് പ്ലാനിൽ\nകൃത്യത വേണം', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിൽ വെച്ച് കേക്ക് മുറിക്കാൻ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കേക്ക് ആര് നൽകും എന്ന് മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പാക്കുക. ഈ വിവരം ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a cake cutting on the boat? Always clarify who arranges the cake in advance. Send this to a friend who needs to know this.',
 cap_mg='Cake murikkan plan cheyumpol aranu athu tharunne nn chodhikkuka. Ethu honeymoon plan cheyyunna frndinu ayachu kodukku.')

duo('hnd106', 'nri_couple', 'B', 'sunset', 'സൂര്യാസ്തമയം\nകാണാൻ പറ്റിയ\nസമയം എപ്പോൾ?', [('A', 'wide', 'ലിജോ, കായലിലെ സൂര്യൻ മറയുന്ന കാഴ്ച നഷ്ടപ്പെടുമോ എന്ന പേടിയുണ്ട്.'), ('V', 'V', 'രശ്മീ, ഏതു സമയത്താണ് ബോട്ട് യാത്ര അവസാനിക്കുന്നത്?'), ('A', 'A', 'സൂര്യൻ മറയുന്ന സമയം ഓരോ ദിവസവും മാറിക്കൊണ്ടിരിക്കാം.'), ('V', 'wide', 'യാത്രാ റൂട്ടും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'കാഴ്ചകൾ നഷ്ടപ്പെടാതെ\nസമയം ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='കായലിലെ സുന്ദരമായ സൂര്യാസ്തമയ കാഴ്ചകൾ കാണാൻ സമയം വളരെ പ്രധാനം. ബോട്ട് സർവീസ് സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to catch the best sunset on the water? Always check the cruise timing in advance. Send this to a friend who is planning a trip.',
 cap_mg='Sunset kanuna samayam munkootti ariyuka. Ethu trip plan cheyyunna aarkengilum ayachu kodukku.')
