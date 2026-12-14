# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd142', 'client_hosting', 'A', 'houseboat', 'ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ\nആളുകൾ കൺഫ്യൂഷനിലാണോ?', [('A', 'wide', 'ബൈജൂ, ക്ലയന്റിനെ ബോട്ട് യാത്രയ്ക്ക് കൊണ്ടുപോകുമ്പോൾ പലരും പല കാര്യങ്ങളാണ് ചോദിക്കുന്നത്.'), ('V', 'V', 'ലക്ഷ്മീ, ഒരാൾ മാത്രം സംസാരിക്കുന്ന രീതിയിലുള്ള സിംഗിൾ കോൺടാക്റ്റ് ഉണ്ടോ?'), ('A', 'A', 'അതാണ് നല്ലത്. ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് ടൈമും ഒരാൾ മാത്രം മാനേജ് ചെയ്യണം.'), ('V', 'wide', 'ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ ഒരു മെയിൻ കോൺടാക്റ്റ് പേഴ്സണെ വെക്കാം.')],
 'ഒരാൾ മാത്രം\nവിവരങ്ങൾ ചോദിക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ക്ലയന്റ് ഹോസ്റ്റിംഗ് നടത്തുമ്പോൾ ഹൗസ്ബോട്ടിൽ ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ ഒരു സിംഗിൾ കോൺടാക്റ്റ് പേഴ്സണെ നിശ്ചയിക്കുക. ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി ചോദിക്കണം. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Avoid confusion during client trips by having a single point of contact. Always confirm the exact boarding point and reporting time in advance. Comment below for more details.',
 cap_mg='Client hosting nadathumpol houseboatil aashayakuzhappangal ozhivakkan oru single contact person-e nishchayikkuka. Boarding point krithyamayi chodikkanam. Kooduthal ariyan comment cheyyoo.')

duo('cpd145', 'hr_planner', 'B', 'office', 'ടീം ട്രിപ്പിൽ ആഹാര\nകാര്യങ്ങൾ എങ്ങനെ പ്ലാൻ ചെയ്യാം?', [('A', 'wide', 'രാഹുലേ, ടീമിൽ വെജിറ്റേറിയൻ കഴിക്കുന്നവരും നോൺ-വെജ് കഴിക്കുന്നവരും ഉണ്ട്.'), ('V', 'V', 'നേഹേ, മെനു ലിസ്റ്റ് മുൻകൂട്ടി ചോദിച്ച് മാറ്റങ്ങൾ വേണമെങ്കിൽ പറയാമല്ലോ.'), ('A', 'A', 'അതെ, ഭക്ഷണത്തിലെ മുൻഗണനകൾ നേരത്തെ അറിയിക്കുന്നത് പ്ലാനിംഗ് എളുപ്പമാക്കും.'), ('V', 'wide', 'ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ കൃത്യമായ ലിസ്റ്റ് വാട്സാപ്പിൽ നൽകാം.')],
 'മെനു മാറ്റങ്ങൾ\nമുൻപേ അറിയിക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം ട്രിപ്പിൽ ഭക്ഷണ കാര്യങ്ങൾ പ്ലാൻ ചെയ്യുമ്പോൾ എല്ലാവരുടെയും താല്പര്യങ്ങൾ പരിഗണിക്കണം. മെനുവിൽ മാറ്റങ്ങൾ ആവശ്യമുണ്ടെങ്കിൽ അത് നേരത്തെ അറിയിക്കുക. നിങ്ങളുടെ എച്ച് ആർ ഫ്രണ്ടിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Consider everyone's food preferences when planning a team trip. Discuss the menu in advance and request changes if needed. Send this to your HR friend.",
 cap_mg='Team trip-il bhakshana karyangal plan cheyyumpol ellavarudeyum thalparyangal pariganikkanam. Menu-vil maattangal aavashyamundenkil athu nerathe ariyikkuka. Ningalude HR friend-nu ithu ayachu kodukkoo.')

duo('cpt146', 'startup_team', 'B', 'balcony', '3 കാര്യം: കോർപ്പറേറ്റ്\nയാത്രയ്ക്ക് പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'വിവേക്, ആദ്യം എത്ര പേർ ഉണ്ടെന്ന് നോക്കണം. ഗസ്റ്റ് ലിമിറ്റ് ഓരോ ബോട്ടിലും മാറും.'), ('V', 'V', 'അമ്മൂ, പിന്നെ എസി വർക്ക് ചെയ്യുന്ന സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങാനും മറക്കരുത്.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര കൂടുതൽ സുഗമമാകും.')],
 'കൃത്യമായ വിവരങ്ങൾ\nഎഴുതി വാങ്ങൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='കോർപ്പറേറ്റ് യാത്രകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. ഗസ്റ്റ് ലിമിറ്റ്, എസി സമയം, ചെക്ക് ഇൻ സമയം എന്നിവ കൃത്യമായി ചോദിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to note when planning corporate trips: Guest limits, AC hours, and check-in/out times. Always get these details in writing. Comment CORPORATE for more info.',
 cap_mg='Corporate yathrakal plan cheyyumpol shradhikkyenda 3 karyangal. Guest limit, AC samayam, check-in samayam enniva krithyamayi chodikkyuka. Kooduthal vivarangalkku CORPORATE ennu comment cheyyoo.')

