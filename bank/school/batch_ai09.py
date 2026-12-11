# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd038', 'school_teacher', 'B', 'classroom', 'സ്കൂൾ ടൂറിന് ഒരാൾ മാത്രം സംസാരിക്കാമോ?', [('A', 'wide', 'ആദർശേ, സ്കൂൾ ട്രിപ്പിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ'), ('V', 'V', 'നിമ്മീ, ഒരാൾ മാത്രമാണോ സംസാരിക്കേണ്ടത്?'), ('A', 'A', 'ആകെ കുട്ടികളുടെ എണ്ണവും പ്രായവും'), ('V', 'wide', 'ഒറ്റ കോൺടാക്റ്റ് വഴി വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'കൃത്യമായ വിവരങ്ങൾക്ക്\nവാട്സാപ്പ് ഉപയോഗിക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഒറ്റ കോൺടാക്റ്റ് വഴി കാര്യങ്ങൾ സംസാരിക്കുന്നത് നല്ലതാണ്. കുട്ടികളുടെ എണ്ണവും പ്രായവും കൃത്യമായി മുൻകൂട്ടി പറയുക. നിങ്ങളുടെ സ്കൂൾ ട്രിപ്പ് പ്ലാനിങ്ങിൽ എന്ത് ബുദ്ധിമുട്ടാണ് വരാറുള്ളത്?',
 cap_en='Managing a school trip is easier with a single contact person. Keep all details clear in writing. What is your biggest challenge while planning?',
 cap_mg='School trip plan cheyyumpol otta contact vazhi karyangal samsarikunnatha nallathu. Kuttikalude ennavum prayavum kooti karyangal chodhikkuka. Ingane cheyyunnathu samshayam ozhivakkan sahayikkum.')

duo('scd039', 'college_rep', 'B', 'office', 'കോളേജ് ട്രിപ്പിൽ എണ്ണം മാറിയാൽ?', [('A', 'wide', 'രാഹുലേ, അവസാന നിമിഷം കുട്ടികളുടെ എണ്ണം'), ('V', 'V', 'നേഹേ, കൂടുകയോ കുറയുകയോ ചെയ്താൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ആകെ എണ്ണവും കുട്ടികളുടെ വയസ്സും'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ എഴുതി ചോദിച്ചു വാങ്ങുക.')],
 'എണ്ണം മാറാം\nഎഴുതി വാങ്ങി സൂക്ഷിക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='കോളേജ് ട്രിപ്പുകളിൽ കുട്ടികളുടെ എണ്ണം മാറുന്നത് സാധാരണയാണ്. എന്നാൽ ഇത് മുൻകൂട്ടി പറഞ്ഞു ഉറപ്പാക്കുന്നത് നല്ലതാണ്. നിങ്ങൾ അവസാന നിമിഷം മാറ്റങ്ങൾ വരുത്താറുണ്ടോ?',
 cap_en='Numbers can change in college trips at the last minute. Always get updated counts in writing. Do you face this issue often?',
 cap_mg='College tripil kuttikalude ennam maran sadhyathayundu. Ithu munkootti paranju ennam urappakuka. Ingane ulla mattangal anubhavapettittundo?')

duo('sct040', 'pta_planner', 'A', 'office', '3 കാര്യം: പിടിഎ ട്രിപ്പ് സുരക്ഷ', [('A', 'wide', 'രാഹുലേ, പിടിഎ മീറ്റിംഗിൽ ട്രിപ്പ് സംസാരിക്കുമ്പോൾ'), ('V', 'V', 'നേഹേ, ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ.'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റും കുട്ടികളുടെ മേൽനോട്ടവും'), ('V', 'wide', 'ബോർഡിങ് സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സുരക്ഷയ്ക്കാണ്\nഎപ്പോഴും മുൻഗണന', topics.CTAS['school'][0], theme='tip',
 cap_ml='പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ സുരക്ഷയ്ക്കാണ് മുൻഗണന നൽകേണ്ടത്. ലൈഫ് ജാക്കറ്റും സമയവും കൃത്യമായി പാലിക്കുക. ഈ വിവരങ്ങൾ മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Priority should always be given to safety during PTA trips. Ensure life jackets and proper supervision. Share this tip with others.',
 cap_mg='PTA trip plan cheyyumpol mukhya par പരിഗണന safetykku nalkuka. Life jacketum kuttikalude supervisionum urappakuka. ee karyangal aarkku sahayamakum?')

duo('scd041', 'tuition_centre', 'A', 'hotellobby', 'ട്യൂഷൻ കുട്ടികളുടെ യാത്രയിൽ ഭക്ഷണം?', [('A', 'wide', 'ജെയ്സൺ, ട്യൂഷൻ സെന്റർ കുട്ടികളുമായി പോകുമ്പോൾ'), ('V', 'V', 'നീതൂ, ഭക്ഷണ കാര്യങ്ങൾ എങ്ങനെ പ്ലാൻ ചെയ്യും?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യാസപ്പെടാം,'), ('V', 'wide', 'ആവശ്യങ്ങൾ മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'മെനു വിവരങ്ങൾ\nവാട്സാപ്പിൽ ചോദിച്ചറിയുക', topics.CTAS['school'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്റർ കുട്ടികളുടെ യാത്രകളിൽ ഭക്ഷണ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുന്നത് നന്നായിരിക്കും. ഓരോ ബോട്ടിനും മെനു മാറാറുണ്ട്. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Food arrangements can vary for tuition group trips. Always check the menu details in advance. When is your next group trip planned?',
 cap_mg='Tuition centre kuttikalude yathrayil food details munkootti chodichariyanam. Oru boatilum menu vyathyasappedam. Ingane plan cheyyarundo?')

duo('scd042', 'ncc_nss', 'A', 'balcony', 'എൻ.സി.സി. ട്രിപ്പിൽ പെർമിഷൻ ലെറ്റർ?', [('A', 'wide', 'വിവേക്, സ്ഥാപനത്തിന്റെ അനുമതി കത്തുകൾ'), ('V', 'V', 'അമ്മൂ, യാത്രയ്ക്ക് മുൻപ് നൽകേണ്ടി വരുമോ?'), ('A', 'A', 'ഓരോ സ്ഥാപനത്തിന്റെ ചട്ടങ്ങൾ അനുസരിച്ച്'), ('V', 'wide', 'ആവശ്യമായ ലെറ്ററുകൾ കയ്യിൽ കരുതുക.')],
 'പെർമിഷൻ കത്തുകൾ\nകൃത്യമായി കരുതുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='എൻ.സി.സി. അല്ലെങ്കിൽ എൻ.എസ്.എസ്. ട്രിപ്പുകൾക്ക് സ്ഥാപനത്തിന്റെ അനുമതി കത്തുകൾ ആവശ്യമായി വരാറുണ്ട്. ഇവ മുൻകൂട്ടി ശരിയാക്കുക. നിങ്ങളുടെ ഗ്രൂപ്പിൽ ആരെങ്കിലും അനുമതി കത്തുകൾ തയാറാക്കാറുണ്ടോ?',
 cap_en='Permission letters from institutions are often needed for NCC or NSS trips. Keep them ready in advance. Who usually handles this in your team?',
 cap_mg='NCC athava NSS tripukalkku stapanathinte anumathi kathukal nalkendathayi vararundu. Ivakal munkootti ready akkuka. Ithu aaru cheyyarullathu?')

duo('scd044', 'college_rep', 'B', 'railway', 'ഈ റീൽ കോളേജ് കൂട്ടുകാർക്ക് അയക്കൂ', [('A', 'wide', 'ദിനേശേ, ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ ബുദ്ധിമുട്ടുന്ന'), ('V', 'V', 'ഷീബേ, നിങ്ങളുടെ കോളേജ് കൂട്ടുകാരൻ ഉണ്ടോ?'), ('A', 'A', 'ഒറ്റ കോൺടാക്റ്റും എണ്ണവും പ്രായവും'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിക്കാൻ അവരോട് പറയൂ.')],
 'കോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യാൻ വിഷമിക്കുന്ന ആ കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ. അവന് ഇത് ഉപകാരപ്പെടും. ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ ആരാണ് നിങ്ങളുടെ ഗ്രൂപ്പിൽ ഉള്ളത്?',
 cap_en='Send this reel to your friend who is planning a college trip. This will help them clear their doubts. Who takes charge in your group?',
 cap_mg='College trip plan cheyyan budhimuttunna kootukaranu ee reel aydhu kodukkuka. Avarkkithu valiya sahayamakum. Ingane ulla tips aarkku send cheyyum?')

