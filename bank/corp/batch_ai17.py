# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd076', 'hr_planner', 'A', 'houseboat', 'ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ\nആദ്യം എന്ത് ചെയ്യണം?\nആളുകളുടെ എണ്ണം നോക്കൂ.', [('A', 'wide', 'ബൈജൂ, ആളുകൾ എത്രയെന്ന് ആദ്യം പറയണം.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെ കൃത്യമാക്കും?'), ('A', 'A', 'ബോട്ടിൽ കയറുന്നവരെ മുൻകൂട്ടി എണ്ണുക.'), ('V', 'wide', 'എണ്ണം കൃത്യമായാൽ ആശയക്കുഴപ്പം തീരും.')],
 'എണ്ണം നോക്കൂ\nആശയക്കുഴപ്പം ഒഴിവാക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണം കൃത്യമായി പറയുക. ഇത് ബോട്ട് യാത്ര എളുപ്പമാക്കും. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always confirm the exact headcount before planning a team outing. This makes the trip smooth. Send this to someone who needs it.',
 cap_mg='Team outing plan cheyumbol aludey ennam parayuka. Ith boat yatra eluppamakkum. Send this to someone who needs it.')

duo('cpd078', 'client_hosting', 'A', 'jetty', 'ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ\nആരാണ് കോൺടാക്റ്റ്?\nഒരാളെ മാത്രം വെക്കുക.', [('A', 'wide', 'അജ്മലേ, ആരാണ് എല്ലാവരുമായി സംസാരിക്കുക?'), ('V', 'V', 'ഫാത്തിമാ, സിംഗിൾ കോൺടാക്റ്റ് വേണമോ?'), ('A', 'A', 'ഒരാൾ മാത്രം സംസാരിക്കുന്നതാണ് നല്ലത്.'), ('V', 'wide', 'വിവരങ്ങൾ പങ്കുവെക്കാൻ ഇത് എളുപ്പമാണ്.')],
 'സിംഗിൾ കോൺടാക്റ്റ്\nയാത്ര എളുപ്പമാക്കും', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റ് യാത്രകളിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരാളെ മാത്രം ചുമതലപ്പെടുത്തുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Assign a single contact to avoid confusion during client trips. Share this information with others.',
 cap_mg='Client yatrakalil ashayakuzhappam ozhivakkan orale mathram chumathalpeduthuka. Share this with others.')
