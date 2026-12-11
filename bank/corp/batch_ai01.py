# corp: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd001', 'hr_planner', 'A', 'office', 'ടീം ഔട്ടിംഗ് ബജറ്റ്\nതെറ്റാതിരിക്കാൻ ഇത് ചോദിക്കൂ', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ടീം ഔട്ടിംഗിന് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആളുകളുടെ എണ്ണവും ഡേ ക്രൂയിസാണോ എന്ന് ആദ്യം തീരുമാനിക്കണം.'), ('A', 'A', 'ഇൻവോയ്സ് ആവശ്യങ്ങളും ബോർഡിംഗ് പോയിന്റും വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് വിവരങ്ങൾ മുൻകൂട്ടി എഴുതി ചോദിച്ചു വാങ്ങുക.')],
 'വ്യക്തമായ വിവരങ്ങൾ\nമുൻകൂട്ടി ഉറപ്പാക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='കമ്പനി ടീം ഔട്ടിംഗ് ആസൂത്രണം ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റും സമയവും വാട്സാപ്പിൽ വാങ്ങുക. ഇൻവോയ്സ് വിവരങ്ങളും മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങളുടെ അടുത്ത ടീം ഔട്ടിംഗ് എപ്പോഴാണ്?',
 cap_en='When planning a company team outing, confirm the boarding point and timing on WhatsApp. Always clear invoice details in advance. When is your next team trip?',
 cap_mg='Company team outing plan cheyyumpol boarding point timing WhatsAppil vanguka. Invoice details munkootti chodikkukayangil pani kittilla. Ningalude adutha team trip eppozhanu?')

duo('cpd003', 'offsite_day', 'A', 'jetty', 'ഒരു ദിവസത്തെ ട്രിപ്പ്\nഇത് നിർബന്ധമായും അറിയണം', [('A', 'wide', 'അജ്മലേ, ഡേ ക്രൂയിസ് നടത്തുമ്പോൾ ബോട്ടിംഗ് സമയം എങ്ങനെ അറിയും?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിലും റൂട്ടും ക്രൂയിസിംഗ് സമയവും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ബോർഡിംഗ് സ്ഥലവും ഭക്ഷണ ക്രമീകരണവും എഴുതി വാങ്ങണം.'), ('V', 'wide', 'സംശയങ്ങൾ മാറ്റാൻ വാട്സാപ്പ് സന്ദേശം മാത്രം ഉപയോഗിക്കുക.')],
 'സംശയങ്ങൾ മാറ്റി\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ഡേ ക്രൂയിസ് ആസൂത്രണം ചെയ്യുമ്പോൾ ബോട്ടിംഗ് സമയവും റൂട്ടും വ്യക്തമായി ചോദിക്കുക. വാട്സാപ്പിൽ ലിഖിതമായി വിവരങ്ങൾ വാങ്ങുന്നത് നല്ലതാണ്. നിങ്ങളുടെ ടീം ട്രിപ്പ് എന്നത്തേക്കാണ്?',
 cap_en='Ask for exact cruising hours and routes when planning a day trip. Getting details in writing via WhatsApp is recommended. When is your team trip planned?',
 cap_mg='Day cruise plan cheyyumpol cruising hours route vyakthamayi chodikkuka. WhatsAppil details vangunnad nalladhanu. Ningalude team trip ennathekkanu?')

duo('cpd004', 'award_trip', 'B', 'houseboat', 'അവാർഡ് വിന്നേഴ്സ് ട്രിപ്പ്\nഇത് ശ്രദ്ധിച്ചോളൂ', [('A', 'wide', 'ബൈജൂ, ടീം അവാർഡ് യാത്രയിൽ ആക്റ്റിവിറ്റികൾ സംഘടിപ്പിക്കാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും, ബോട്ടിൽ അതിനുള്ള സൗകര്യങ്ങൾ ചോദിച്ചറിയാം.'), ('A', 'A', 'മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും മുൻകൂട്ടി അറിയണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങി ആശയക്കുഴപ്പം ഒഴിവാക്കാം.')],
 'വിവരങ്ങൾ ചോദിക്കൂ\nട്രൈബ് സഫലമാക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് യാത്രകളിൽ അതിഥികളുടെ എണ്ണവും ബെഡ്\u200cറൂം വിവരങ്ങളും നേരത്തെ ഉറപ്പാക്കണം. വാട്സാപ്പിൽ സന്ദേശമായി ചോദിച്ചു വാങ്ങുക. നിങ്ങളുടെ കമ്പനി ടീം ട്രിപ്പ് എവിടെയാണ്?',
 cap_en='Ensure guest limits and bedroom counts are clear before booking an award trip. Always confirm via WhatsApp. Where is your company trip this year?',
 cap_mg='Award yatrakalil guest limit bedroom details nerathe urappakkanam. WhatsAppil message aayi chodichu vanguka. Ningalude company team trip evideyanu?')

duo('cpt005', 'startup_team', 'A', 'office', '3 കാര്യം:\nടീം ട്രിപ്പ് സൂപ്പറാക്കാൻ', [('A', 'wide', 'രാഹുലേ, സ്റ്റാർട്ടപ്പ് ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യമായി ആകെ ആളുകളുടെ എണ്ണവും ഡേ ക്രൂയിസാണോ എന്ന് തീരുമാനിക്കുക.'), ('A', 'A', 'രണ്ടാമത് ഒരാളെ മാത്രം കോൺടാക്ട് പേഴ്സണായി ചുമതലപ്പെടുത്തുക.'), ('V', 'wide', 'മൂന്നാമത് റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.')],
 'കൃത്യമായി ചോദിക്കൂ\nയാത്ര മികച്ചതാക്കൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ടീം ഔട്ടിംഗിന് മുൻപ് ആളുകളുടെ എണ്ണം, സിംഗിൾ കോൺടാക്ട് പേഴ്സൺ, വാട്സാപ്പ് സ്ഥിരീകരണം എന്നിവ ഉറപ്പാക്കുക. ബോട്ടിംഗ് കാര്യങ്ങൾ വ്യക്തമായി ചോദിക്കുക. നിങ്ങളുടെ അടുത്ത ഓഫീസ് യാത്ര എപ്പോഴാണ്?',
 cap_en='Before a team trip, confirm total headcount, assign a single contact person, and get details on WhatsApp. Ask clear questions. When is your next office trip?',
 cap_mg='Team outingnu munp headcount, single contact person, WhatsApp confirmation enniv urappakkuka. Boating karyangal vyakthamayi chodikkuka. Ningalude adutha office yatra eppozhanu?')

