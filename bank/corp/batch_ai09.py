# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd035', 'hr_planner', 'B', 'office', 'ടീം യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ\nആദ്യം എന്ത് നോക്കണം?', [('A', 'wide', 'രാഹുലേ, ആളുകളുടെ എണ്ണം കൃത്യമായി പറയണം.'), ('V', 'V', 'നേഹേ, അത് എങ്ങനെ നോക്കും?'), ('A', 'A', 'ആഹാരവും സീറ്റിംഗും മാറാൻ അത് വേണം.'), ('V', 'wide', 'റൂട്ട് വിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ.')],
 'കൃത്യമായ കണക്ക്\nനൽകുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ആഹാരവും മറ്റും കൃത്യമാകാൻ ഇത് വേണം. നിങ്ങളുടെ ടീം യാത്രയിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Team planning needs precise headcounts. This ensures food and seating are managed properly. Do you check this for your team trips?',
 cap_mg='Team yathra plan cheyumbol aalukalude ennam valiya karyamanu. Foodum matum karthyamakkan ithu venam. Ningalude team yathrayil ithu shrathikkarundo?')

duo('cpt036', 'startup_team', 'A', 'balcony', '3 കാര്യം:\nസ്റ്റാർട്ടപ്പ് യാത്ര പെർഫെക്റ്റ് ആകാൻ', [('A', 'wide', 'വിവേക്, ആദ്യം ബോർഡിംഗ് പോയിന്റ് ഉറപ്പാക്കണം.'), ('V', 'V', 'അമ്മൂ, അത് എപ്പോഴാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'യാത്ര തുടങ്ങും മുൻപ് തന്നെ വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'wide', 'സമയക്രമം എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'കൃത്യമായ സമയം\nതീരുമാനിക്കുക', topics.CTAS['corp'][0], theme='tip',
 cap_ml='3 കാര്യം: സ്റ്റാർട്ടപ്പ് യാത്ര പെർഫെക്റ്റ് ആകാൻ ബോർഡിംഗ് പോയിന്റ് വളരെ പ്രധാനമാണ്. ഇത് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. ഇത്തരം വിവരങ്ങൾ നിങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en='3 things: For a perfect startup trip, the boarding point is crucial. Confirm this on WhatsApp in advance. Do you usually ask for these details?',
 cap_mg='3 karyam: Startup yathra perfect akan boarding point valiya karyamanu. Ithu munkutti whatsappil chodichu urappakkuka. Inthana vivarangal ningal chodickarundo?')

duo('cpd037', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ\nആരാണ് കോൺടാക്റ്റ്?', [('A', 'wide', 'ജെയ്സൺ, ഒറ്റ കോൺടാക്റ്റ് ഇല്ലാതിരുന്നാൽ പ്രശ്നമാണ്.'), ('V', 'V', 'നീതൂ, അത് എങ്ങനെ ശരിയാക്കും?'), ('A', 'A', 'യാത്രയുടെ കാര്യങ്ങൾ പറയാൻ ഒരാൾ വേണം.'), ('V', 'wide', 'ആ വ്യക്തിയുടെ നമ്പർ കൈവശം കരുതുക.')],
 'ഒറ്റ കോൺടാക്റ്റ്\nഉറപ്പാക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ ആശയവിനിമയത്തിന് ഒരാൾ മാത്രം ഉണ്ടാകുന്നത് നല്ലതാണ്. ഇത് സംശയങ്ങൾ പെട്ടെന്ന് തീർക്കാൻ സഹായിക്കും. ഈ കാര്യം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Having a single contact person for client trips helps avoid confusion. This makes communication much easier. Do you follow this practice?',
 cap_mg='Clientinoppamulla yathrayil aashayavimnayathinu oral mathram undakunnathu nallathu. Ithu samshyangal pettannu theerkan sahayikkum. Ee karyam shrathikkarundo?')

duo('cpd038', 'offsite_day', 'A', 'park', 'ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ\nസമയം തെറ്റാറുണ്ടോ?', [('A', 'wide', 'അനന്തു, റിപ്പോർട്ടിംഗ് സമയം പലർക്കും മാറുന്നു.'), ('V', 'V', 'ഗായത്രീ, അതിന് എന്താണ് പരിഹാരം?'), ('A', 'A', 'എല്ലാവർക്കും ഒരേ സമയം നൽകുക.'), ('V', 'wide', 'രേഖാമൂലം വാട്സാപ്പിൽ വാങ്ങി വെക്കൂ.')],
 'കൃത്യസമയത്ത്\nഎത്തുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ഓഫ്സൈറ്റ് ഡേ സമയത്ത് എല്ലാവരും ഒരേ സമയം എത്തേണ്ടത് അത്യാവശ്യമാണ്. ഇത് യാത്ര സുഗമമാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ ടീം കൃത്യസമയത്ത് എത്താറുണ്ടോ?',
 cap_en='Everyone reaching on time during an offsite day is essential. This helps keep the trip smooth. Does your team arrive on time?',
 cap_mg='Offsite day samayathu ellavarum ore samayam ethendathu athyavasyamanu. Ithu yathra sugamakkan sahayikkum. Ningalude team krithyasamayathu etharundo?')

duo('cpd039', 'award_trip', 'A', 'veranda', 'അവാർഡ് യാത്രയിൽ\nഇൻവോイス ചോദിക്കാറുണ്ടോ?', [('A', 'wide', 'ബാലാ, ബില്ലിംഗ് വിവരങ്ങൾ പലപ്പോഴും വിട്ടുപോകും.'), ('V', 'V', 'ശാന്തേ, അത് എപ്പോൾ പറയണം?'), ('A', 'A', 'ആദ്യം തന്നെ ഇൻവോイス ആവശ്യം വ്യക്തമാക്കുക.'), ('V', 'wide', 'എഴുതി ചോദിക്കുന്നത് ഉറപ്പാക്കുക.')],
 'ബില്ലിംഗ് വിവരം\nആദ്യം ചോദിക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് യാത്രകളിൽ ബില്ലിംഗ് ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയേണ്ടതാണ്. ഇത് പിന്നീട് ഉണ്ടാകുന്ന ആശയക്കുഴപ്പം ഒഴിവാക്കും. നിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Billing requirements for award trips should be stated in advance. This avoids later confusion. Do you keep this in mind?',
 cap_mg='Award yathrakalil billing avasayangal munkutti parayendathanu. Ithu pinnedu undakunna aashayakuzhappam ozhivakkum. Ningal ithu shrathikkarundo?')

duo('cpd040', 'hr_planner', 'B', 'classroom', 'ടീം യാത്രയ്ക്കുള്ള ആഹാരം\nഎങ്ങനെ തീരുമാനിക്കും?', [('A', 'wide', 'ആദർശേ, എല്ലാവരുടെയും താല്പര്യം അറിയണം.'), ('V', 'V', 'നിമ്മീ, അത് എങ്ങനെ സാധ്യമാകും?'), ('A', 'A', 'ആഹാരത്തിന്റെ ലിസ്റ്റ് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'മെനു വിവരം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ടീം യാത്രകളിൽ ആഹാരത്തിന്റെ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. ഇത് അവസാന നിമിഷത്തെ ടെൻഷൻ ഒഴിവാക്കും. ഈ രീതി നിങ്ങൾ പരീക്ഷിക്കാറുണ്ടോ?',
 cap_en='Understanding food preferences in advance helps avoid last-minute stress during team trips. Have you tried this approach?',
 cap_mg='Team yathrakalil aaharathude karyangal munkutti chodichu manasilakkanam. Ithu avasana nimishathe tension ozhivakkum. Ee reethi ningal pareekshikkarundo?')

duo('cpt041', 'startup_team', 'B', 'office', 'പുതിയ സംരംഭം തുടങ്ങുന്ന\nനിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയക്കൂ', [('A', 'wide', 'രാഹുലേ, സ്റ്റാർട്ടപ്പ് ടീം യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'നേഹേ, എന്താണ് പ്രധാനമായും നോക്കേണ്ടത്?'), ('A', 'A', 'കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങി വെക്കുക.'), ('V', 'wide', 'ഈ വീഡിയോ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')],
 'സ്റ്റാർട്ടപ്പ് കൂട്ടുകാർക്ക്\nഇത് അയക്കൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='സ്റ്റാർട്ടപ്പ് ടീം യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരം ഉപകാരപ്പെടും. പ്രധാനപ്പെട്ട കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കാൻ പറയുക. ഇത് ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='This information will help friends planning startup team trips. Remind them to confirm details on WhatsApp. Send this video to that friend.',
 cap_mg='Startup team yathra plan cheyyunna suhruthukalkku ee vivaram upakarappadum. Pradhanapetta karyangal whatsappil chodichu urappakkan parayuka. Ithu aa suhruthinu ayachu kodukku.')

