# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd048', 'newly_married', 'A', 'houseboat', 'ഹണിമൂൺ ബോട്ടിൽ പ്രൈവസി കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, രണ്ടുപേർക്ക് മാത്രമായി ബോട്ട് കിട്ടുമോ.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെയാണ് അറിയുക.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക.')],
 'സ്വകാര്യത ഉറപ്പാക്കാൻ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത വേണമെങ്കിൽ ബോട്ട് ആർക്കൊക്കെയാണെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പുവരുത്തുക. ഇത് നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask about boat privacy for your honeymoon trip. Get it in writing on WhatsApp. Send this to your partner.',
 cap_mg='Honeymoon tripil privacy venamengil boat arkokkeyanennu chodichu manassilakkuka. Whatsappil chodichu urappuvaruthuka. Ithude partnerku ayachu kodukku.')

duo('hnd049', 'surprise_planner', 'A', 'veranda', 'സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യുന്നുണ്ടോ?', [('A', 'wide', 'ബാലാ, കേക്ക് ആര് തരുമെന്ന് അറിയാമോ.'), ('V', 'V', 'ശാന്തേ, ബോട്ട് വഴിയാണോ അതോ നമ്മളോ.'), ('A', 'A', 'ചോദിക്കാതെ മുന്നോട്ട് പോകരുത്.'), ('V', 'wide', 'എല്ലാം കൃത്യമായി ചോദിച്ചുറപ്പിക്കുക.')],
 'സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യുമ്പോൾ അത് ആരാണ് ഒരുക്കുന്നതെന്ന് മുൻകൂട്ടി ചോദിക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask who arranges the surprise cake in advance. Get it in writing on WhatsApp. Send this tip to your friends.',
 cap_mg='Surprise cake plan cheyyumpol athu aranu orukkunnathu munkutti chodikkuka. Whatsappil ezhuthi vanguka. Ee vivaram kuttukarkku ayachu kodukku.')
