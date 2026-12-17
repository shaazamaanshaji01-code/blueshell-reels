# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd227', 'startup_team', 'A', 'jetty', 'ഓഫീസ് ട്രിപ്പിന് ഇൻവോയ്സ് വേണോ?\nബുക്കിംഗിന് മുൻപേ പറയണം', [('A', 'wide', 'അജ്മലേ, സ്റ്റാർട്ടപ്പ് ടീമിന് വേണ്ടി ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഇൻവോയ്സ് കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, തീർച്ചയായും കിട്ടും, പക്ഷേ ബുക്ക് ചെയ്യുന്നതിന് മുൻപേ അത് പറയണം.'), ('A', 'A', 'അതെന്താ ലാസ്റ്റ് ചോദിച്ചാൽ തരാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'wide', 'ജിഎസ്ടി ഇൻവോയ്സ് എല്ലാ ഓപ്പറേറ്റർമാരും തരണമെന്നില്ല, അത് മുൻപേ ചോദിക്കണം.'), ('V', 'V', 'പേയ്മെന്റ് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇക്കാര്യം വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'എന്നാൽ ശരി, ഇൻവോയ്സ് കാര്യം ഇപ്പോഴേ ചോദിക്കാം.')],
 'ഇൻവോയ്സ് കാര്യം\nആദ്യം തന്നെ പറയൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ഓഫീസ് ആവശ്യങ്ങൾക്കായി ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഇൻവോയ്സ് ആവശ്യമുണ്ടോ? ബുക്കിംഗ് സമയത്ത് തന്നെ ഇത് ചോദിച്ചു ഉറപ്പാക്കണം. അക്കൗണ്ടിംഗ് എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Need a GST invoice for your office trip in an Alleppey houseboat? Make sure to confirm this with the operator before making any payment. Does your office require an invoice?',
 cap_mg='Office trip-nu invoice venamennundel booking samayathu thanne parayanam. Alappuzha houseboat operators-odu ithu munpe chodichu urappikkaam. Invoice veno?')

duo('cpd228', 'client_hosting', 'A', 'houseboat', 'ക്ലയന്റിനെ ഹൗസ്ബോട്ടിൽ കൊണ്ടുപോകുമ്പോൾ\nഈ ഒരു കാര്യം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബൈജൂ, വിദേശത്തുനിന്നു വരുന്ന ക്ലയന്റിന് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ പ്രത്യേക ശ്രദ്ധ വേണം, അത് മുൻപേ പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'സാധാരണ കിട്ടുന്ന മീൻ കറിയും ചോറും മതിയോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും ഓരോ മെനു ആയിരിക്കും. അത് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെങ്കിൽ അതും വാട്സാപ്പിൽ എഴുതി നൽകണം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, മെനു ഇപ്പോഴേ ചോദിച്ചു വാങ്ങാം.')],
 'ഭക്ഷണക്രമം നേരത്തെ\nചോദിച്ചു വാങ്ങൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റുകൾക്കായി ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര ഒരുക്കുമ്പോൾ ഭക്ഷണത്തിന് വലിയ പ്രാധാന്യമുണ്ട്. ഓരോ ബോട്ടിനും വ്യത്യസ്ത മെനു ആയിരിക്കും. അത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en="Hosting a client on an Alleppey houseboat? Food preferences vary, so always ask for the menu in advance and confirm special requirements via WhatsApp. What's your client's favorite food?",
 cap_mg='Client trip plan cheyyumpol food menu munkootti chodichu manassilaakkanam. Alappuzha houseboat-il oro idathum menu vyathyasamaayirikkum. Ningal menu chodicho?')

duo('cpd230', 'award_trip', 'A', 'sunset', 'സെഷനുകൾ പ്ലാൻ ചെയ്യുന്നുണ്ടോ?\nബോട്ടിലെ സൗകര്യം ചോദിക്കണം', [('A', 'wide', 'ലിജോ, അവാർഡ് വിന്നേഴ്സിന് വേണ്ടി ബോട്ടിൽ ഒരു ചെറിയ മീറ്റിംഗ് നടത്താമോ?'), ('V', 'V', 'രശ്മീ, നടത്താം, പക്ഷേ അതിനുള്ള സൗകര്യം ആ ബോട്ടിൽ ഉണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'എല്ലാ ഹൗസ്ബോട്ടിലും മീറ്റിംഗ് ഏരിയ കാണില്ലേ?'), ('V', 'wide', 'ഇല്ല, സീറ്റിംഗ് അറേഞ്ച്മെന്റ്സ് ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'എത്ര പേർക്ക് ഇരിക്കാം എന്നതും ചാർജിംഗ് പോയിന്റുകളും മുൻപേ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഇത് മുൻകൂട്ടി പ്ലാൻ ചെയ്യുന്നതാണ് നല്ലത്.')],
 'സീറ്റിംഗ് സൗകര്യം\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് യാത്രകളിൽ ചെറിയ സെഷനുകൾ പ്ലാൻ ചെയ്യുന്നുണ്ടെങ്കിൽ ഹൗസ്ബോട്ടിലെ സൗകര്യങ്ങൾ മുൻപേ ചോദിക്കണം. സീറ്റിംഗ് അറേഞ്ച്മെന്റ്സ് ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടാം. നിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Planning a session on an Alleppey houseboat for your award winners? Check seating and power facilities in advance as they vary by boat. Have you planned your session yet?',
 cap_mg='Houseboat-il meeting plan cheyyunnuണ്ടോ? Seating facility oro boat-ilum vyathyasamaayirikkum. Booking-nu munpu ithu chodichu urappikkaam. Session undo?')

duo('cpd231', 'hr_planner', 'B', 'balcony', 'ടീം യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ\nഒരാൾ മാത്രം സംസാരിക്കൂ', [('A', 'wide', 'വിവേക്, ടീം ട്രിപ്പ് ബുക്ക് ചെയ്യാൻ എല്ലാവരും കൂടി ഓരോന്ന് ചോദിച്ചാൽ മതിയോ?'), ('V', 'V', 'അമ്മൂ, അത് വലിയ കൺഫ്യൂഷൻ ഉണ്ടാക്കും, ഒരു സിംഗിൾ കോൺടാക്റ്റ് മതി.'), ('A', 'A', 'അതെന്താ അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'പലരും പല കാര്യങ്ങൾ ചോദിക്കുമ്പോൾ വിവരങ്ങൾ കൈമാറുന്നതിൽ തെറ്റ് വരാം.'), ('V', 'V', 'ഒരാൾ മാത്രം സംസാരിച്ച് കാര്യങ്ങൾ വാട്സാപ്പിൽ കുറിച്ചു വെക്കുക.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ മാത്രം കാര്യങ്ങൾ ചോദിച്ചു തീരുമാനിക്കാം.')],
 'സിംഗിൾ കോൺടാക്റ്റ്\nകാര്യങ്ങൾ എളുപ്പമാക്കും', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരാൾ മാത്രം വിവരങ്ങൾ ചോദിക്കുന്നതാണ് നല്ലത്. നിങ്ങളുടെ ടീമിലെ ആ പ്ലാനർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en="Avoid confusion during group bookings! Assign one person as the single point of contact for your Alleppey houseboat trip. Send this to your team's designated trip planner.",
 cap_mg='Team trip plan cheyyumpol confusion ozhivaakkan oraal mathram samsaarikkoo. Ningalude koottathile aa planner-ku ee video ayachu kodukkoo.')

duo('cpt232', 'offsite_day', 'A', 'office', '3 കാര്യം: ഓഫീസ് ട്രിപ്പിന്\nബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ട്രിപ്പിന് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ആദ്യം തന്നെ കൃത്യമായ ആളുകളുടെ എണ്ണം ഓപ്പറേറ്ററെ അറിയിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'എസി വർക്ക് ചെയ്യുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യാസമായിരിക്കും, അത് ചോദിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, റിപ്പോർട്ടിംഗ് സമയം കൃത്യമായി ടീമിനെ അറിയിക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര ഉഷാറാകും അല്ലേ?')],
 'കൃത്യമായി പ്ലാൻ ചെയ്യൂ\nയാത്ര ഉഷാറാക്കൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ഓഫീസ് ട്രിപ്പിനായി ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ മറക്കരുത്. ആളുകളുടെ എണ്ണം, എസി സമയം, റിപ്പോർട്ടിംഗ് ടൈം എന്നിവ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en="Booking an Alleppey houseboat for an office trip? Remember these 3 tips: confirm headcount, check AC timings, and set a clear reporting time. What's your top tip for trips?",
 cap_mg='Office trip-nu houseboat book cheyyumpol ee 3 karyam shradhikkuka. Headcount, AC timing, pinne reporting time. Ithu munpe chodichu urappikkaam. Ready aano?')

