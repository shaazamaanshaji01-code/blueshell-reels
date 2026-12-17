# school: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd179', 'school_teacher', 'B', 'classroom', 'സ്കൂൾ ട്രിപ്പിന് എല്ലാ കുട്ടികൾക്കും\nലൈഫ് ജാക്കറ്റ് വേണോ?', [('A', 'wide', 'ആദർശേ, സ്കൂൾ ട്രിപ്പിന് ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എല്ലാ കുട്ടികൾക്കും ലൈഫ് ജാക്കറ്റ് വേണോ മാഷേ?'), ('V', 'V', 'നിമ്മീ, തീർച്ചയായും വേണം. നീന്തൽ അറിയുന്നവർക്കും അല്ലാത്തവർക്കും ഇത് നിർബന്ധമാണ്.'), ('A', 'A', 'ചെറിയ കുട്ടികൾക്ക് ഇത് പാകമാകുമോ എന്നൊരു പേടിയുണ്ട്.'), ('V', 'wide', 'അതുകൊണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ കുട്ടികളുടെ എണ്ണവും പ്രായവും കൃത്യമായി പറയണം.'), ('V', 'V', 'അവർക്ക് ചേരുന്ന സൈസ് ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് വാട്സാപ്പിൽ ഉറപ്പ് വരുത്തണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷയുടെ കാര്യത്തിൽ ഒരു വിട്ടുവീഴ്ചയും പാടില്ലല്ലോ.')],
 'കുട്ടികളുടെ പ്രായം\nനേരത്തെ പറയുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ സ്കൂൾ കുട്ടികളുടെ സുരക്ഷയ്ക്ക് ഏറ്റവും പ്രധാനം ലൈഫ് ജാക്കറ്റുകളാണ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് കുട്ടികളുടെ എണ്ണവും പ്രായവും അറിയിക്കാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Safety is the top priority for school boat trips in Alleppey. Always ensure life jackets are available for all children based on their age. Ask the operator for details.',
 cap_mg='School trip-nu pokumbol life jacket nirbandham aanu. Kuttikalude ennavum prayavum mumbu kootti parayanam. സംശയമുണ്ടോ?')

duo('scd180', 'pta_planner', 'B', 'veranda', 'കുട്ടികളെ ഡെക്കിൽ\nഎങ്ങനെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'ബാലാ, പിടിഎ ട്രിപ്പിൽ കുട്ടികൾ അപ്പർ ഡെക്കിൽ കയറുന്നത് അപകടമാണോ?'), ('V', 'V', 'ശാന്തേ, അപകടമല്ല, പക്ഷേ എപ്പോഴും ഒരു മുതിർന്ന ആൾ കൂടെ വേണം.'), ('A', 'A', 'കുട്ടികൾ ഓടിക്കളിക്കാൻ സാധ്യതയുള്ളതുകൊണ്ട് പേടിയുണ്ട്.'), ('V', 'wide', 'ബോട്ടിലെ കൈവരികളുടെ അടുത്തും ഗോവണിയിലും കുട്ടികളെ തനിച്ച് വിടരുത്.'), ('V', 'V', 'ട്രിപ്പ് കഴിയുന്നത് വരെ അധ്യാപകരോ രക്ഷിതാക്കളോ കുട്ടികളുടെ ഒപ്പം തന്നെ ഉണ്ടാവണം.'), ('A', 'wide', 'അപ്പർ ഡെക്കിൽ എപ്പോഴും ഒരാൾ കാവൽ നിൽക്കുന്നതാണ് നല്ലത്.')],
 'ഡെക്കിൽ കുട്ടികളെ\nതനിച്ച് വിടരുത്', topics.CTAS['school'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ കുട്ടികൾ അപ്പർ ഡെക്കിൽ നിൽക്കുമ്പോൾ പ്രത്യേകം ശ്രദ്ധിക്കണം. കൈവരികളുടെ അരികിൽ കുട്ടികളെ തനിച്ച് വിടാതെ എപ്പോഴും നിരീക്ഷിക്കുക. ആലപ്പുഴ യാത്രകൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en='Supervise children at all times on the houseboat deck. Ensure an adult is always present near the railings and stairs for a safe trip. Message us for tips.',
 cap_mg='Houseboat-il kuttikale eppozhum sradhikkanam. Upper deck-il thirakku koottathe nokkanam. Alleppey trip plan cheyyunno?')

duo('scd181', 'college_rep', 'A', 'ferry', 'കോളേജ് ട്രിപ്പിന്\nഒരു കോൺടാക്ട് പേഴ്സൺ മതിയോ?', [('A', 'wide', 'ടോണീ, കോളേജ് ഗ്രൂപ്പ് ബുക്കിംഗിന് എല്ലാവരും സംസാരിക്കണോ അതോ ഒരാൾ മതിയോ?'), ('V', 'V', 'മീരേ, ഒരാൾ മാത്രം സംസാരിക്കുന്നതാണ് എപ്പോഴും നല്ലത്.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? എല്ലാവർക്കും കാര്യങ്ങൾ അറിയണ്ടേ?'), ('V', 'wide', 'പലരും പല കാര്യങ്ങൾ ചോദിച്ചാൽ കൺഫ്യൂഷൻ ഉണ്ടാകും. ഒരാൾ മാത്രം ഡീൽ ചെയ്യുക.'), ('V', 'V', 'ഹെഡ് കൗണ്ടും ഭക്ഷണത്തിന്റെ കാര്യങ്ങളും ഒരാൾ വഴി വാട്സാപ്പിൽ ഉറപ്പിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, കമ്മ്യൂണിക്കേഷൻ ഗ്യാപ്പ് വരാതിരിക്കാൻ അത് സഹായിക്കും.')],
 'ഒരാൾ മാത്രം\nആശയവിനിമയം നടത്തുക', topics.CTAS['school'][0], theme='new',
 cap_ml='കോളേജ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാളെ മാത്രം കോർഡിനേറ്റർ ആയി നിശ്ചയിക്കുന്നത് ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഹൗസ്ബോട്ട് യാത്രകളെക്കുറിച്ച് അറിയാൻ വീഡിയോ കാണൂ.',
 cap_en='Assign a single contact person for college group bookings to avoid confusion. Confirm all details like head count and food via WhatsApp. Follow for more tips.',
 cap_mg='College trip plan cheyyumbol oraal mathram samsarikunnathaanu nallathu. Details ellam WhatsApp-il chodichu manassilaakkuka.')

duo('scd182', 'tuition_centre', 'B', 'canal', 'ട്യൂഷൻ ട്രിപ്പിന്\nപെർമിഷൻ ലെറ്റർ നിർബന്ധമാണോ?', [('A', 'wide', 'സുനിലേ, ട്യൂഷൻ സെന്ററിൽ നിന്ന് കുട്ടികളെ കൊണ്ടുപോകുമ്പോൾ പെർമിഷൻ ലെറ്റർ വേണോ?'), ('V', 'V', 'പ്രിയേ, അത് നിങ്ങളുടെ സ്ഥാപനത്തിന്റെ നിയമങ്ങൾ അനുസരിച്ചാണ് തീരുമാനിക്കേണ്ടത്.'), ('A', 'A', 'ബോട്ടുകാർക്ക് അങ്ങനെയൊരു ഡിമാൻഡ് ഉണ്ടോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും ഓരോ രീതിയാണ്. ബുക്ക് ചെയ്യുമ്പോൾ ഇത് ചോദിക്കണം.'), ('V', 'V', 'സ്ഥാപനത്തിന്റെ ലെറ്റർ ഹെഡിൽ നൽകേണ്ടി വരുമെന്ന് മുൻകൂട്ടി കരുതുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'അതെയല്ലേ, മുൻകൂട്ടി ചോദിച്ചാൽ അവസാന നിമിഷം ടെൻഷൻ ഒഴിവാക്കാം.')],
 'സ്ഥാപനത്തിന്റെ അനുമതി\nഉറപ്പാക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിൽ നിന്നുള്ള യാത്രകൾക്ക് സ്ഥാപനത്തിന്റെ അനുമതി പത്രം ആവശ്യമുണ്ടോ എന്ന് മുൻകൂട്ടി തിരക്കുക. ഓരോ ബോട്ടിനും നിയമങ്ങൾ വ്യത്യസ്തമായിരിക്കും. ആലപ്പുഴ വിശേഷങ്ങൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en='Check if your institution requires a permission letter for the boat trip. Rules vary by operator, so confirm this during booking. Send a message for help.',
 cap_mg='Tuition centre trip-nu permission letter venamo ennu munbe chodikkanam. Oro boat-inum oro reethi aayirikkum. Trip plan cheyyunno?')

duo('scd183', 'ncc_nss', 'B', 'jetty', 'എൻസിസി ക്യാമ്പിന്\nഭക്ഷണത്തിന് എന്ത് ചെയ്യും?', [('A', 'wide', 'അജ്മലേ, എൻസിസി യൂണിറ്റിന് വേണ്ടി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഭക്ഷണം എങ്ങനെയാകും?'), ('V', 'V', 'ഫാത്തിമാ, മെനു നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം. വെജിറ്റേറിയൻ വേണോ എന്ന് പറയണം.'), ('A', 'A', 'കുട്ടികൾക്ക് ഇഷ്ടപ്പെട്ട ഭക്ഷണം കിട്ടുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും ഓരോ മെനുവാണ്. അത് മാറ്റാൻ പറ്റുമോ എന്ന് ചോദിക്കുക.'), ('V', 'V', 'എന്തൊക്കെ വിഭവങ്ങൾ ഉണ്ടാവുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ ഒരു വ്യക്തത ഉണ്ടാവുന്നത് നല്ലതാണ്.')],
 'ഭക്ഷണ മെനു\nഎഴുതി വാങ്ങുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ നേരത്തെ ധാരണ വേണം. മെനുവും വിഭവങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക. ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രകൾ പ്ലാൻ ചെയ്യാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en='Always confirm the food menu in writing via WhatsApp for group trips. Ask about vegetarian options and specific dishes beforehand. Follow for more Alleppey tips.',
 cap_mg='NCC trip-nu food menu munbe chodichu manassilaakkanam. Vegetarian venamenkil athu mumbu parayuka. Alleppey trip-nu ithu sradhikkoo.')

duo('scd184', 'school_teacher', 'A', 'office', 'സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന\nടീച്ചർമാർ ഈ റീൽ കാണൂ', [('A', 'wide', 'രാഹുലേ, ടീച്ചറെ, സ്കൂൾ ട്രിപ്പിന് ബോർഡിംഗ് പോയിന്റും സമയവും എങ്ങനെ അറിയും?'), ('V', 'V', 'നേഹേ, അത് ബുക്കിംഗ് സമയത്ത് തന്നെ ചോദിക്കണം. ഓരോ ബോട്ടിനും മാറാം.'), ('A', 'A', 'സമയത്തിന് എത്തിയില്ലെങ്കിൽ ട്രിപ്പ് സമയം കുറയുമോ?'), ('V', 'wide', 'അതെ, ചെക്ക് ഇൻ സമയം വൈകിയാൽ ക്രൂയിസിംഗ് സമയം കുറയാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'കൃത്യം എവിടെയാണ് എത്തേണ്ടതെന്ന് ലൊക്കേഷൻ വാട്സാപ്പിൽ വാങ്ങണം.'), ('A', 'wide', 'അപ്പൊ സമയനിഷ്ഠ പാലിച്ചാൽ മാത്രമേ മുഴുവൻ സമയവും ആസ്വദിക്കാൻ പറ്റൂ.')],
 'ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന\nടീച്ചർക്ക് അയക്കൂ', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ടീച്ചർമാർക്കായി ഈ വീഡിയോ. ബോർഡിംഗ് പോയിന്റും സമയവും കൃത്യമായി മനസ്സിലാക്കാൻ ഈ റീൽ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential tips for teachers planning a school boat trip. Share this reel with a teacher who is organizing a tour soon.',
 cap_mg='School trip plan cheyyunna teacher-mar ithu sradhikkanam. Boarding point-um timing-um mumbu chodikkanam. Ee reel teacher-maril ethikkoo.')

