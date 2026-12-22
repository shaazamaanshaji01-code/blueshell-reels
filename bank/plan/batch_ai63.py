# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld315', 'out_of_state', 'A', 'railway', 'തമിഴ്നാട് കർണാടക ആളുകൾ\nആലപ്പുഴയ്ക്ക് വരുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ദിനേശേ, തമിഴ്നാട്ടിൽ നിന്ന് ട്രെയിൻ വഴി വരുമ്പോൾ ആലപ്പുഴയിൽ എവിടെയാണ് ഇറങ്ങേണ്ടത്?'), ('V', 'V', 'ഷീബേ, ആലപ്പുഴയിൽ തന്നെ റെയിൽവേ സ്റ്റേഷൻ ഉണ്ട്, അവിടെ ഇറങ്ങുന്നതാണ് ഏറ്റവും എളുപ്പം.'), ('A', 'A', 'സ്റ്റേഷനിൽ നിന്ന് ബോട്ട് ജെട്ടിയിലേക്ക് ഒരുപാട് ദൂരമുണ്ടോ?'), ('V', 'wide', 'അധികം ദൂരമില്ല, പക്ഷേ ബോട്ട് ചെക്ക് ഇൻ സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'ഓരോ ബോട്ടിനും ഓരോ സമയമായിരിക്കും, അത് വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ശരിയാണ്, സമയം നേരത്തെ ഉറപ്പിക്കുന്നത് യാത്ര സുഗമമാക്കും.')],
 'ബോട്ട് സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='തമിഴ്നാട്, കർണാടക എന്നിവിടങ്ങളിൽ നിന്നും ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വരുന്നവർ റെയിൽവേ സ്റ്റേഷൻ സൗകര്യം ഉപയോഗിക്കൂ. ചെക്ക് ഇൻ സമയം നേരത്തെ ചോദിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Traveling from Tamil Nadu or Karnataka to Alleppey? Use the railway station and confirm your houseboat check-in time in advance. When is your next trip?',
 cap_mg='Tamil Nadu, Karnataka ennivide ninnu Alleppey houseboat yathraykku varunnavar railway station facility upayogikku. Check-in samayam nerathe chodikkan marakkallu. Ningalude adutha yathra eppoza?')

duo('pld318', 'train_arrival', 'A', 'railway', 'ട്രെയിൻ വഴി വരുമ്പോൾ\nബോട്ട് യാത്ര പ്ലാൻ ചെയ്യേണ്ടത് എങ്ങനെ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ വഴി ആലപ്പുഴയിൽ എത്തുമ്പോൾ നേരെ ബോട്ടിലേക്ക് പോകാൻ പറ്റുമോ?'), ('V', 'V', 'ഷീബേ, പറ്റും, പക്ഷേ ട്രെയിൻ എത്തുന്ന സമയവും ബോട്ട് തുടങ്ങുന്ന സമയവും തമ്മിൽ ഗ്യാപ്പ് വേണം.'), ('A', 'A', 'ട്രെയിൻ വൈകിയാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'അതുകൊണ്ടാണ് ചെക്ക് ഇൻ സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം എന്ന് പറയുന്നത്.'), ('V', 'V', 'താമസം ഉണ്ടെങ്കിൽ എസി എപ്പോൾ ലഭിക്കും എന്നതും നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുക.'), ('A', 'wide', 'ശരിയാണ്, എഴുതി വാങ്ങിയാൽ പിന്നെ കൺഫ്യൂഷൻ ഉണ്ടാവില്ലല്ലോ.')],
 'വിവരങ്ങൾ എപ്പോഴും\nഎഴുതി വാങ്ങൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ മാർഗ്ഗം ആലപ്പുഴയിൽ എത്തുന്നവർ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങി വെക്കുന്നത് നല്ലതാണ്. നിങ്ങൾ ട്രെയിൻ വഴിയാണോ വരുന്നത്?',
 cap_en="Things to keep in mind when planning an Alleppey houseboat trip if you're arriving by train. Always get details in writing. Are you coming by train?",
 cap_mg='Train marggam Alleppey ethunnavar houseboat yathra plan cheyyumbol sradhikkyuka. Ella vivarangalum WhatsApp-il vangi vekkunnath nallathaanu. Ningal train vazhiyano varunnath?')

duo('pld319', 'nri_family', 'B', 'balcony', 'ഗൾഫിൽ നിന്നും വരുമ്പോൾ\nബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്ക്', [('A', 'wide', 'വിവേക്, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ ഫാമിലിക്ക് വേണ്ടി എങ്ങനെയാണ് ഒരു നല്ല ബോട്ട് തിരഞ്ഞെടുക്കുക?'), ('V', 'V', 'അമ്മൂ, ആദ്യം എത്ര പേർ ഉണ്ടെന്നും എത്ര ബെഡ്റൂം വേണമെന്നും തീരുമാനിക്കണം.'), ('A', 'A', 'റൂട്ട് നമുക്ക് ഇഷ്ടമുള്ളത് തിരഞ്ഞെടുക്കാമോ?'), ('V', 'wide', 'ബോട്ടിന്റെ റൂട്ട് ഓരോ ദിവസവും മാറാം, അത് ബുക്ക് ചെയ്യുന്ന സമയത്ത് ചോദിക്കണം.'), ('V', 'V', 'ഗസ്റ്റുകളുടെ എണ്ണം അനുസരിച്ച് ബോട്ടിന്റെ കപ്പാസിറ്റി നേരത്തെ ഉറപ്പിക്കുക.'), ('A', 'wide', 'എല്ലാം മുൻകൂട്ടി ചോദിച്ചാൽ ലാസ്റ്റ് മിനിറ്റ് ടെൻഷൻ ഒഴിവാക്കാം.')],
 'ഫാമിലി യാത്ര\nനേരത്തെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഗൾഫിൽ നിന്നും അവധിക്ക് വരുമ്പോൾ കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ബെഡ്റൂം എണ്ണം മുൻകൂട്ടി പറയണം. ഇത് നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an Alleppey houseboat trip with family while on vacation from the Gulf? Confirm the number of bedrooms in advance. Send this to your loved ones.',
 cap_mg='Gulf-il ninnu avathikku varumbol family-odoppam Alleppey houseboat yathra plan cheyyunnavar ee karyangal sradhikku. Send this to your loved ones.')

duo('pld320', 'out_of_state', 'A', 'beach', 'ദൂരസ്ഥലങ്ങളിൽ നിന്നും വരുമ്പോൾ\nആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യാൻ', [('A', 'wide', 'നിഖിലേ, ദൂരസ്ഥലങ്ങളിൽ നിന്ന് വരുമ്പോൾ ആലപ്പുഴ ബോട്ട് യാത്ര എങ്ങനെ പ്ലാൻ ചെയ്യണം?'), ('V', 'V', 'ദിവ്യേ, യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി ഒരു സ്റ്റേ എടുക്കുന്നത് എപ്പോഴും സുരക്ഷിതമാണ്.'), ('A', 'A', 'അതെന്താണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'യാത്രയ്ക്കിടയിൽ എന്തെങ്കിലും തടസ്സമുണ്ടായാൽ ബോട്ട് സമയം നഷ്ടപ്പെടാതിരിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'മെനുവും റൂട്ടും എല്ലാം ബുക്കിംഗ് സമയത്ത് തന്നെ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഈ വിവരം എന്റെ കൂട്ടുകാരനും ഉപകാരപ്പെടും, അവനും വരാൻ പ്ലാൻ ചെയ്യുന്നുണ്ട്.')],
 'ഈ വിവരം\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ദൂരസ്ഥലങ്ങളിൽ നിന്ന് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വരുന്നവർ പ്ലാൻ ചെയ്യേണ്ട രീതി. യാത്ര സുഗമമാക്കാൻ ഒരു ദിവസം മുൻപേ എത്തുന്നത് നല്ലതാണ്. ഈ വീഡിയോ നിങ്ങളുടെ യാത്ര പോകാൻ ഇരിക്കുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to plan an Alleppey houseboat trip when traveling from far away. Arriving a day early helps avoid delays. Send this video to your friend who is planning a trip.',
 cap_mg='Doorasthalyangalil ninnu Alleppey houseboat yathraykku varunnavar plan cheyyendath. Ee video ningalude yathra povan irikkunna koottukaranu ayachu kodukku.')

