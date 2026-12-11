# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd048', 'two_hours_only', 'B', 'jetty', 'സമയം കുറവാണോ കായൽ കാണാൻ?', [('A', 'wide', 'അജ്മലേ, വലിയ സമയം ഇല്ലാത്തവർക്ക് ഷിക്കാര നല്ലതാണ്.'), ('V', 'V', 'ഫാത്തിമാ, എന്നാൽ സമയം എത്ര മണിക്കൂർ കിട്ടും?'), ('A', 'A', 'റൈറ്റ് സമയം ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'തുടക്കം മുൻപ് കൃത്യമായ സമയം ചോദിച്ചുറപ്പിക്കൂ.')],
 'കൃത്യമായ സമയം\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='സമയം കുറഞ്ഞ യാത്രകൾക്ക് ഷിക്കാര തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കൃത്യമായ സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Things to keep in mind when choosing a shikara for short trips. Always confirm the exact duration beforehand. Share this info with your friends.',
 cap_mg='Samayam kuranja yathrakalkku shikara therinjeduppol sradhikkenda karyangal. Kruthyamaya samayam munkootti chodichu manasvilakkuka. ee vivaram kuttukarkku share cheyyu.')

duo('skd050', 'budget_visitor', 'B', 'houseboat', 'ചെലവ് നോക്കി യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ബൈജൂ, പല സ്ഥലങ്ങളിലും നിരക്കുകളിൽ മാറ്റങ്ങൾ വരാം.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെ മുൻകൂട്ടി അറിയാൻ കഴിയും?'), ('A', 'A', 'ഓപ്പറേറ്റർമാരോട് നേരിട്ട് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വിവരങ്ങൾ എല്ലാം\nഎഴുതി വാങ്ങിടുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ബജറ്റ് നോക്കി യാത്ര ചെയ്യുമ്പോൾ അറിയേണ്ട കാര്യങ്ങൾ. എല്ലാ വിവരങ്ങളും എഴുതി ചോദിച്ചു വാങ്ങുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Things to know when planning a trip based on budget. Get all details in writing. Share this info with your friends.',
 cap_mg='Budget nokki yatra cheyyumbol arinjenda karyangal. Ella vivarangalum ezhuthi chodichu vanguka. ee vivaram kuttukarkku share cheyyu.')

duo('skd052', 'elders_short', 'A', 'veranda', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടെങ്കിൽ', [('A', 'wide', 'ബാലാ, കുടുംബത്തോടൊപ്പം ഷിക്കാര യാത്ര പോകാൻ ആഗ്രഹിക്കുന്നു.'), ('V', 'V', 'ശാന്തേ, ബോർഡിങ് പോയിന്റ് എവിടെയാണെന്ന് സംശയമുണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും പോയിന്റുകൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'തുടക്കം എവിടെയെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയൂ.')],
 'ബോർഡിങ് പോയിന്റ്\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='മുതിർന്നവർക്കൊപ്പം യാത്ര ചെയ്യുമ്പോൾ ബോർഡിങ് പോയിന്റ് കൃത്യമായി ചോദിച്ചറിയുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Ask for the exact boarding point when travelling with elders. Share this info with your friends.',
 cap_mg='Muthirndavarkkoppam yatra cheyyumbol boarding point kruthyamay chodhichariyuka. ee vivaram kuttukarkku share cheyyu.')

duo('skd053', 'two_hours_only', 'A', 'park', 'ചെറിയ യാത്രകൾക്ക് എന്തൊക്കെ വേണം?', [('A', 'wide', 'അനന്തു, കുറഞ്ഞ സമയം കൊണ്ട് കായൽ കാണാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ഗായത്രീ, ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ലഭിക്കുമോ?'), ('A', 'A', 'യാത്രയിൽ സുരക്ഷയ്ക്ക് മുൻഗണന നൽകണം.'), ('V', 'wide', 'ബോർഡിൽ കയറും മുൻപ് ജാക്കറ്റ് ഉറപ്പാക്കൂ.')],
 'സുരക്ഷയ്ക്കായി\nജാക്കറ്റുകൾ ഉറപ്പാക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ചെറിയ യാത്രകളിലും സുരക്ഷ ഉറപ്പാക്കേണ്ടത് അത്യാവശ്യമാണ്. കുട്ടികൾക്കും മുതിർന്നവർക്കും ജാക്കറ്റ് ചോദിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Ensuring safety is essential even on short trips. Ask for jackets for everyone. Share this info with your friends.',
 cap_mg='Cheriya yathrakalilum suraksha urappakkendathu athyavasyamanu. Kuttikkalkkum muthirndavarkkum jacket chodikkuka. ee vivaram kuttukarkku share cheyyu.')
