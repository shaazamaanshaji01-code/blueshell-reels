# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd053', 'birthday', 'B', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ കേക്ക്.\nഫ്രിഡ്ജ് ഉണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ കേക്ക് സൂക്ഷിക്കാൻ ഫ്രിഡ്ജ് വേണം.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും ഇത് കാണില്ല.'), ('A', 'A', 'ആദ്യം തന്നെ ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'കേക്ക് സുരക്ഷിതം,\nആഘോഷം അടിച്ചുപൊളി.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബോട്ടിൽ ബർത്ത്ഡേ ആഘോഷിക്കുമ്പോൾ കേക്ക് സൂക്ഷിക്കാൻ ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഈ വിവരം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കുമോ?',
 cap_en='When celebrating a birthday on a boat, check in advance if there is a fridge to store the cake. Get this info in writing on WhatsApp. Would you send this video to your friends?',
 cap_mg='Bottil birthday aagoshikumboal cake sookshikkaan fridge undo ennu moonkootti chodikkanam. Ee vivaram WhatsApp-il ezhuthi vaanguka. Koottukaarkku ee video ayachu kodukkumo?')

duo('ptt054', 'baby_shower', 'B', 'homestay', '3 കാര്യം: വളകാപ്പ് ആഘോഷം\nബോട്ടിൽ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ജോമോനേ, ആദ്യം അതിഥികളുടെ എണ്ണം കൃത്യമായി പറയുക.'), ('V', 'V', 'ടീനേ, രണ്ടാമത് സുരക്ഷാ കാര്യങ്ങൾ ഉറപ്പാക്കുക.'), ('A', 'A', 'മൂന്നാമത് ഭക്ഷണ മെനു മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'ശരിയായ തയ്യാറെടുപ്പ്,\nസന്തോഷകരമായ ചടഞ്ഞ്.', topics.CTAS['party'][0], theme='tip',
 cap_ml='വളകാപ്പ് ആഘോഷങ്ങൾ ബോട്ടിൽ പ്ലാൻ ചെയ്യുമ്പോൾ അതിഥികളുടെ എണ്ണവും സുരക്ഷയും മെനുവും മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='When planning baby shower celebrations on a boat, ask in advance about guest count, safety, and menu. Get these details in writing on WhatsApp.',
 cap_mg='Valakkaappu aagoshangal bottil plan cheyumboal athithikalude ennavum surakshayum menu-um moonkootti chodichariyuka. Ee karyangal WhatsApp-il ezhuthi vaanguka.')

duo('ptd056', 'birthday', 'B', 'jetty', 'ജട്ടിയിൽ കയറുമ്പോൾ.\nമുതിർന്നവർ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അജ്മലേ, ജെട്ടിയിൽ നിന്ന് ബോട്ടിലേക്ക് കയറാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ഫാത്തിമാ, മുതിർന്നവർ കയറുമ്പോൾ പ്രത്യേക ശ്രദ്ധ വേണം.'), ('A', 'A', 'കൈപിടിച്ച് കൂടെ നിൽക്കാൻ ആളുകൾ വേണം.'), ('V', 'wide', 'സുരക്ഷയാണ് ഏറ്റവും പ്രധാനം.')],
 'സുരക്ഷിത ബോർഡിംഗ്,\nസന്തോഷ യാത്ര.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ജെട്ടിയിൽ നിന്ന് ബോട്ടിലേക്ക് കയറുമ്പോൾ മുതിർന്നവരുടെ സുരക്ഷ ഉറപ്പാക്കണം. കൈപിടിച്ച് കയറാൻ ശ്രദ്ധിക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ കുടുംബ ഗ്രൂപ്പിലേക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure the safety of elders when boarding the boat from the jetty. Be careful while helping them step in. Send this video to your family group.',
 cap_mg='Jetti-il ninnu boat-ilekku kayarumboal muthirndavarude suraksha urappakkanam. Kaipidichu kayaran shraddikkuka. Ee video ningalude kudumba group-ilekku ayachu kodukkoo?')

duo('ptd057', 'anniversary', 'B', 'balcony', 'ആനിവേഴ്സറി യാത്ര.\nആദ്യം അയക്കേണ്ടത് ആർക്ക്?', [('A', 'wide', 'വിവേക്, ആനിവേഴ്സറിക്ക് പോകുമ്പോൾ എല്ലാം പെട്ടെന്ന് പ്ലാൻ ചെയ്യണം.'), ('V', 'V', 'അമ്മൂ, റൂട്ടും സമയവും ആരെങ്കിലും ചോദിച്ചു വരാറുണ്ടോ?'), ('A', 'A', 'ഇത്തരം യാത്രകൾ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് കൊടുക്കാം.'), ('V', 'wide', 'ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയക്കൂ.')],
 'പെട്ടെന്ന് പ്ലാൻ ചെയ്യാം,\nയാത്ര ആസ്വദിക്കാം.', topics.CTAS['party'][0], theme='new',
 cap_ml='ആനിവേഴ്സറിക്ക് ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who is planning a boat trip for their anniversary.',
 cap_mg='Anniversary-kku boat yaathra plan chey ചെയ്യുന്ന ningalude koottukaarkku ee video ayachu kodukkoo.')

