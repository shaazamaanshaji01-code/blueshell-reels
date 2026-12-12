# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd086', 'birthday', 'B', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ കേക്ക്,\nആര് കൊണ്ടുവരണം?', [('A', 'wide', 'ബൈജൂ, കേക്കും ഡെക്കറേഷനും ആര് തരും എന്ന് ചോദിക്കും.'), ('V', 'V', 'ലക്ഷ്മീ, ഓപ്പറേറ്റർ ചെയ്യുമോ?'), ('A', 'A', 'എല്ലാം മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പിക്കണം.'), ('V', 'wide', 'വ്യത്യസ്ത ബോട്ടുകളിൽ നിയമങ്ങൾ മാറും.')],
 'ചോദ്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ,\nഅത് വഴി ഒഴിവാക്കാം.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കുമ്പോൾ കേക്കും ഡെക്കറേഷനും ആര് തരുമെന്ന് ചോദിച്ചു മനസ്സിലാക്കണം. എല്ലാ ബോട്ടുകളിലും ഇതിന്റെ നിയമങ്ങൾ വ്യത്യാസപ്പെടാം. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When celebrating a birthday on a houseboat, ask who provides the cake and decorations. Rules vary across different boats. Send this information to your friends.',
 cap_mg='Housboatil pirannal agoshikkumbol kekum decorationum aru tharumennu chodichu manassilakkanam. Ella boatilum ithinte niyamangal vyathyasappedaam. Ee vivaram suhruthukalkku ayachu kodukkoo.')

duo('ptd088', 'proposal', 'B', 'canal', 'ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യാൻ,\nശ്രദ്ധിക്കേണ്ടത് എന്ത്?', [('A', 'wide', 'സുനിലേ, റൊമാന്റിക് പ്രൊപ്പോസ് പ്ലാൻ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'പ്രിയേ, എങ്ങനെയാണ് ഇത് സുരക്ഷിതമാക്കുന്നത്?'), ('A', 'A', 'ആവശ്യമായ ക്രമീകരണങ്ങൾ ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'wide', 'വ്യക്തിഗത ആവശ്യങ്ങൾ ബോട്ടുമായി സംസാരിക്കുക.')],
 'എല്ലാം മുൻകൂട്ടി സംസാരിക്കൂ,\nആശ്ചര്യങ്ങൾ വിജയമാക്കൂ.', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ചെയ്യുമ്പോൾ ആവശ്യമായ ഒരുക്കങ്ങളെക്കുറിച്ച് ഓപ്പറേറ്ററോട് ചോദിക്കുക. സുഹൃത്തുക്കൾക്ക് ഈ വീഡിയോ പങ്കുവെക്കൂ.',
 cap_en='When planning a proposal on a boat, ask the operator about necessary preparations. Share this video with your friends.',
 cap_mg='Boatil vechu propose cheyyan plan cheyumbol avashyamanaya orukkangalepparri operatorodu chodikkuka. Suhruthukalkku ee video pankuvekkoo.')

duo('ptd090', 'reunion', 'B', 'jetty', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ,\nറൂട്ട് ആര് തീരുമാനിക്കും?', [('A', 'wide', 'അജ്മലേ, റൂട്ടിനെക്കുറിച്ചും സ്റ്റോപ്പുകളെക്കുറിച്ചും സംശയമുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെയാണ് ഇത് തീരുമാനിക്കുന്നത്?'), ('A', 'A', 'ബോട്ട് ഓപ്പറേറ്ററോട് റൂട്ട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'ലഭിക്കുന്ന വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'റൂട്ട് മുൻകൂട്ടി ചോദിക്കൂ,\nയാത്ര സുഖകരമാക്കൂ.', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ യാത്രാ റൂട്ടിനെക്കുറിച്ച് ഓപ്പറേറ്ററോട് ചോദിച്ച് മനസ്സിലാക്കുക. ഇത് വാട്സാപ്പിൽ ഉറപ്പുവരുത്തുന്നത് നന്ന്. വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='When friends gather, ask the operator about the travel route in advance. Confirming this on WhatsApp is good. Share the video.',
 cap_mg='Suhruthukal othukudumbol yathra routinekkupparri operatorodu chodichu manassilakkuka. Ithu whatsappil urappuvaruthunnathu nannu. Video share cheyyoo.')
