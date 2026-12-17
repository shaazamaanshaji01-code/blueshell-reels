# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd247', 'night_halt_first_timer', 'A', 'houseboat', 'രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട്\nഓടുമെന്നാണോ നിങ്ങൾ കരുതുന്നത്?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ട് രാത്രി മുഴുവൻ കായലിലൂടെ ഓടുമല്ലോ അല്ലെ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ല, വൈകുന്നേരം ആകുമ്പോൾ ബോട്ട് ഒരിടത്ത് പാർക്ക് ചെയ്യണം.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? രാത്രി യാത്ര പറ്റില്ലേ?'), ('V', 'wide', 'മീൻപിടുത്തക്കാർ കായലിൽ വല വിരിക്കുന്ന സമയമാണ് രാത്രി.'), ('V', 'V', 'അതുകൊണ്ട് സർക്കാർ നിയമപ്രകാരം രാത്രിയിൽ ബോട്ട് ഓടിക്കാൻ പാടില്ല.'), ('A', 'wide', 'അപ്പൊ എവിടെയാണ് ബോട്ട് നിർത്തുന്നത് എന്ന് മുൻപേ ചോദിക്കണം അല്ലെ?')],
 'പാർക്കിംഗ് സ്ഥലം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ രാത്രി ബോട്ട് ഓടുമോ? കായലിലെ നിയമങ്ങൾ അറിഞ്ഞിരിക്കാം. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കൂ.',
 cap_en='Does the houseboat cruise all night in Alleppey? Know the rules about night parking before you book your trip.',
 cap_mg='Alleppey houseboat rathri odumo? Night parking rules arinjirikkuka. Booking-nu munpu ithu chodikku.')

duo('ckd250', 'big_group_booking', 'A', 'veranda', 'ഗ്രൂപ്പ് യാത്രയാണോ?\nഷെയർഡ് ബോട്ട് ഒഴിവാക്കാം', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ ഒരു വലിയ ഗ്രൂപ്പാണ്, ബോട്ട് ഞങ്ങൾക്ക് മാത്രമായി കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, അത് പ്രൈവറ്റ് ബോട്ട് ആണോ എന്ന് ബുക്കിംഗിന് മുൻപ് ചോദിക്കണം.'), ('A', 'A', 'ഷെയർഡ് ബോട്ട് ആണെങ്കിൽ വേറെ ആളുകളും കൂടെ ഉണ്ടാകുമോ?'), ('V', 'wide', 'അതെ, ഷെയർഡ് ബോട്ടിൽ ഓരോ റൂമും ഓരോ ഗ്രൂപ്പിനായിരിക്കും നൽകുന്നത്.'), ('V', 'V', 'നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമായി ബോട്ട് വേണമെങ്കിൽ അത് എഴുതി വാങ്ങണം.'), ('A', 'wide', 'പ്രൈവറ്റ് ബോട്ട് തന്നെ വേണം, ഞാൻ ഇപ്പോഴേ ചോദിക്കാം.')],
 'പ്രൈവറ്റ് ബോട്ട്\nഉറപ്പാക്കുക', topics.CTAS['check'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ വലിയ ഗ്രൂപ്പായി പോകുമ്പോൾ പ്രൈവറ്റ് ബോട്ട് തന്നെ കിട്ടുമെന്ന് ഉറപ്പാക്കണ്ടേ? ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കൂ.',
 cap_en='Planning a group trip to Alleppey? Confirm if the houseboat is private or shared before you make a booking.',
 cap_mg='Alleppey-il big group ayi pokumbol private boat thanne kittingennu urappakkande? Ithu chodichu urappikku.')

duo('ckd251', 'burned_before', 'B', 'jetty', 'മഴ പെയ്താൽ പണം\nതിരികെ കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, യാത്ര ദിവസം മഴ വന്നാൽ ഹൗസ്ബോട്ട് യാത്ര നടക്കുമോ?'), ('V', 'V', 'ഫാത്തിമാ, അതിനെക്കുറിച്ച് ഓരോ ബോട്ടിനും ഓരോ റൂൾ ആയിരിക്കും.'), ('A', 'A', 'യാത്ര റദ്ദാക്കേണ്ടി വന്നാൽ കൊടുത്ത അഡ്വാൻസ് എന്ത് ചെയ്യും?'), ('V', 'wide', 'ക്യാൻസലേഷൻ നിയമങ്ങൾ ബുക്കിംഗിന് മുൻപ് തന്നെ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'മഴ കാരണം യാത്ര തടസ്സപ്പെട്ടാൽ ഉള്ള റീഫണ്ട് കാര്യം വാട്സാപ്പിൽ വാങ്ങൂ.'), ('A', 'wide', 'അത് നല്ലതാണ്, വെറുതെ പണം നഷ്ടപ്പെടില്ലല്ലോ.')],
 'ക്യാൻസലേഷൻ റൂൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='മഴക്കാലത്ത് ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ക്യാൻസലേഷൻ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. അഡ്വാൻസ് നൽകുന്നതിന് മുൻപ് ഇത് ശ്രദ്ധിക്കൂ.',
 cap_en='Worried about rain during your Alleppey trip? Check the cancellation and refund rules before paying the advance.',
 cap_mg='Mazhakkalathu Alleppey yathra plan cheyyumbol cancellation rules arinjirikkanam. Advance kodukkum munpu ithu sradhikku.')

duo('ckt252', 'first_booking', 'A', 'home', '3 കാര്യം: അഡ്വാൻസ്\nഅയക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യാൻ അഡ്വാൻസ് അയക്കാൻ പോവുകയാണ്.'), ('V', 'V', 'സ്നേഹേ, ആദ്യം ബോട്ടിന്റെ പേരും ലേറ്റസ്റ്റ് വീഡിയോയും ചോദിച്ചു വാങ്ങൂ.'), ('A', 'A', 'അത് കിട്ടി, ഇനി പണം അയക്കാമല്ലോ?'), ('V', 'wide', 'പണം ആരുടെ അക്കൗണ്ടിലേക്കാണ് അയക്കുന്നത് എന്ന് ചോദിക്കണം.'), ('V', 'V', 'അഡ്വാൻസ് അയച്ചു കഴിഞ്ഞാൽ ഉടനെ തന്നെ അതിന്റെ റിസീറ്റ് ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ആലപ്പുഴയിൽ പോകുന്ന എന്റെ ചേട്ടന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'യാത്ര പോകുന്ന\nചേട്ടന് അയക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ആദ്യമായി ബുക്ക് ചെയ്യുന്നവർ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ ചേട്ടന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to check before paying an advance for an Alleppey houseboat. Send this to your brother who is planning a trip.',
 cap_mg='Alleppey houseboat adyamayi book cheyyunnavar ee 3 karyam sradhikku. Yathra plan cheyyunna chettanu ithu ayachu kodukku.')

