# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grt143', 'college_friends', 'B', 'beach', '3 കാര്യം: കോളജ് കൂട്ടുകാർ അറിയാൻ', [('A', 'wide', 'നിഖിലേ, കൂട്ടുകാർ ഒന്നിച്ച് പോകുമ്പോൾ റൂം തികയാതെ വരാം.'), ('V', 'V', 'ദിവ്യേ, എങ്ങനെയാണ് ബെഡ്റൂം ക്രമീകരണം?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും ശേഷി വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആദ്യം ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'റൂം വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['group'][0], theme='tip',
 cap_ml='കോളജ് കൂട്ടുകാർ ഒന്നിച്ച് യാത്ര പോകുമ്പോൾ ബെഡ്റൂം വിവരങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഓരോ ബോട്ടിനും അതിന്റെതായ പരിധികളുണ്ട്. കൂട്ടുകാരുമായി ഈ വീഡിയോ പങ്കുവെക്കൂ.',
 cap_en='College friends planning a trip must check bedroom counts and guest limits in advance. Share this with your college gang.',
 cap_mg='College koottukar onnichu yatra pokumbol bedroom vivarangal krithyamayi chodichu manassilakka. Oru koottukaranu ithu send cheyyoo.')

duo('grd144', 'office_friends', 'A', 'office', 'ഓഫീസ് ട്രിപ്പിൽ സംഗീതം വെക്കാമോ?', [('A', 'wide', 'രാഹുലേ, എല്ലാവരും ഒത്തുകൂടുമ്പോൾ പാട്ട് വെക്കാൻ ആഗ്രഹിക്കും.'), ('V', 'V', 'നേഹേ, എന്നാൽ ഇതിന് എന്തെങ്കിലും നിയമങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'മറ്റുള്ളവർക്ക് ബുദ്ധിമുട്ട് വരാത്ത രീതിയിൽ ചോദിക്കുക.')],
 'പാട്ട് വെക്കുന്ന കാര്യം\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഓഫീസ് യാത്രകളിൽ സംഗീതം ആസ്വദിക്കാൻ ആഗ്രഹിക്കുന്നവർ ഇക്കാര്യം മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിനും അതിന്റേതായ നിയമങ്ങൾ ഉണ്ടാകാം. ഈ വിവരം നിങ്ങളുടെ ഒപ്പമുള്ള സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Office groups wanting to play music should check the rules with the operator beforehand. Send this to your office colleague.',
 cap_mg='Office yathrakalil sangeemam aasvadikkan agrahikkunnavar ikkaaryam munkutti chodikkanam. Oru koottukaranu ithu send cheyyoo.')
