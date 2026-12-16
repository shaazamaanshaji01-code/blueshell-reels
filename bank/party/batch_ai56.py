# party: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd243', 'birthday', 'A', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ ആഘോഷിക്കാൻ\nപറ്റുമോ? ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ വെച്ച് ഒരു ബർത്ത്ഡേ ആഘോഷിക്കാൻ നോക്കുന്നുണ്ട്. നടക്കുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും! പക്ഷെ ഡെക്കറേഷൻ ഒക്കെ ചെയ്യാൻ പറ്റുമോ എന്ന് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'കേക്ക് ഒക്കെ അവർ തരുമോ അതോ നമ്മൾ കൊണ്ട് വരണോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും ഓരോ രീതിയാണ്. കേക്കും സർപ്രൈസും അവർ ചെയ്യുമോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു ഉറപ്പ് വരുത്തുന്നത് ആണ് നല്ലത്.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ ഇപ്പോൾ തന്നെ വിളിച്ച് ഡീറ്റെയിൽസ് ചോദിക്കാം.')],
 'ആഘോഷം പ്ലാൻ ചെയ്യും മുൻപ്\nവാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ ഒരു ബർത്ത്ഡേ ആഘോഷം ആഗ്രഹമുണ്ടോ? ബുക്കിംഗിന് മുൻപ് ഡെക്കറേഷൻ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കൂ. ആഘോഷം ഉഷാറാക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുമല്ലോ?',
 cap_en='Planning a birthday on an Alleppey houseboat? Ask about decorations and cake arrangements before booking. Have you planned a celebration on a boat yet?',
 cap_mg='Alleppey houseboat-il birthday celebrate cheyyan plan undo? Booking-nu munpu ellam chodichu manassilaakku. Ningal celebration boat-il cheythittundo?')

duo('ptd244', 'anniversary', 'A', 'sunset', 'ആനിവേഴ്സറി സർപ്രൈസ് സൺസെറ്റിൽ\nവേണോ? ഇതാണ് വഴി', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സൺസെറ്റ് സമയത്ത് ഒരു സർപ്രൈസ് കൊടുക്കാൻ പറ്റിയ ബോട്ട് ഏതാണ്?'), ('V', 'V', 'രശ്മീ, ബോട്ട് ഏതായാലും സർപ്രൈസ് ടൈമിംഗ് ഓപ്പറേറ്ററുമായി നേരത്തെ സംസാരിക്കണം.'), ('A', 'A', 'സൺസെറ്റ് കാണുന്ന സമയത്ത് തന്നെ കേക്ക് മുറിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, പക്ഷെ ആ സമയത്ത് ബോട്ട് എവിടെ ആയിരിക്കും എന്ന് ചോദിക്കണം.'), ('V', 'V', 'റൂട്ടും സമയവും നേരത്തെ എഴുതി വാങ്ങിയാൽ പ്ലാൻ പാളിപ്പോകില്ല.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു കൺഫേം ചെയ്യാം.')],
 'സർപ്രൈസ് ടൈമിംഗ് നേരത്തെ\nവാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി യാത്രയിൽ സൺസെറ്റ് സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നവർ ഇത് ശ്രദ്ധിക്കൂ. റൂട്ടും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Planning an anniversary surprise during sunset? Make sure to confirm the timing and route with the operator on WhatsApp. When is your next trip?',
 cap_mg='Anniversary surprise sunset-il plan cheyyunno? Timing-um route-um munbe chodichu urappikkaan marakkalle. Next trip eppozaanu?')

duo('ptd245', 'proposal', 'B', 'jetty', 'പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാനുണ്ടോ?\nഈ കാര്യം അറിഞ്ഞിരിക്കണം', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാനുണ്ട്. എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, ഡെക്കറേഷൻ നിങ്ങൾ ചെയ്യണോ അതോ അവർ ചെയ്യുമോ എന്ന് ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'നമുക്ക് സ്വന്തമായി എന്തെങ്കിലും ചെയ്യാൻ അനുവാദം ഉണ്ടാകുമോ?'), ('V', 'wide', 'ചില ബോട്ടുകളിൽ നിയന്ത്രണങ്ങൾ ഉണ്ടാകും, അത് നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'വാട്സാപ്പിൽ കാര്യങ്ങൾ ചോദിക്കുമ്പോൾ ഡെക്കറേഷൻ ഫോട്ടോസ് അയക്കാൻ പറയൂ.'), ('A', 'wide', 'അത് ശരിയാണ്, എങ്കിൽ ഫോട്ടോസ് നോക്കി ബോട്ട് തീരുമാനിക്കാം.')],
 'നിങ്ങളുടെ സ്പെഷ്യൽ ദിവസം\nനേരത്തെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർക്കായി ചില ടിപ്സ്. ഡെക്കറേഷൻ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുന്നത് നന്നായിരിക്കും. ആഘോഷം ഗംഭീരമാക്കാൻ നിങ്ങൾ തയ്യാറാണോ?',
 cap_en='Tips for planning a proposal on a houseboat. Always ask about decoration rules and options before you book. Are you ready for the big day?',
 cap_mg='Houseboat-il propose cheyyan plan undo? Decoration rules munbe chodichu manassilaakkuka. Celebration gamberam aakaan ready aano?')

duo('ptd247', 'baby_shower', 'B', 'veranda', 'ബോട്ടിൽ ബേബി ഷവർ?\nസുരക്ഷയാണ് പ്രധാനം', [('A', 'wide', 'ബാലാ, ഹൗസ്ബോട്ടിൽ ഒരു ബേബി ഷവർ നടത്താൻ പറ്റുമോ? സുരക്ഷിതമാണോ?'), ('V', 'V', 'ശാന്തേ, തീർച്ചയായും, പക്ഷെ ബോർഡിംഗ് സമയത്ത് മുതിർന്നവർക്ക് സഹായം വേണം.'), ('A', 'A', 'ഡെക്കിൽ ഒക്കെ നടക്കുമ്പോൾ കൂടുതൽ ശ്രദ്ധിക്കണോ?'), ('V', 'wide', 'അതെ, വശങ്ങളിൽ കമ്പികൾ ഉണ്ടെങ്കിലും എപ്പോഴും ശ്രദ്ധ വേണം.'), ('V', 'V', 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ഉണ്ടെന്ന് ഉറപ്പ് വരുത്തണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷാ കാര്യങ്ങൾ ചോദിച്ചിട്ട് ബുക്ക് ചെയ്യാം.')],
 'ആഘോഷങ്ങൾക്കൊപ്പം സുരക്ഷയ്ക്കും\nപ്രാധാന്യം നൽകുക', topics.CTAS['party'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിലെ ആഘോഷങ്ങളിൽ സുരക്ഷയ്ക്കാണ് മുൻഗണന നൽകേണ്ടത്. ബോർഡിംഗ് സമയത്തും ബോട്ടിൽ നടക്കുമ്പോഴും ശ്രദ്ധിക്കുക. നിങ്ങൾ ഒരു ആഘോഷം പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Safety first during celebrations on a houseboat. Take extra care during boarding and while moving around the deck. Planning a celebration soon?',
 cap_mg='Houseboat celebration-il safety-kku pradhaanyam nalkuka. Boarding samayathum boat-il nadakkumbozhum shradhikkanam. Celebration plan cheyyunno?')

duo('ptd248', 'anniversary', 'B', 'home', 'ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ\nചെയ്യുന്നവർ ഇത് കാണൂ', [('A', 'wide', 'അരുണേ, ആനിവേഴ്സറിക്ക് സർപ്രൈസ് ആയി കേക്ക് കിട്ടാൻ എന്താണ് ചെയ്യുക?'), ('V', 'V', 'സ്നേഹേ, നിങ്ങൾ കൊണ്ട് വരണോ അതോ അവർ തരുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'മെനുവിൽ എന്തെങ്കിലും മാറ്റം വരുത്താൻ പറ്റുമോ?'), ('V', 'wide', 'പല ബോട്ടിലും മെനു വ്യത്യാസപ്പെടും, അത് നേരത്തെ എഴുതി വാങ്ങണം.'), ('V', 'V', 'എല്ലാം ഒരു വാട്സാപ്പ് മെസ്സേജ് ആയി കയ്യിൽ ഉണ്ടെങ്കിൽ തർക്കം ഒഴിവാക്കാം.'), ('A', 'wide', 'അത് നല്ല ഐഡിയ ആണ്, ഞാൻ ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'ഗൾഫിലുള്ള സഹോദരന്\nഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി യാത്ര സർപ്രൈസ് ആക്കാൻ ആഗ്രഹിക്കുന്നവർക്കായി ചില കാര്യങ്ങൾ. മെനുവും കേക്കും നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുക. ഗൾഫിലുള്ള നിങ്ങളുടെ സഹോദരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Tips for planning an anniversary surprise on a houseboat. Confirm the menu and cake arrangements on WhatsApp. Send this to your brother in the Gulf.',
 cap_mg='Anniversary surprise plan cheyyunnavar ithu shradhikku. Menu-um cake-um munbe urappikkaan marakkalle. Gulf-ilulla brother-nu ithu ayachu kodukku.')
