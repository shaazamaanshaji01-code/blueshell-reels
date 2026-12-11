# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd057', 'day_trip', 'A', 'canal', 'കനാൽ വഴിയുള്ള യാത്ര നോക്കുന്നുണ്ടോ?', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ടുകൾ പോകാത്ത വഴികളുണ്ട്.'), ('V', 'V', 'പ്രിയേ, അവിടെ പോകാൻ എന്ത് ചെയ്യണം?'), ('A', 'A', 'ചെറിയ ഷിക്കാര ബോട്ടുകൾ അവിടേക്ക് പോകും.'), ('V', 'wide', 'ഇടവഴികളിലൂടെയുള്ള യാത്ര വേറെ ലെവലാണ്.')],
 'ഇടവഴികൾ കാണാൻ\nഷിക്കാര തിരഞ്ഞെടുക്കൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='വലിയ ബോട്ടുകൾ കയറാത്ത ഇടുങ്ങിയ കനാലുകളിലൂടെ പോകാൻ ചെറിയ ബോട്ടുകൾ സഹായിക്കും. ഏതെല്ലാം വഴികളിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കായൽ യാത്ര ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Small boats can take you through narrow canals where large boats cannot go. Ask about the route in advance. Send this to a friend who loves backwaters.',
 cap_mg='Valiya bottukal kayaratha idungiya kanalukalude pokan cheriya bottukal sahajikkum. Ethellam vazhikalude aanu pokunnathu ennu chodichu manassilakkukka. Ee vivaram kayal yatra agrahikkunna suhruthinu ayachu kodukku.')

duo('skd058', 'sunset_seeker', 'B', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ലിജോ, വൈകുന്നേരത്തെ കാഴ്ചകൾ മനോഹരമാണ്.'), ('V', 'V', 'രശ്മീ, ഏത് സമയത്താണ് ഇറങ്ങേണ്ടത്?'), ('A', 'A', 'സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'നല്ല സമയം നോക്കി യാത്ര തുടങ്ങാം.')],
 'സൂര്യൻ താഴെ വീഴും\nഅഴകുള്ള കാഴ്ച', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='വൈകുന്നേരത്തെ കായൽ കാഴ്ചകൾ ആസ്വദിക്കാൻ മികച്ച സമയം തിരഞ്ഞെടുക്കുക. മികച്ച സമയം ഏതെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കുക. ഈ വിവരം യാത്ര ചെയ്യാൻ പോകുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Choose the best time to enjoy evening backwater views. Ask the operator for the right time. Send this to a friend going on a trip.',
 cap_mg='Vaikunnerathe kayal kazhchakal aasvadikkan micha samayam thiranjedukkukka. Micha samayam ethennu operatorodu chodikkuka. Ee vivaram yatra cheyyan pokunna suhruthinu ayachu kodukku.')

duo('skt060', 'two_hours_only', 'A', 'office', '3 കാര്യം: ചെറിയ ബോട്ട് യാത്ര', [('A', 'wide', 'രാഹുലേ, ആദ്യം സമയം ചോദിക്കുക.'), ('V', 'V', 'നേഹേ, രണ്ടാമത് ബോർഡിങ് പോയിന്റ് നോക്കുക.'), ('A', 'A', 'മൂന്നാമത് ലൈഫ് ജാക്കറ്റ് ഉറപ്പാക്കുക.'), ('V', 'wide', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.')],
 'ചെറിയ യാത്രകൾക്ക്\nഈ 3 കാര്യം നോക്കൂ', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ചെറിയ ബോട്ട് യാത്ര പോകുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക. സമയം, ബോർഡിങ് പോയിന്റ്, സുരക്ഷ എന്നിവ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം യാത്ര ചെയ്യാൻ പോകുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Remember these three things when taking a short boat ride. Check time, boarding point, and safety. Send this to a friend going on a trip.',
 cap_mg='Cheriya bottu yatra pokumbol ee moonnu karyangal orkkuka. Samayam, boarding point, suraksha ennaiv chodichu manassilakkukka. Ee vivaram yatra cheyyan pokunna suhruthinu ayachu kodukku.')

