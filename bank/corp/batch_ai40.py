# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd169', 'client_hosting', 'A', 'hotellobby', '3 കാര്യം: ക്ലയന്റ് യാത്ര പ്ലാൻ ചെയ്യാൻ', [('A', 'wide', 'ജെയ്സൺ, 3 കാര്യം: ക്ലയന്റ് യാത്ര പ്ലാൻ ചെയ്യാൻ'), ('V', 'V', 'നീതൂ, ഒരാളെ മാത്രം സിംഗിൾ കോൺടാക്റ്റ് ആയി വെക്കുക.'), ('A', 'A', 'ആഹാര കാര്യങ്ങൾ എങ്ങനെ പറയും?'), ('V', 'wide', 'ആഹാര ആവശ്യങ്ങൾ മുൻപേ എഴുതി നൽകേണ്ടതാണ്.'), ('V', 'V', 'ബോർഡിംഗ് പോയിന്റും സമയവും കൃത്യമായി ചോദിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഒപ്പമുള്ള സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ക്ലയന്റ് യാത്ര സൂപ്പർ\nകാര്യങ്ങൾ ശ്രദ്ധിക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റുമൊത്തുള്ള യാത്രകളിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to keep in mind when planning a client trip. Send this to your travel partner.',
 cap_mg='Client-umothulla yathrakalil shradhikkenda 3 karyangal entokkeyanu? Ee vivaram yathra plan cheyyunna koottukarkku ayachu kodukku.')
