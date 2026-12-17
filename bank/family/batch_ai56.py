# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd245', 'elders_trip', 'B', 'jetty', 'പ്രായമായവർക്ക് ബോട്ടിലേക്ക്\nകയറുന്നത് എളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിയെയും കൊണ്ട് വരാനാ പ്ലാൻ, ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ് ആണ് പ്രധാന പ്രശ്നം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് മറികടക്കുന്നത്?'), ('V', 'wide', 'ബോട്ടിൽ കയറാൻ സ്റ്റെപ്പുകൾ ഉണ്ടോ എന്നും സഹായിക്കാൻ ആളുണ്ടാകുമോ എന്നും ചോദിക്കണം.'), ('V', 'V', 'ബാത്ത്റൂമും ബെഡ്റൂമും അവർക്ക് എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പറ്റുന്നതാണോ എന്ന് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ശരിയാണ്, വാട്സാപ്പിൽ ഇത് ചോദിച്ച് കൺഫേം ചെയ്യാം.')],
 'മുതിർന്നവരുടെ സൗകര്യം\nആദ്യം ചോദിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ മുതിർന്നവർക്ക് കയറാൻ എളുപ്പമാണോ? അവരുടെ സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങൾ ഇത് ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='Is boarding easy for elders on an Alleppey houseboat? Check boarding facilities beforehand. Have you checked this?',
 cap_mg='Prayamayavarkku boatil kayaran eluppamano? Soukaryangal munkootti chodikkuka. Ningal ithu shraddhichirunno?')
