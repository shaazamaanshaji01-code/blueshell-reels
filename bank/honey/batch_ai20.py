# honey: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd100', 'nri_couple', 'A', 'balcony', 'നിശ്ശബ്ദമായ കായൽവഴികൾ കാണാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'വിവേക്, തിരക്കില്ലാത്ത ശാന്തമായ സ്ഥലങ്ങളിലേക്ക് പോകാൻ സാധിക്കുമോ?'), ('V', 'V', 'അമ്മൂ, ഏതൊക്കെ വഴികളിലൂടെയാണ് യാത്രയെന്ന് ചോദിക്കണം.'), ('A', 'A', 'ശാന്തമായ റൂട്ടുകൾ ഉണ്ടോ എന്ന് വാട്സ്ആപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കിയാൽ നല്ല കാഴ്ചകൾ കാണാം.')],
 'ശാന്തമായ കാഴ്ചകൾ.\nചോദിച്ചുറപ്പാക്കൂ.', topics.CTAS['honey'][0], theme='new',
 cap_ml='ശാന്തവും തിരക്കില്ലാത്തതുമായ കായൽവഴികൾ വേണമെങ്കിൽ റൂട്ട് മുൻകൂട്ടി ചോദിക്കുക. വാട്സ്ആപ്പിൽ സന്ദേശമായി വാങ്ങുന്നത് നന്നായിരിക്കും. ഇത്തരം ഉപദേശങ്ങൾക്കായി ഫോളോ ചെയ്യുക. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യുമോ?',
 cap_en='Looking for quiet backwater routes? Ask about the exact route in advance and confirm on WhatsApp. Follow for more travel insights. What do you think?',
 cap_mg='Shaanthavum thirakkillaathathumaaya kaayalvazhikal venamengil route meenkootti chodikkuka. Whatsappil message aayi vaangunnath nannayirikkum. Itharam upadeshangalkkaayi follow cheyyuka. Ningalute abhiprayam comment cheyyumo?')

duo('hnd101', 'budget_couple', 'A', 'jetty', 'ഹണിമൂൺ യാത്രയിൽ സമയം കൃത്യമാണോ?', [('A', 'wide', 'അജ്മലേ, എത്ര മണിക്ക് യാത്ര തുടങ്ങും എന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ട് കയറുന്ന സമയവും അവസാനിക്കുന്ന സമയവും ചോദിച്ചോ?'), ('A', 'A', 'തുടങ്ങുന്ന സമയവും ഇറങ്ങുന്ന സമയവും മെസ്സേജായി വാങ്ങി വെയ്ക്കുക.'), ('V', 'wide', 'സമയം വ്യക്തമായാൽ യാത്ര കൂടുതൽ ആസ്വദിക്കാം.')],
 'കൃത്യമായ സമയം.\nസമാധാന യാത്ര.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ട് യാത്രയുടെ ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക. വിവരങ്ങൾ വാട്സ്ആപ്പിൽ മെസ്സേജായി സൂക്ഷിക്കുക. കൂടുതൽ ട്രാവൽ ടിപ്പുകൾക്കായി പേജ് ഫോളോ ചെയ്യൂ. അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Always verify check-in and check-out timings before booking your houseboat trip. Keep the details saved on WhatsApp. Follow us for backwater tips. When is your next trip?',
 cap_mg='Boat yathrayute check in, check out samayangal meenkootti chodikkuka. Vivarangal whatsappil message aayi sookshikkuka. Kooduthal travel tipskaayi page follow cheyyoo. Adutha yathra eppozhanu?')

duo('hnd102', 'anniversary_couple', 'A', 'sunset', 'വൈകുന്നേരത്തെ കാഴ്ച കാണാൻ സാധിക്കുമോ?', [('A', 'wide', 'ലിജോ, സൂര്യാസ്തമയം ബോട്ട് യാത്രയിൽ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, ഏത് സമയത്താണ് ബോട്ട് നിർത്തുന്നത് എന്ന് ചോദിച്ചോ?'), ('A', 'A', 'സൂര്യാസ്തമയ സമയവും ബോട്ട് നിർത്തുന്ന സ്ഥലവും ചോദിക്കുക.'), ('V', 'wide', 'നേരത്തെ വിവരങ്ങൾ ചോദിച്ചാൽ കാഴ്ചകൾ നഷ്ടപ്പെടില്ല.')],
 'മനോഹര കാഴ്ചകൾ.\nചോദിച്ചു മനസ്സിലാക്കൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='കായലിലെ മനോഹരമായ സൂര്യാസ്തമയം കാണാൻ യാത്രയുടെ സമയക്രമം മുൻകൂട്ടി മനസ്സിലാക്കുക. അത് വാട്സ്ആപ്പിൽ സന്ദേശമായി വാങ്ങുക. യാത്ര വിവരങ്ങൾക്ക് പേജ് സന്ദർശിക്കുക. നിങ്ങൾ ഇതുപോലെ യാത്ര പോയിട്ടുണ്ടോ?',
 cap_en='To catch the beautiful sunset, check the cruising schedule beforehand and confirm over WhatsApp. Visit our page for backwater guidelines. Have you been on a trip like this?',
 cap_mg='Kaayalile manoharamaaya sooryaasthamayam kaanaan yathrayute samayakramam meenkootti manassilaakkuka. Ath whatsappil message aayi vaanguka. Yathra vivarangalkk page visith cheyyuka. Ningal ithupole yathra poyittundo?')

duo('hnd103', 'surprise_planner', 'B', 'homestay', 'മുറിയിലെ തണുപ്പ് എപ്പോഴും കിട്ടുമോ?', [('A', 'wide', 'ജോമോനേ, രാത്രിയിൽ മാത്രമാണോ മുറിയിൽ തണുപ്പ് കിട്ടുക?'), ('V', 'V', 'ടീനേ, എസി പ്രവർത്തിക്കുന്ന സമയം എത്രയെന്ന് ചോദിച്ചോ?'), ('A', 'A', 'എസി ലഭിക്കുന്ന സമയം കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ നേരത്തെ അറിയുന്നത് യാത്ര സുഖകരമാക്കും.')],
 'കൃത്യമായ വിവരങ്ങൾ.\nനല്ല ഹണിമൂൺ.', topics.CTAS['honey'][0], theme='new',
 cap_ml='മുറികളിലെ എസി പ്രവർത്തിക്കുന്ന സമയം ബോട്ടുകൾക്ക് അനുസരിച്ച് വ്യത്യാസപ്പെടാം. സന്ദേശങ്ങളിലൂടെ വിവരങ്ങൾ വാങ്ങി വെക്കുക. കൂടുതൽ വാർത്തകൾക്കായി ഞങ്ങളെ ഫോളോ ചെയ്യൂ. നിങ്ങളുടെ ഹണിമൂൺ പ്ലാൻ ഏതാണ്?',
 cap_en='AC timings inside bedrooms vary per boat. Ask the operator and keep the reply in writing on WhatsApp. Follow us for backwater trip awareness. What is your honeymoon plan?',
 cap_mg='Muriyele AC pravarthikkunna samayam boatukalkk anusarithu vyathyaasappadam. Messagesiloote vivarangal vaangi vekkuka. Kooduthal vaarthakalkkaayi njangale follow cheyyoo. Ningalute honeymoon plan eethanu?')

