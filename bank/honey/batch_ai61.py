# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd282', 'surprise_planner', 'A', 'office', 'സൂര്യാസ്തമയ സമയത്ത് ഹൗസ് ബോട്ട്\nഎവിടെയായിരിക്കും? ഇത് ചോദിച്ചോ?', [('A', 'wide', 'രാഹുലേ, ഹൗസ് ബോട്ടിൽ പോകുമ്പോൾ കായലിൽ വെച്ച് സൂര്യൻ അസ്തമിക്കുന്നത് കാണാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പലപ്പോഴും വൈകുന്നേരം അഞ്ചരയോടെ ബോട്ടുകൾ പാർക്ക് ചെയ്യേണ്ടി വരും.'), ('A', 'A', 'അപ്പോൾ കായലിന് നടുവിൽ വെച്ച് ആ കാഴ്ച കാണാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പാർക്ക് ചെയ്യുന്ന സ്ഥലം അനുസരിച്ചായിരിക്കും കാഴ്ചകൾ, ചിലപ്പോൾ മരങ്ങൾ മറയായി വരാം.'), ('V', 'V', 'സൂര്യാസ്തമയം കാണാൻ പറ്റുന്ന സ്ഥലത്താണോ ബോട്ട് നിർത്തുന്നത് എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'അത് നല്ലൊരു കാര്യമാണ്, ഞാൻ ഇപ്പോൾ തന്നെ വാട്സാപ്പിൽ ചോദിക്കാം.')],
 'പാർക്കിംഗ് സ്ഥലം\nനേരത്തെ ചോദിക്കണം', topics.CTAS['honey'][0], theme='new',
 cap_ml='അലപ്പുഴ ഹൗസ് ബോട്ടിലെ വൈകുന്നേരത്തെ കാഴ്ചകൾ നഷ്ടപ്പെടുത്തരുത്. ബോട്ട് എവിടെയാണ് പാർക്ക് ചെയ്യുന്നതെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഹണിമൂൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't miss the sunset in Alleppey. Ask your houseboat operator where the boat will be anchored during the sunset hour. Comment HONEYMOON for info.",
 cap_mg='Houseboat sunset views miss aavathirikkan boat evideyanu park cheyyunnath enn chodikkuka. Honeymoon ennu comment cheyyu.')

duo('hnd283', 'anniversary_couple', 'A', 'balcony', 'ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ വേണോ?\nആരോടാണ് ചോദിക്കേണ്ടത്?', [('A', 'wide', 'വിവേക്, ഹണിമൂൺ യാത്രയ്ക്ക് പോകുമ്പോൾ ബോട്ട് ഡെക്കറേഷനും കേക്കും ഒക്കെ കിട്ടുമോ?'), ('V', 'V', 'അമ്മൂ, ഇതൊക്കെ സർപ്രൈസ് ആയി ചെയ്യാൻ പറ്റും, പക്ഷെ ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ പറയണം.'), ('A', 'A', 'ബോട്ട് നടത്തുന്നവർ തന്നെയാണോ ഇതൊക്കെ ഒരുക്കുന്നത്?'), ('V', 'wide', 'എല്ലാ ബോട്ടിലും ഇത് ഉണ്ടാകില്ല, അതുകൊണ്ട് അവർ ഇത് ചെയ്തു തരുമോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'എന്തൊക്കെ അലങ്കാരങ്ങളാണ് ചെയ്യുന്നതെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ശരിയാണ്, എന്നാലല്ലേ സർപ്രൈസ് പാളിപ്പോകാതിരിക്കൂ.')],
 'അലങ്കാരങ്ങൾ മുൻകൂട്ടി\nപറഞ്ഞ് ഉറപ്പിക്കുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്കായി ഒരു സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ഡെക്കറേഷനും കേക്കും മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പിക്കുക. ഹണിമൂൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a surprise for your partner in a houseboat? Confirm cake and decorations with the operator in writing beforehand. Comment HONEYMOON to know more.',
 cap_mg='Houseboat-il surprise decoration veno? Cake and decoration details nerathe chodichu urappikkuka. Honeymoon ennu comment cheyyu.')

duo('hnd284', 'nri_couple', 'A', 'hotellobby', 'ബെഡ്റൂം ഫോട്ടോ പോലെ തന്നെയാണോ?\nചതിക്കപ്പെടാതിരിക്കാൻ ഇത് ചെയ്യൂ', [('A', 'wide', 'ജെയ്സൺ, ഓൺലൈനിൽ കണ്ട ഫോട്ടോ പോലെ തന്നെയാകുമോ ബോട്ടിലെ ബെഡ്റൂം?'), ('V', 'V', 'നീതൂ, പലപ്പോഴും പഴയ ഫോട്ടോകൾ ആയിരിക്കും നമുക്ക് അയച്ചു തരുന്നത്.'), ('A', 'A', 'അപ്പോൾ റൂം നേരിട്ട് കാണാതെ എങ്ങനെ വിശ്വസിക്കും?'), ('V', 'wide', 'ബോട്ടിന്റെയും ബെഡ്റൂമിന്റെയും ഏറ്റവും പുതിയ വീഡിയോ അയച്ചു തരാൻ പറയണം.'), ('V', 'V', 'റൂമിലെ സൗകര്യങ്ങളും എസി പ്രവർത്തിക്കുന്ന സമയവും എഴുതി ചോദിക്കണം.'), ('A', 'wide', 'വീഡിയോ ചോദിക്കുന്നത് നല്ല കാര്യമാണ്, ഞാൻ അത് മറക്കില്ല.')],
 'പുതിയ വീഡിയോ\nചോദിച്ചു വാങ്ങുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോകൾ മാത്രം വിശ്വസിക്കരുത്. റൂമിന്റെ പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക. ഹണിമൂൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't rely only on photos when booking a houseboat. Ask for a recent video of the bedroom and facilities. Comment HONEYMOON for booking tips.",
 cap_mg='Houseboat bookinginu mumb bedroom video chodichu vangunnath nallathaanu. Photos pazhayath aavan sadhyatha und. Honeymoon ennu comment cheyyu.')

duo('hnd285', 'newly_married', 'A', 'park', 'ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?\nഈ വീഡിയോ സേവ് ചെയ്തോളൂ', [('A', 'wide', 'അനന്തു, ഹണിമൂൺ യാത്രയ്ക്ക് അലപ്പുഴയിൽ പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗായത്രീ, ആദ്യം തന്നെ നിങ്ങളുടെ സ്വകാര്യത ഉറപ്പാക്കുന്ന ഒരു പ്രൈവറ്റ് ബോട്ട് നോക്കുക.'), ('A', 'A', 'പിന്നെ എന്താണ് പ്രധാനമായി നോക്കേണ്ടത്?'), ('V', 'wide', 'ഭക്ഷണം, എസി സമയം, റൂട്ട് എന്നിവ നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('V', 'V', 'ബോട്ടിൽ ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്നും സുരക്ഷാ കാര്യങ്ങളും ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ഈ വിവരങ്ങൾ ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന എന്റെ കൂട്ടുകാരന് കൂടി അയച്ചു കൊടുക്കാം.')],
 'ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='അലപ്പുഴയിൽ ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ തീർച്ചയായും അറിഞ്ഞിരിക്കണം. ഈ വീഡിയോ അവർക്കായി അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential tips for those planning a honeymoon in Alleppey. Save this and send it to someone planning their trip soon.',
 cap_mg='Alleppey honeymoon plan cheyyunnavar ithu sradhikkuka. Ee video honeymoon plan cheyyunna koottukaranu ayachu kodukkuka.')
