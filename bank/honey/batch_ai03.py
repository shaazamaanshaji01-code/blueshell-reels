# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd011', 'newly_married', 'A', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, രണ്ടുപേർക്ക് മാത്രമായി ബോട്ട് കിട്ടുമോ എന്ന് നോക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, മറ്റുള്ളവരുമായി പങ്കിടുന്ന ബോട്ട് ആകാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'സ്വകാര്യത ഉറപ്പാക്കാൻ ഈ കരുതൽ വേണം.')],
 'സ്വകാര്യ യാത്രയ്ക്ക്\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രകളിൽ സ്വകാര്യതയെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ബോട്ട് ആർക്കൊക്കെ ഒപ്പമാണ് എന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഈ കാര്യം വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് എങ്ങനെയുണ്ട്?',
 cap_en='Many couples worry about privacy on honeymoon trips. Always ask in advance if the boat is shared. How about getting this confirmed in writing on WhatsApp?',
 cap_mg='Honeymoon yathrakalil swakaryathayekkurichu palarkkum samshayam undu. Boat arkkokke oppam aanu ennu munkutti chodikkanam. ee karyam whatsapp-il ezuthi vangunnathu enganeyundu?')

duo('hnd014', 'anniversary_couple', 'B', 'homestay', 'പ്രത്യേക അലങ്കാരം ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'ജോമോനേ, വാർഷികത്തിന് ബോട്ട് അലങ്കരിക്കാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ടീനേ, എല്ലാ ബോട്ടിലും ഇത് ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'ഓപ്പറേറ്റർമാരുടെ സേവനത്തെ ആശ്രയിച്ചാണിത്.'), ('V', 'wide', 'ലഭ്യതയെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം.')],
 'അലങ്കാരത്തിനായി\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='വാർഷികാഘോഷത്തിനായി ബോട്ട് അലങ്കരിക്കാൻ ആഗ്രഹിക്കുന്നവർ അറിയുക. എല്ലാ ബോട്ടിലും ഈ സൗകര്യം ഉണ്ടാകണമെന്നില്ല. ഓപ്പറേറ്ററോട് ചോദിച്ച് ഉറപ്പാക്കുമല്ലോ?',
 cap_en='Note this if you want boat decoration for your anniversary. This facility may not be available on all boats. Will you check and confirm with the operator?',
 cap_mg='Varshikaghoshatinayi boat alankarikkan agrahikkaravar ariyuka. Ella boatilum ee soukaryam undakanamennilla. Operatorod chodichu urappakkumallo?')

duo('hnt015', 'newly_married', 'A', 'houseboat', '3 കാര്യം ഹണിമൂൺ യാത്രയിൽ ചോദിക്കൂ:', [('A', 'wide', 'ബൈജൂ, സ്വകാര്യ ബോട്ട് ആണോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, ഭക്ഷണ മെനുവിനെക്കുറിച്ച് വ്യക്തത വരുത്തണം.'), ('A', 'A', 'എസി പ്രവർത്തിക്കുന്ന സമയം അറിഞ്ഞിരിക്കണം.'), ('V', 'wide', 'ഇതെല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.')],
 'ചോദ്യങ്ങൾ ചോദിച്ച്\nഉറപ്പുകൾ നേടൂ', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്ക് മുൻപ് ചോദിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ ഇതാ. സ്വകാര്യതയും മെനുവും എസി സമയവും വളരെ പ്രധാനമാണ്. കൂട്ടുകാരൻ പുതിയ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടെങ്കിൽ ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Here are key things to ask before a honeymoon trip. Privacy, menu, and AC hours are very important. If your friend is planning a trip, send this video to them.',
 cap_mg='Honeymoon yathrakku munpu chodikkenda pradhana karyangal ithu aanu. Swakaryathayum menum AC samayavum valare pradhanamanu. Koottukaran puthiya yathra plan cheyyunnenkil ee video ayachu kodukku.')
