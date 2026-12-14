# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd162', 'lake_vs_canal', 'B', 'houseboat', 'വലിയ കായലാണോ ചെറിയ തോടാണോ\nനിങ്ങൾക്ക് കൂടുതൽ ഇഷ്ടം?', [('A', 'wide', 'ബൈജൂ, വെമ്പനാട് കായലിന്റെ ഭംഗിയാണോ അതോ നാട്ടിൻപുറത്തെ തോടുകളാണോ നല്ലത്?'), ('V', 'V', 'ലക്ഷ്മീ, രണ്ടും രണ്ട് അനുഭവമാണ്, പക്ഷേ എല്ലാ ബോട്ടും എല്ലാ വഴിക്കും പോകില്ല.'), ('A', 'A', 'സീസണും വെള്ളപ്പൊക്കവും അനുസരിച്ച് റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ബുക്കിംഗിന് മുൻപ് തോടുകളിലൂടെ പോകുമോ എന്ന് ചോദിച്ചു ഉറപ്പിക്കണം.')],
 'ഇഷ്ടപ്പെട്ട കാഴ്ചകൾ ചോദിക്കൂ\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='ആലപ്പുഴയിലെ വലിയ കായലും ചെറിയ തോടുകളും കാണാൻ എല്ലാവർക്കും ഇഷ്ടമാണ്. എന്നാൽ എല്ലാ ബോട്ടുകളും ഒരേ റൂട്ടിലല്ല പോകുന്നത്. നിങ്ങളുടെ ഇഷ്ടം ഏതാണ്?',
 cap_en='Do you prefer the vast Vembanad lake or narrow village canals? Houseboat routes vary based on the boat and season. Which one do you like more?',
 cap_mg='Valiya kayal aano cheriya thodu aano ishtam? Houseboat routes ellaam orupole alla. Ningalkku ethaanu kooduthal ishtam?')

duo('rtd163', 'village_life', 'A', 'veranda', 'കുട്ടനാട്: കടലിനേക്കാൾ താഴെ\nഉള്ള പാടങ്ങൾ കാണണോ?', [('A', 'wide', 'ബാലാ, കടൽനിരപ്പിന് താഴെയുള്ള കൃഷി കാണാൻ ഏത് റൂട്ടിലാണ് പോകേണ്ടത്?'), ('V', 'V', 'ശാന്തേ, കുട്ടനാടൻ ഗ്രാമങ്ങളിലൂടെയുള്ള റൂട്ട് ആണെങ്കിൽ ഈ കാഴ്ചകൾ കാണാം.'), ('A', 'A', 'മഴസമയത്തോ വള്ളംകളി ദിവസങ്ങളിലോ ഈ റൂട്ടുകളിൽ മാറ്റം വരാം.'), ('V', 'wide', 'പോകുന്ന വഴികൾ ഏതാണെന്ന് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം.')],
 'റൂട്ട് ചോദിക്കൂ\nകാഴ്ചകൾ ഉറപ്പാക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='കടൽനിരപ്പിന് താഴെയുള്ള പാടശേഖരങ്ങൾ കാണുന്നത് ഒരു പ്രത്യേക അനുഭവമാണ്. ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഈ കാഴ്ചകൾ ഉൾപ്പെടുമോ എന്ന് ചോദിക്കണം. ഈ അത്ഭുതം കണ്ടിട്ടുണ്ടോ?',
 cap_en='Want to see the famous below-sea-level farming in Kuttanad? Make sure your houseboat route covers these unique village areas. Have you seen this before?',
 cap_mg='Kuttanadile thazhulla padangal kaanan ishtamaano? Houseboat route chodikkumbol ee karyam marakkallu. Ningal ithu kandittundo?')

duo('rtd166', 'first_timer_route', 'B', 'office', 'ഗൾഫിലുള്ള സുഹൃത്തിന് ആലപ്പുഴ\nറൂട്ട് പറഞ്ഞു കൊടുക്കണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി ആലപ്പുഴ വരുന്നവർ ഏത് റൂട്ട് തിരഞ്ഞെടുക്കണം?'), ('V', 'V', 'നേഹേ, കായലും തോടും ഒരുപോലെ കാണാൻ പറ്റുന്ന വഴികൾ ചോദിക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിനും ഓരോ റൂട്ടുകൾ ആയതുകൊണ്ട് അത് പ്രത്യേകം ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'പോകുന്ന സ്ഥലങ്ങളുടെ പേര് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങാൻ പറയൂ.')],
 'നാട്ടിൽ വരുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്നും വരുന്ന കൂട്ടുകാർ ആദ്യമായി ആലപ്പുഴ സന്ദർശിക്കുമ്പോൾ റൂട്ടിനെക്കുറിച്ച് കൃത്യമായി പറഞ്ഞു കൊടുക്കൂ. ഈ വീഡിയോ അവർക്ക് ഉപകാരപ്പെടും. ഇത് നിങ്ങളുടെ ആ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is your friend coming from the Gulf for a vacation? Help them choose the right houseboat route by asking for details in writing. Send this to that friend.',
 cap_mg='Gulf-il ninnu varunna koottukaarkku vendi ee information share cheyyoo. Route krithyamayi chodikkaan parayoo. Ithu aa koottukaaranu ayachu kodukkamo?')

duo('rtt167', 'lake_vs_canal', 'A', 'balcony', '3 കാര്യം: റൂട്ട് ഉറപ്പിക്കാൻ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ റൂട്ടിനെക്കുറിച്ച് എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'അമ്മൂ, ഒന്ന്: വെമ്പനാട് കായൽ കാണുമോ, രണ്ട്: ചെറിയ തോടുകൾ ഉണ്ടോ?'), ('A', 'A', 'മൂന്ന്: രാത്രി എവിടെയാണ് നിർത്തുന്നത് എന്നും ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങുന്നത് നല്ലതാണ്.')],
 'റൂട്ട് നേരത്തെ ചോദിക്കൂ\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['route'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗിന് മുൻപ് ഈ 3 കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. റൂട്ട് കൃത്യമായി അറിഞ്ഞാൽ യാത്ര കൂടുതൽ മനോഹരമാക്കാം. നിങ്ങൾ ഇത് ചോദിക്കാറുണ്ടോ?',
 cap_en='3 things to ask about your houseboat route before booking. Knowing the lake and canal coverage helps you plan better. Do you ask for the route in writing?',
 cap_mg='Houseboat booking-nu munpu ee 3 karyangal chodikkaan marakkallu. Route krithyamayi chodikkaarundo?')

