# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld172', 'multi_day_kerala', 'A', 'balcony', 'ഒരു ദിവസം മാത്രമുണ്ടെങ്കിൽ\nആലപ്പുഴ എങ്ങനെ പ്ലാൻ ചെയ്യാം?', [('A', 'wide', 'വിവേക്, ആലപ്പുഴയിൽ ഒരു ദിവസം മാത്രമേ ഉള്ളൂ, ബോട്ട് യാത്ര നടക്കുമോ?'), ('V', 'V', 'അമ്മൂ, തീർച്ചയായും, നിങ്ങൾക്ക് ഡേ ക്രൂയിസ് പ്ലാൻ ചെയ്യാവുന്നതാണ്.'), ('A', 'A', 'അപ്പോൾ രാത്രി സ്റ്റേ ചെയ്യാൻ പറ്റില്ലേ?'), ('V', 'wide', 'സമയം കുറവാണെങ്കിൽ ഡേ ക്രൂയിസ് ആണ് നല്ലത്, റൂട്ട് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'അപ്പോൾ ആ സമയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'കുറഞ്ഞ സമയത്തിലും\nയാത്ര പ്ലാൻ ചെയ്യാം', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ ഒരു ദിവസം മാത്രമേ ഉള്ളൂ എങ്കിലും ഹൗസ്ബോട്ട് യാത്ര ആസ്വദിക്കാം. ഡേ ക്രൂയിസ് സമയങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Plan an Alleppey trip even if you only have one day. Check day cruise timings in advance. Comment PLAN for more details.',
 cap_mg='Alleppeyil oru divasam mathrame ullu engilum houseboat yathra aaswadhikkam. Day cruise samayangal munnkootti chodikkyu. Kooduthal vivarangalkku PLAN ennu comment cheyyu.')

duo('pld174', 'nri_family', 'A', 'home', 'ഗൾഫിൽ നിന്നും വരുമ്പോൾ\nബോട്ട് ബുക്കിംഗ് എങ്ങനെ വേണം?', [('A', 'wide', 'അരുണേ, നാട്ടിൽ എത്തുമ്പോൾ ഒരു ബോട്ട് യാത്ര പോകണം, എവിടെ തുടങ്ങണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം എത്ര പേരുണ്ടെന്നും ഏതൊക്കെ സൗകര്യം വേണമെന്നും തീരുമാനിക്കൂ.'), ('A', 'A', 'എസി സമയം ഒക്കെ മുൻകൂട്ടി അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും എസി സമയം വ്യത്യാസപ്പെടും, അത് എഴുതി ചോദിക്കണം.'), ('V', 'V', 'വാട്സാപ്പിൽ എല്ലാ കാര്യങ്ങളും വ്യക്തമായി ചോദിച്ചു ഉറപ്പുവരുത്തുക.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാം മെസ്സേജ് ആയി ചോദിച്ചു വെക്കാം.')],
 'വിവരങ്ങൾ വാട്സാപ്പിൽ\nചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിൽ അവധിക്ക് എത്തുന്നവർ ഹൗസ്ബോട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. എസി സമയവും സൗകര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കൂ. ഈ വീഡിയോ പ്രവാസിയായ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Tips for NRIs planning a houseboat trip during vacation. Confirm AC timings and facilities via WhatsApp. Send this to a friend in the Gulf.',
 cap_mg='Naattil avadhikku ethunnavar houseboat plan cheyyumpol shraddhikkenda karyangal. AC samayavum saukaryangalum chodichu manassilakkyu. Ee video pravasiyaya suhruthinu ayakkye.')

duo('pld175', 'out_of_state', 'B', 'jetty', 'മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്നും\nആലപ്പുഴയിലേക്ക് വരാൻ എളുപ്പവഴി?', [('A', 'wide', 'അജ്മലേ, ബാംഗ്ലൂരിൽ നിന്നും വരുമ്പോൾ ഏതാണ് നല്ലത്, ഫ്ലൈറ്റോ ട്രെയിനോ?'), ('V', 'V', 'ഫാത്തിമാ, നേരിട്ട് ട്രെയിൻ ഉണ്ടെങ്കിൽ അതാണ് ആലപ്പുഴ സ്റ്റേഷനിൽ ഇറങ്ങാൻ എളുപ്പം.'), ('A', 'A', 'എയർപോർട്ടിൽ ഇറങ്ങിയാൽ ഒരുപാട് ദൂരമുണ്ടോ?'), ('V', 'wide', 'നെടുമ്പാശ്ശേരിയിൽ നിന്ന് ടാക്സിക്ക് ഏകദേശം രണ്ട് മണിക്കൂറിലധികം എടുക്കും.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയം വൈകാതിരിക്കാൻ നേരത്തെ എത്താൻ പ്ലാൻ ചെയ്യണം.'), ('A', 'wide', 'അപ്പോൾ ട്രെയിൻ ആണ് കൂടുതൽ സൗകര്യപ്രദം എന്ന് തോന്നുന്നു.')],
 'യാത്ര സൗകര്യം നോക്കി\nസമയം പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് ആലപ്പുഴയ്ക്ക് വരുന്നവർക്ക് ട്രെയിൻ യാത്രയാണ് കൂടുതൽ എളുപ്പം. എയർപോർട്ട് ദൂരം കൂടി കണക്കിലെടുത്ത് പ്ലാൻ ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Train travel is often easier for those coming from other states to Alappuzha. Consider airport distance when planning. Comment PLAN for more.',
 cap_mg='Matte samsthanangalil ninnu Alleppeykku varunnavarkku train yathrayanu kooduthal eluppam. Airport dooram koodi kanakiledukkyu. Kooduthal vivarangalkku PLAN ennu comment cheyyu.')

