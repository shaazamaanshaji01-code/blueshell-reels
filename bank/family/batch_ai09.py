# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd043', 'joint_family', 'A', 'houseboat', 'വലിയ കുടുംബങ്ങൾക്ക് ഒരേ ബോട്ട് മതിയോ?', [('A', 'wide', 'ബൈജൂ, ആളുകൾ കൂടുമ്പോൾ റൂമുകൾ തികയാതെ വരാം.'), ('V', 'V', 'ലക്ഷ്മീ, ബെഡ്റൂം കൗണ്ട് ഓരോ ബോട്ടിനും വ്യത്യാസമാണ്.'), ('A', 'A', 'അംഗങ്ങളുടെ എണ്ണം മുൻകൂട്ടി കൃത്യമായി പറയുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'വലിയ കുടുംബങ്ങൾക്കായി\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബമാണെങ്കിൽ ബെഡ്റൂം വിവരങ്ങൾ അറിയുക. അംഗങ്ങളുടെ പരിധി ഓരോ ബോട്ടിലും മാറും. വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ.',
 cap_en='Large family needs proper bedroom details. Guest limits vary by boat. Always get it in writing on WhatsApp.',
 cap_mg='Valiya kutumbamanenkil bedroom vivarangal ariyuka. Angangalude paridhi oro botilum marum. WhatsAppil chodichu urappikoo.')

duo('fmd044', 'first_family_trip', 'A', 'homestay', 'ആദ്യ യാത്രയിലെ റൂട്ട് അറിയാമോ?', [('A', 'wide', 'ജോമോനേ, റൂട്ടിനെക്കുറിച്ച് പലർക്കും തെറ്റായ ധാരണയുണ്ട്.'), ('V', 'V', 'ടീനേ, യാത്രാ സമയവും റൂട്ടും ഓരോ ദിവസവും മാറാറുണ്ട്.'), ('A', 'A', 'സമയം സംബന്ധിച്ച് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'യാത്രാ റൂട്ട് അറിയാൻ\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യമായി പോകുമ്പോൾ റൂട്ടിനെക്കുറിച്ച് കൃത്യമായി ചോദിക്കുക. യാത്രാ സമയവും മാറാറുണ്ട്. വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ.',
 cap_en='Ask clearly about the route for your first trip. Cruising hours change. Get it in writing on WhatsApp.',
 cap_mg='Aadhyamayi pokumbol routinekക്കുറിച്ച് krithyamayi chodikuka. Yathra samayavum mararundu. WhatsAppil chodichu urappikoo.')

duo('fmt045', 'non_swimmers', 'B', 'houseboat', '3 കാര്യം: നീന്തൽ അറിയാത്തവർ അറിയാൻ!', [('A', 'wide', 'ബൈജൂ, ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് വേണം.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് കുട്ടികൾക്കും മുതിർന്നവർക്കും ബാധകമാണ്.'), ('A', 'A', 'എല്ലാവർക്കും സൈസ് ഉള്ള ജാക്കറ്റ് ഉണ്ടോ എന്ന് നോക്കൂ.'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കാൻ വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'സുരക്ഷാ കാര്യങ്ങൾ\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['family'][0], theme='tip',
 cap_ml='നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ നിൽക്കുമ്പോൾ ശ്രദ്ധിക്കുക. ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണ്. വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ.',
 cap_en='Non-swimmers must be careful on decks. Life jackets are a must. Always confirm on WhatsApp.',
 cap_mg='Neenthal ariyathavar dekkil nilkumbol sredhikuka. Life jacket nirbandamanu. WhatsAppil chodichu urappikoo.')
