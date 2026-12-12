# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd058', 'birthday', 'A', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ കേക്ക്,\nആര് ക്രമീകരിക്കും?', [('A', 'wide', 'ബൈജൂ, ബർത്ത്ഡേ ആഘോഷിക്കാൻ പ്ലാൻ ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ആരാണ് ഡെക്കറേഷനും കേക്കും തരുന്നത്?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് മുൻകൂട്ടി ഉറപ്പാക്കൂ.'), ('V', 'wide', 'എല്ലാം കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കൂ.')],
 'ചോദിച്ച് അറിയുക,\nസന്തോഷം കൂട്ടുക.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബോട്ടിൽ വെച്ച് ബർത്ത്ഡേ ആഘോഷിക്കുമ്പോൾ ആവശ്യമായ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കണം. ഓപ്പറേറ്ററുമായി സംസാരിച്ച് എല്ലാം ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Always confirm party arrangements and cake details with the operator in advance. Get everything in writing. Share this tip with your friends planning a trip.',
 cap_mg='ബോട്ടിൽ ബർത്ത്ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ ഡെക്കറേഷനും കേക്കും സംബന്ധിച്ച് ഓപ്പറേറ്ററോട് ചോദിക്കണം. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')

duo('ptd059', 'anniversary', 'A', 'sunset', 'ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ,\nസമയം തെറ്റിയാൽ?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സർപ്രൈസ് പ്ലാൻ ചെയ്യുകയാണോ?'), ('V', 'V', 'രശ്മീ, കൃത്യമായ സമയം എങ്ങനെ അറിയാൻ കഴിയും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് ടൈമിംഗ് സെറ്റ് ചെയ്യുക.'), ('V', 'wide', 'സമയം അറിഞ്ഞ് പ്ലാൻ ചെയ്താൽ വിജയം.')],
 'കൃത്യമായ സമയം,\nആഘോഷം മനോഹരം.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി യാത്രകളിൽ സർപ്രൈസ് സമയം വളരെ പ്രധാനമാണ്. ഓപ്പറേറ്ററോട് മുൻകൂട്ടി സംസാരിച്ച് സമയം പ്ലാൻ ചെയ്യുക. ഈ വിവരം നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കാമോ?',
 cap_en='Timing is everything for an anniversary surprise on the water. Discuss the schedule with the operator beforehand. Share this with your partner.',
 cap_mg='ആനിവേഴ്സറി സർപ്രൈസ് ടൈമിംഗ് വളരെ പ്രധാനമാണ്. ഓപ്പറേറ്ററുമായി സംസാരിച്ച് സമയം ഉറപ്പാക്കുക. ഈ വീഡിയോ ആർക്കാണ് അയച്ചു കൊടുക്കേണ്ടത്?')
