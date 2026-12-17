# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd203', 'client_hosting', 'A', 'jetty', 'ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ\nആഹാരം എങ്ങനെ തീരുമാനിക്കും?', [('A', 'wide', 'അജ്മലേ, പുറത്തു നിന്നുള്ള ക്ലയന്റിനെ ഹൗസ്ബോട്ടിൽ കൊണ്ടുപോകുമ്പോൾ ആഹാരത്തിന്റെ കാര്യം എങ്ങനെയാ?'), ('V', 'V', 'ഫാത്തിമാ, അവരുടെ താല്പര്യം അറിഞ്ഞു മെനു മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'കേരളാ ഭക്ഷണം ഇഷ്ടമല്ലാത്തവർ ആണെങ്കിലോ?'), ('V', 'wide', 'അതുകൊണ്ടാണ് മെനുവിൽ എന്തൊക്കെ ഉണ്ടെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു മാറ്റങ്ങൾ വരുത്താൻ പറയുന്നത്.'), ('V', 'V', 'വെജിറ്റേറിയൻ ആണോ നോൺ വെജിറ്റേറിയൻ ആണോ എന്നതും കൃത്യമായി അറിയിക്കണം.'), ('A', 'wide', 'എങ്കിൽ അവർക്ക് ഇഷ്ടപ്പെട്ട രീതിയിൽ മെനു സെറ്റ് ചെയ്യാൻ പറയാം.')],
 'ക്ലയന്റിന്റെ ഇഷ്ടം അറിഞ്ഞു\nമെനു തീരുമാനിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റുകൾക്കൊപ്പം ഒരു ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ആഹാര കാര്യത്തിൽ പ്രത്യേക ശ്രദ്ധ വേണം. അവർക്ക് ഇഷ്ടപ്പെട്ട മെനു മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പാക്കുന്നത് എങ്ങനെ എന്ന് ഈ വീഡിയോയിൽ. കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടൂ.',
 cap_en='Hosting a client on a houseboat in Alleppey? Food is a priority. Learn how to customize the menu according to their preference before the trip starts.',
 cap_mg='Client-nu oppamulla houseboat yathrayil food engane thirumanikkam? Avarude thalparyam anusarichu menu munkootti chodichu urappakkanam. Kooduthal ariyan comment cheyyoo.')

duo('cpd205', 'award_trip', 'B', 'sunset', 'അവാർഡ് വിന്നേഴ്സിനുള്ള യാത്രയിൽ\nആരാണ് കോൺടാക്റ്റ്?', [('A', 'wide', 'ലിജോ, അവാർഡ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ എല്ലാവരും വിവരങ്ങൾ ചോദിക്കുന്നത് കൺഫ്യൂഷൻ ആകില്ലേ?'), ('V', 'V', 'രശ്മീ, അതുകൊണ്ട് തന്നെ ടീമിൽ നിന്ന് ഒരാളെ മാത്രം മെയിൻ കോൺടാക്റ്റ് ആയി നിശ്ചയിക്കണം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് ഗുണം?'), ('V', 'wide', 'ബോട്ടിൽ നിന്നുള്ള വിവരങ്ങൾ കൈമാറാനും സംശയങ്ങൾ തീർക്കാനും ഒരാളാകുമ്പോൾ എളുപ്പമാണ്.'), ('V', 'V', 'യാത്രയുടെ സമയം, ലൊക്കേഷൻ എന്നിവയിൽ തെറ്റുകൾ വരാതിരിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'എങ്കിൽ ഒരാളെ മാത്രം കമ്മ്യൂണിക്കേഷന് വേണ്ടി ഏൽപ്പിക്കാം.')],
 'ഒരാളെ മാത്രം\nകോൺടാക്റ്റ് ആയി വെക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം യാത്രകളിൽ വിവരങ്ങൾ കൈമാറാൻ ഒരാളെ മാത്രം ചുമതലപ്പെടുത്തുന്നത് ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. അവാർഡ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട ഈ കാര്യം ഓർമ്മിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='To avoid confusion during team award trips, assign a single point of contact for all communications with the boat operator. This ensures a smooth trip.',
 cap_mg='Award trip plan cheyyumpol communication confusion ozhivakkan orale mathram contact aayi vekkunnathaanu nallath. Kooduthal ariyan corporate ennu comment cheyyoo.')
