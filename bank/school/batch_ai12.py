# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd049', 'school_teacher', 'A', 'classroom', 'സ്കൂൾ ട്രിപ്പിൽ എണ്ണം മാറിയാലോ?', [('A', 'wide', 'ആദർശേ, കുട്ടികളുടെ എണ്ണം അവസാന നിമിഷം മാറിയേക്കാം'), ('V', 'V', 'നിമ്മീ, ഇത് ബോട്ട് ബുക്കിംഗിൽ പ്രശ്നം ആകുമോ?'), ('A', 'A', 'വ്യക്തമായ എണ്ണം മുൻകൂട്ടി പറയണം'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക')],
 'കൃത്യമായ എണ്ണം\nനൽകുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ട്രിപ്പിൽ കുട്ടികളുടെ എണ്ണത്തിൽ മാറ്റം വന്നാൽ എന്താണ് ചെയ്യേണ്ടത്? എണ്ണവും മറ്റു വിവരങ്ങളും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ റീൽ സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന അധ്യാപകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if student numbers change in a school trip? Always confirm details in writing. Send this reel to teachers planning a trip.',
 cap_mg='School trip il kutikalude ennam mariyal enthu cheyyanam? Ella vivarangalum whatsapp il vanganam. Ee reel school trip plan cheyyunna teacherku ayachu kodukku.')

duo('scd050', 'college_rep', 'B', 'jetty', 'കോളേജ് ട്രിപ്പിൽ ആര് സംസാരിക്കും?', [('A', 'wide', 'അജ്മലേ, പലരും ഒരുമിച്ച് സംസാരിച്ചാൽ ആശയക്കുഴപ്പം ഉണ്ടാകും'), ('V', 'V', 'ഫാത്തിമാ, പിന്നെ എങ്ങനെ കാര്യങ്ങൾ സംസാരിച്ച് തീർക്കും?'), ('A', 'A', 'ഒരു കോൺടാക്റ്റ് മാത്രമായി വെക്കുന്നത് നല്ലതാണ്'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി ചോദിക്കൂ')],
 'ഒരു കോൺടാക്റ്റ്\nമാത്രം ആവുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഒരാൾ മാത്രം സംസാരിക്കുന്നത് ആശയക്കുഴപ്പം ഒഴിവാക്കും. പ്രധാനപ്പെട്ട കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക. ഈ റീൽ കോളേജ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Having a single contact avoids confusion during college trips. Get all details in writing. Send this reel to your college friends.',
 cap_mg='College trip plan cheyyumbol oral mathram samsarikkunnathanu nallathu. Ella detailsum whatsappil vanganam. Ee reel college friendsinu ayachu kodukku.')

duo('scd052', 'tuition_centre', 'B', 'balcony', 'ട്യൂഷൻ ട്രിപ്പിൽ സുരക്ഷ എങ്ങനെ?', [('A', 'wide', 'വിവേക്, കുട്ടികളുടെ സുരക്ഷയാണ് ഏറ്റവും പ്രധാനം'), ('V', 'V', 'അമ്മൂ, ഡെക്കിൽ കുട്ടികൾ നിൽക്കുമ്പോൾ ശ്രദ്ധ വേണം'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക'), ('V', 'wide', 'ചെറിയ കുട്ടികളെ പ്രത്യേകം ശ്രദ്ധിക്കുക')],
 'സുരക്ഷയാണ്\nഏറ്റവും പ്രധാനം', topics.CTAS['school'][0], theme='faq',
 cap_ml='ട്യൂഷൻ ട്രിപ്പുകളിൽ കുട്ടികളുടെ സുരക്ഷ ഉറപ്പാക്കാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് നോക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Things to ensure safety during tuition trips. Make sure everyone gets life jackets. Share this important tip with others.',
 cap_mg='Tuition tripil kutikalude suraksha urappakkan sradhikkenda karyangal. Ellavarkkum life jacket undennu nokku. Ee vivaram share cheyyu.')
