# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd012', 'school_teacher', 'B', 'classroom', 'സ്കൂൾ ട്രിപ്പിന് ഒരാൾ മാത്രം\nപോരെയോ?', [('A', 'wide', 'ആദർശേ, ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാൾ\nമാത്രം സംസാരിക്കാമോ?'), ('V', 'V', 'നിമ്മീ, എല്ലാ കാര്യങ്ങളും ഒത്തിരി പേർ\nചോദിച്ചാൽ കുഴപ്പമില്ലേ?'), ('A', 'A', 'ഒരു ടീച്ചർ അല്ലെങ്കിൽ ഒപ്പമുള്ള\nആൾ മാത്രം കോൺടാക്റ്റ് ആവുക.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾക്കായി വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'കൃത്യമായ വിവരം\nഎഴുതി വാങ്ങുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ട്രിപ്പിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒറ്റ കോൺടാക്റ്റ് നല്ലതാണ്. ബോട്ടുമായി സംസാരിക്കാൻ ഒരാളെ മാത്രം ചുമതലപ്പെടുത്താമോ?',
 cap_en='Keep a single point of contact for school trips to avoid confusion. Do you assign one teacher for this?',
 cap_mg='School tripil aashayakkuzhappam ozhivaakan otta contact nallathaanu. Boottumaayi samsarikkan oraale mathram chumathalpeduthaamo?')

duo('scd013', 'college_rep', 'A', 'office', 'കോളേജ് ട്രിപ്പിൽ കുട്ടികളുടെ\nഎണ്ണം അവസാന നിമിഷം മാറിയാൽ?', [('A', 'wide', 'രാഹുലേ, കുട്ടികളുടെ എണ്ണത്തിൽ മാറ്റം\nവന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, എണ്ണം മാറിയാൽ ബോട്ട്\nമാറേണ്ടി വരുമോ?'), ('A', 'A', 'കൃത്യമായ എണ്ണവും വയസ്സും\nആദ്യം തന്നെ നൽകുക.'), ('V', 'wide', 'ഓരോ ബോട്ടിനും അതിന്റേതായ\nപരിമിതികൾ ഉണ്ടല്ലോ.')],
 'എണ്ണവും വയസ്സും\nകൃത്യമായി പറയുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പിൽ കുട്ടികളുടെ എണ്ണം അവസാന നിമിഷം മാറുന്നത് പ്രശ്നമാണ്. ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Last minute changes in student count cause issues on college trips. Do you check this beforehand?',
 cap_mg='College tripil kuttikalude ennam avasana nimisham maarunnathu prashnamanu. Boat book cheyyumbol ithu shraddhikkaaru undo?')

duo('sct014', 'pta_planner', 'A', 'home', '3 കാര്യം: സ്കൂൾ കുട്ടികളുടെ\nസുരക്ഷയ്ക്ക് എന്തൊക്കെ?', [('A', 'wide', 'അരുണേ, സുരക്ഷ ഉറപ്പാക്കാൻ ഏതൊക്കെ\nകാര്യങ്ങൾ നോക്കണം?'), ('V', 'V', 'സ്നേഹേ, എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്\nലഭ്യമാണോ എന്ന് നോക്കണ്ടേ?'), ('A', 'A', 'കുട്ടികൾ ഡെക്കിൽ നിൽക്കുമ്പോൾ\nശ്രദ്ധ വേണം.'), ('V', 'wide', 'ബോട്ട് യാത്രയിൽ ഈ മുൻകരുതലുകൾ\nതീർച്ചയായും എടുക്കണം.')],
 'സുരക്ഷയ്ക്ക്\nമുൻഗണന നൽകുക', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ കുട്ടികളുടെ യാത്രാ സുരക്ഷയ്ക്ക് എന്തൊക്കെ വേണം? ലൈഫ് ജാക്കറ്റും മറ്റ് കാര്യങ്ങളും എങ്ങനെ ഉറപ്പാക്കാം?',
 cap_en="What is needed for school children's trip safety? How to ensure life jackets and other checks?",
 cap_mg='School kuttikalude yaathra surakshakku entokke venam? Life jackettum matru karyangalum engane urappakkaam?')

duo('scd015', 'tuition_centre', 'A', 'balcony', 'ട്യൂഷൻ കുട്ടികളുടെ ട്രിപ്പിൽ\nഭക്ഷണം എങ്ങനെ?', [('A', 'wide', 'വിവേക്, ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ\nഎന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അമ്മൂ, മെനു ഓരോ ബോട്ടിനും\nവ്യത്യസ്തമാണോ?'), ('A', 'A', 'ആവശ്യങ്ങൾ ബോട്ടുമായി മുൻകൂട്ടി\nസംസാരിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി\nതുടരുക.')],
 'ആഹാര കാര്യങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='ട്യൂഷൻ ട്രിപ്പുകളിൽ ഭക്ഷണത്തിന്റെ കാര്യങ്ങൾ എങ്ങനെ പ്ലാൻ ചെയ്യണം? ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യസ്തമായിരിക്കാം.',
 cap_en='How to plan food for tuition trips? Menu can vary for each boat.',
 cap_mg='Tuition tripukalil bhakshanathinte karyangal engane plan cheyyanam? Oro boatinteyum menu vyathyasthamaayirikkaam.')

duo('scd016', 'ncc_nss', 'B', 'park', 'പെർമിഷൻ ലെറ്റർ ഇല്ലാതെ\nയാത്ര പോകാൻ പറ്റുമോ?', [('A', 'wide', 'അനന്തു, സ്ഥാപനത്തിന്റെ അനുമതി പത്രം\nവേണ്ടി വരുമോ?'), ('V', 'V', 'ഗായത്രീ, പെർമിഷൻ ലെറ്റർ നിർബന്ധമാണോ\nഎന്ന് അറിയാമോ?'), ('A', 'A', 'ഓരോ സ്ഥാപനത്തിന്റെയും നിയമങ്ങൾ\nവ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആവശ്യമായ കത്തുകൾ മുൻകൂട്ടി\nശരിയാക്കി വെക്കുക.')],
 'അനുമതി കത്തുകൾ\nകൂടെ കരുതുക', topics.CTAS['school'][0], theme='new',
 cap_ml='വിദ്യാലയങ്ങളിൽ നിന്നുള്ള യാത്രകൾക്ക് അനുമതി കത്തുകൾ ആവശ്യമാണോ? സ്ഥാപനത്തിന്റെ നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en="Are permission letters required for school trips? What are the institution's rules?",
 cap_mg='Vidyalayamnil ninnulla yaathrakalkku anumathi kathukal avashyamaano? Sthapanathinte niyamangal entokkeyaanu?')

duo('scd017', 'school_teacher', 'B', 'jetty', 'ബോർഡിങ് പോയിന്റിൽ സമയം\nതെറ്റിയാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'അജ്മലേ, സമയത്തിന് എത്താതിരുന്നാൽ\nയാത്ര മുടങ്ങുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോർഡിങ് പോയിന്റും സമയവും\nമാറാറുണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും സമയം\nവ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'കൃത്യസമയത്ത് എത്തിച്ചേരാൻ\nശ്രദ്ധിക്കുക.')],
 'സമയക്രമം\nകൃത്യമായി പാലിക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='ബോർഡിങ് സമയവും സ്ഥലവും തെറ്റിയാൽ പ്രയാസമാകും. യാത്ര പുറപ്പെടുന്ന സമയം കൃത്യമായി ചോക്യറിയാമോ?',
 cap_en='Mistiming boarding points causes trouble. Do you check departure times clearly?',
 cap_mg='Boarding samayavum sthalavum thetiyal prayaasamakum. Yaathra purappedunna samayam krithyamaayam chodyariyaamo?')

duo('scd018', 'college_rep', 'A', 'houseboat', 'കോളേജ് ഗ്രൂപ്പിനായി ഈ\n റീൽ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ബൈജൂ, അടുത്ത സുഹൃത്തുക്കൾക്കൊപ്പം\nയാത്ര പ്ലാൻ ചെയ്യുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, യാത്ര പോകുമ്പോൾ ഈ കാര്യങ്ങൾ\nആർക്കെങ്കിലും അറിയാമോ?'), ('A', 'A', 'ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന്\nഇത് ഉപകാരപ്പെടും.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കുക.')],
 'കൂട്ടുകാരന് ഈ\nറീൽ അയക്കൂ', topics.CTAS['school'][0], theme='faq',
 cap_ml='അടുത്തതായി ട്രിപ്പ് പോകുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is planning a trip next.',
 cap_mg='Aduthathaayi trip povaana ningalude koottukaran ee reel ayachu kodukkoo.')

