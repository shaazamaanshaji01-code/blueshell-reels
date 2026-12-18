# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd367', 'office_friends', 'B', 'canal', 'യാത്രയിൽ മ്യൂസിക് വെക്കാൻ പറ്റുമോ?', [('A', 'wide', 'സുനിലേ, യാത്രയിൽ മ്യൂസിക് വെക്കാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, പാട്ട് വെക്കുന്നതിൽ ബോട്ടിന്റെ സ്വന്തം നിയമങ്ങളുണ്ട്.'), ('A', 'A', 'രാത്രിയിലെ നിയമങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'സമയം സംബന്ധിച്ച് നിയന്ത്രണങ്ങൾ ഉണ്ടാകാം.'), ('V', 'V', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിക്കുക.'), ('A', 'wide', 'ശരി, ഞാൻ അത് ഉറപ്പുവരുത്താം.')],
 'പാട്ട് വെക്കുന്ന നിയമങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഓഫീസ് കൂട്ടായ്മയിൽ പാട്ട് വെക്കാനും രാത്രിയിലെ നിയമങ്ങൾ അറിയാനും മുൻകൂട്ടി ചോദിക്കുക. വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങി വ്യക്തത വരുത്തുക. ഈ വിവരം കൂടെയുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check the music and night rules before booking your houseboat trip. Get details in writing on WhatsApp. Send this to your office group.',
 cap_mg='Office koottaymayil pattu vekkanum raathriyile niyamangal ariyanum munkootty chodikkuka. WhatsApp-il vivarangal vangi vyakthamakkuka. Ee vivaram koodeyullavarkku ayachu kodukku.')

duo('grd368', 'big_gang', 'B', 'sunset', 'ആളെണ്ണം മാറിയാൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ലിജോ, ആളെണ്ണം പെട്ടെന്ന് മാറിയാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'രശ്മീ, അത് ബോട്ട് മാറാൻ കാരണമായേക്കാം.'), ('A', 'A', 'അതിന് എന്താണ് പരിഹാരം?'), ('V', 'wide', 'ആളുകൾ കൂടുകയോ കുറയുകയോ ചെയ്താൽ ഉടൻ അറിയിക്കുക.'), ('V', 'V', 'കൃത്യമായ വിവരം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഞങ്ങൾ ആ വിവരം ശ്രദ്ധിക്കാം.')],
 'ആളെണ്ണം മാറുമ്പോൾ\nഉടൻ ചോദിക്കുക', topics.CTAS['group'][0], theme='new',
 cap_ml='യാത്രയ്ക്കിടയിൽ ആളെണ്ണം മാറിയാൽ ബോട്ട് മാറേണ്ടി വന്നേക്കാം. ഇത് മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വിവരം വലിയ സംഘമായി യാത്ര ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='If your group size changes, you might need to adjust your boat choice. Always check beforehand. Send this to your friends planning a group trip.',
 cap_mg='Yathraykkiidayil aalennam maariyal boat maarേണ്ടi vannékam. Ithu munkootty chodichariyyuka. Ee vivaram valiya sangamayi yathra cheyyunna koottukarkku ayachu kodukku.')
