# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd117', 'hr_planner', 'A', 'office', 'ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ\nഓവർനൈറ്റ് ആണോ നല്ലത്?', [('A', 'wide', 'രാഹുലേ, ടീം ഔട്ടിംഗിന് എല്ലാവർക്കും ഇഷ്ടപ്പെടുന്ന ഒരു പ്ലാൻ എങ്ങനെ ഉണ്ടാക്കും?'), ('V', 'V', 'നേഹേ, അത് നിങ്ങളുടെ ഗ്രൂപ്പിന്റെ സ്വഭാവം അനുസരിച്ചിരിക്കും, സമയം ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ഡേ ക്രൂയിസ് ആണോ ഓവർനൈറ്റ് ആണോ എന്ന് ആദ്യം തീരുമാനിക്കൂ.'), ('V', 'wide', 'സമയവും സൗകര്യവും ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പാക്കുന്നത് നന്നായിരിക്കും.')],
 'ഗ്രൂപ്പിന് ചേരുന്നത്\nആദ്യം ഉറപ്പിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അല്ലെപ്പിയിൽ ഒരു ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഡേ ക്രൂയിസ് ആണോ ഓവർനൈറ്റ് ആണോ വേണ്ടതെന്ന് കൃത്യമായി തീരുമാനിക്കണം. ഓരോ ബോട്ടിനും സമയക്രമം വ്യത്യസ്തമായിരിക്കും. ഇത് മുൻകൂട്ടി ചോദിക്കൂ.',
 cap_en='Decide between a day cruise or overnight stay for your Alleppey houseboat trip. Check the timings with the operator beforehand as they vary. Have you decided your trip type?',
 cap_mg='Alleppey-il houseboat trip plan cheyyumpol day cruise aano overnight aano vendathennu fix cheyyanam. Timings munpe chodichu urappikkaam. Day cruise aano overnight aano nallath?')

duo('cpd118', 'startup_team', 'A', 'houseboat', 'ഓഫീസ് ട്രിപ്പിന് ഇൻവോയ്സ് വേണം:\nഎപ്പോൾ പറയണം?', [('A', 'wide', 'ബൈജൂ, നമ്മുടെ സ്റ്റാർട്ടപ്പ് ട്രിപ്പിന് ഇൻവോയ്സ് കിട്ടാൻ എന്തെങ്കിലും ബുദ്ധിമുട്ടുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ല, പക്ഷേ ബുക്കിംഗിന് മുൻപ് തന്നെ ഇക്കാര്യം അവരോട് പറയണം.'), ('A', 'A', 'ജിഎസ്ടി വിവരങ്ങൾ മുൻകൂട്ടി നൽകിയാൽ കാര്യങ്ങൾ എളുപ്പമാകും.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് പിന്നീട് ആശയക്കുഴപ്പം ഒഴിവാക്കും.')],
 'ഇൻവോയ്സ് കാര്യങ്ങൾ\nനേരത്തെ പറയൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഇൻവോയ്സ് ആവശ്യമുണ്ടെങ്കിൽ ബുക്കിംഗ് സമയത്ത് തന്നെ അത് അറിയിക്കുക. ജിഎസ്ടി വിവരങ്ങൾ മുൻകൂട്ടി നൽകുന്നത് കൃത്യമായ ബില്ല് ലഭിക്കാൻ സഹായിക്കും. നിങ്ങൾ ഇൻവോയ്സ് ചോദിക്കാറുണ്ടോ?',
 cap_en='If you need an invoice for your houseboat trip, inform the operator during booking. Providing GST details early ensures a smooth process. Do you always ask for an invoice?',
 cap_mg='Houseboat yathrayil invoice aavishyamundenkil booking samayathu thanne parayanam. GST details munkootti nalkunnath nallathaanu. Ningal invoice chodikkaarundo?')

duo('cpd119', 'client_hosting', 'A', 'jetty', 'ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ\nഭക്ഷണം എങ്ങനെ പ്ലാൻ ചെയ്യണം?', [('A', 'wide', 'അജ്മലേ, പുറത്തുനിന്നുള്ള ക്ലയന്റ് വരുമ്പോൾ ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ ടെൻഷൻ ഉണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, മെനുവിൽ എന്തൊക്കെ ഉണ്ടെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('A', 'A', 'വെജിറ്റേറിയൻ അല്ലെങ്കിൽ മറ്റ് പ്രത്യേക ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ നേരത്തെ അറിയിക്കാം.'), ('V', 'wide', 'ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ വിട്ടുവീഴ്ചയില്ലാത്ത പ്ലാനിംഗ് ആണ് വേണ്ടത്.')],
 'ഭക്ഷണ ക്രമീകരണം\nനേരത്തെ അറിയിക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അല്ലെപ്പി ഹൗസ്ബോട്ട് യാത്രയിൽ ക്ലയന്റിന് നൽകുന്ന ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ പ്രത്യേക ശ്രദ്ധ വേണം. മെനുവും പ്രത്യേക ഭക്ഷണ ആവശ്യങ്ങളും മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങളുടെ ക്ലയന്റിന് ഏത് ഭക്ഷണമാണ് ഇഷ്ടം?',
 cap_en='Special attention is needed for food when hosting clients on an Alleppey houseboat. Ask for the menu and mention dietary needs early. What food does your client prefer?',
 cap_mg='Alleppey houseboat yathrayil client-nu nalkunna bhakshanam mumpu thanne plan cheyyunathaanu nallath. Menu chodichu manassilaakkuka. Client-nu veg aano non-veg aano ishtam?')

duo('cpd120', 'offsite_day', 'A', 'canal', 'ബോർഡിംഗ് പോയിന്റ് എവിടെയാണ്?\nഇത് ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'സുനിലേ, ടീം മെമ്പേഴ്സ് എല്ലാവരും പലയിടങ്ങളിൽ നിന്നാണ് വരുന്നത്, എവിടെ എത്തണം?'), ('V', 'V', 'പ്രിയേ, ബോട്ട് എവിടെ നിന്നാണ് പുറപ്പെടുന്നത് എന്ന് കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിനും ഓരോ ബോർഡിംഗ് പോയിന്റ് ആയിരിക്കും, ലൊക്കേഷൻ വാങ്ങൂ.'), ('V', 'wide', 'കൃത്യസമയത്ത് എത്താൻ ലൊക്കേഷൻ മാപ്പ് മുൻകൂട്ടി വാട്സാപ്പിൽ വാങ്ങുന്നത് നന്നായിരിക്കും.')],
 'ലൊക്കേഷൻ മാപ്പ്\nനേരത്തെ വാങ്ങൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്ര തുടങ്ങുന്ന സ്ഥലം കൃത്യമായി മനസ്സിലാക്കുന്നത് യാത്ര എളുപ്പമാക്കും. ഓരോ ബോട്ടിനും വ്യത്യസ്ത ബോർഡിംഗ് പോയിന്റുകൾ ആയിരിക്കും. ലൊക്കേഷൻ മാപ്പ് ചോദിച്ചു വാങ്ങാറുണ്ടോ?',
 cap_en='Knowing the exact boarding point is crucial for your houseboat trip. Different boats have different starting points. Do you ask for the location map in advance?',
 cap_mg='Houseboat yathra thudanguna sthalam krithyamayi manassilaakkuka. Oro bottinum vyathyastha boarding point aayirikkum. Ningal location map chodikkaarundo?')

duo('cpd121', 'award_trip', 'A', 'sunset', 'അവാർഡ് യാത്രയിൽ എത്ര പേർക്ക്\nഒരു ബോട്ടിൽ കയറാം?', [('A', 'wide', 'ലിജോ, വിന്നേഴ്സിനെ കൊണ്ടുപോകുമ്പോൾ എല്ലാവർക്കും ഒരു ബോട്ടിൽ തന്നെ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, ഓരോ ബോട്ടിനും അനുവദനീയമായ ആളുകളുടെ എണ്ണത്തിൽ മാറ്റമുണ്ടാകും.'), ('A', 'A', 'മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ അതിഥി പട്ടിക ഓപ്പറേറ്റർക്ക് നൽകുന്നത് നന്നായിരിക്കും.')],
 'അതിഥികളുടെ എണ്ണം\nകൃത്യമായി പറയൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ അതിഥികളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ഓരോ ബോട്ടിനും അതിന്റേതായ പരിധികളുണ്ട്. മുറികളുടെ എണ്ണവും സൗകര്യങ്ങളും മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങളുടെ ഗ്രൂപ്പിൽ എത്ര പേരുണ്ട്?',
 cap_en='The number of guests is key for a houseboat trip. Each boat has its own capacity and room count. Check these details before booking. How many people are in your group?',
 cap_mg='Houseboat yathrayil aalukalude ennam valare pradhaanam aanu. Room count-um guest limit-um munpe chodikkuka. Ningalude group-il ethra perundu?')

duo('cpd122', 'startup_team', 'B', 'balcony', 'സ്റ്റാർട്ടപ്പ് യാത്രയ്ക്ക്\nസിംഗിൾ കോൺടാക്റ്റ് വേണോ?', [('A', 'wide', 'വിവേക്, ടീമിലെ എല്ലാവരും ഓരോന്ന് ചോദിച്ചാൽ കാര്യങ്ങൾ ആകെ കുഴപ്പത്തിലാകില്ലേ?'), ('V', 'V', 'അമ്മൂ, അതുകൊണ്ടാണ് ടീമിൽ നിന്ന് ഒരാളെ മാത്രം കോൺടാക്റ്റ് പോയിന്റ് ആക്കുന്നത്.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കാര്യങ്ങൾ സംസാരിക്കാൻ ഒരാളെ മാത്രം ചുമതലപ്പെടുത്തൂ.'), ('V', 'wide', 'ഇത് ആശയവിനിമയം എളുപ്പമാക്കാനും തെറ്റുകൾ ഒഴിവാക്കാനും സഹായിക്കും.')],
 'ബിസിനസ് നടത്തുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പ് ടീം ഔട്ടിംഗുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാളെ മാത്രം കോൺടാക്റ്റ് പോയിന്റ് ആക്കുന്നത് ആശയക്കുഴപ്പം ഒഴിവാക്കും. ഇത് കാര്യങ്ങൾ വേഗത്തിൽ നീങ്ങാൻ സഹായിക്കും. ബിസിനസ് നടത്തുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Having a single point of contact simplifies communication during startup team outings. It helps avoid confusion and speeds up decisions. Send this to a friend who runs a business.',
 cap_mg='Startup team outing plan cheyyumpol oraale maathram contact point aakkunnath nallathaanu. Ith confusion ozhivaakkaan sahaayikkum. Business nadathunna ningalude koottukaaranu ith ayachu kodukkuka.')

duo('cpt123', 'offsite_day', 'A', 'veranda', '3 കാര്യം: ടീം മീറ്റിംഗുകൾ\nഹൗസ്ബോട്ടിൽ പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ബാലാ, യാത്രയ്ക്കിടയിൽ ചെറിയ സെഷനുകൾ നടത്താൻ ഹൗസ്ബോട്ടിൽ സൗകര്യമുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, ഉണ്ട്, പക്ഷേ ആവശ്യമായ സൗകര്യങ്ങൾ ഉണ്ടെന്ന് മുൻകൂട്ടി ഉറപ്പാക്കണം.'), ('A', 'A', 'സെഷൻ സമയം, ഇരിപ്പിടങ്ങൾ, വൈദ്യുതി എന്നിവയെക്കുറിച്ച് ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് പിന്നീട് സഹായകമാകും.')],
 'സെഷൻ സൗകര്യങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിൽ ടീം മീറ്റിംഗുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ഇരിപ്പിടങ്ങളും മറ്റ് സൗകര്യങ്ങളും ഉണ്ടെന്ന് ഉറപ്പാക്കണം. ഓരോ ബോട്ടിനും ഈ സൗകര്യങ്ങൾ വ്യത്യസ്തമായിരിക്കും. നിങ്ങൾ ഇത്തരം മീറ്റിംഗുകൾ പ്ലാൻ ചെയ്യാറുണ്ടോ?',
 cap_en='When planning team meetings on a houseboat, ensure seating and power facilities are available. These vary by boat, so check in advance. Do you plan such meetings?',
 cap_mg='Houseboat-il team meeting plan cheyyumpol irippidangalum mattu soukaryangalum undennu urappikkaanam. Oro bottinum ith vyathyastham aayirikkum. Ningal meeting plan cheyyaarundo?')

