# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd051', 'hr_planner', 'B', 'office', 'ടീം ഔട്ടിംഗ് അംഗങ്ങൾ എത്ര?', [('A', 'wide', 'രാഹുലേ, ആളുകളുടെ എണ്ണം കൃത്യമായി പറയണം'), ('V', 'V', 'നേഹേ, ആളുകൾ കൂടുകയാണെങ്കിൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ബോട്ടിലെ അംഗപരിധി മുൻകൂട്ടി ചോദിക്കണം'), ('V', 'wide', 'ആളുകളുടെ എണ്ണം എഴുതി വാങ്ങി സൂക്ഷിക്കൂ')],
 'കൃത്യമായ കണക്ക്\nതയ്യാറാക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗിന് അംഗങ്ങളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ബോട്ടിലെ അംഗപരിധി മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് ടീമിന് ഗുണം ചെയ്യും.',
 cap_en='Team outing member count is very important. Always check the guest limits of the boat in advance. This helps avoid confusion.',
 cap_mg='Team outing-ൽ അംഗങ്ങളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. Boat-ലെ guest limits മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് team-ന് ഗുണം ചെയ്യും.')

duo('cpd052', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റ് യാത്രയിൽ സമയം തെറ്റാറുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി അറിയാമോ?'), ('V', 'V', 'നീതൂ, സമയം തെറ്റിയാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'റിപ്പോർട്ടിംഗ് സമയം നേരത്തെ ചോദിക്കണം'), ('V', 'wide', 'കൃത്യമായ സമയം എഴുതി വാങ്ങി വെക്കൂ')],
 'ബോർഡിംഗ് സമയം\nകൃത്യമായി അറിയുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റിനൊപ്പമുള്ള യാത്രകളിൽ സമയം വളരെ പ്രധാനമാണ്. ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Timing is crucial during client trips. Always confirm the boarding point and reporting time in advance.',
 cap_mg='Client-നൊപ്പമുള്ള trips-ൽ time വളരെ முக்கியம் ആണ്. Boarding point-ഉം reporting time-ഉം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')

duo('cpd053', 'award_trip', 'B', 'balcony', 'അവാർഡ് ട്രിപ്പ് ഇൻവോイス ചോദിക്കാമോ?', [('A', 'wide', 'വിവേക്, ബില്ലിംഗ് വിവരങ്ങൾ ആർക്കാണ് നൽകേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, ഇൻവോイス ആവശ്യമുണ്ടോ ഇല്ലയോ?'), ('A', 'A', 'ആവശ്യമായ രേഖകൾ മുൻകൂട്ടി പറയുക'), ('V', 'wide', 'ഇൻവോイス വിവരങ്ങൾ എഴുതി വാങ്ങുക')],
 'ഇൻവോイス വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് ട്രിപ്പുകളിൽ ഇൻവോイス ആവശ്യമുണ്ടെങ്കിൽ മുൻകൂട്ടി പറയുക. ബില്ലിംഗ് വിവരങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='If you need an invoice for award trips, mention it in advance. Get all billing details in writing.',
 cap_mg='Award trips-ൽ invoice ആവശ്യമുണ്ടെങ്കിൽ മുൻകൂട്ടി പറയുക. Billing details കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')

duo('cpd054', 'startup_team', 'B', 'jetty', 'സിംഗിൾ കോൺടാക്റ്റ് ആരാണ്?', [('A', 'wide', 'അജ്മലേ, യാത്രയിൽ ആശയക്കുഴപ്പം ഉണ്ടാകാറുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, ആരെയാണ് നമ്മൾ ബന്ധപ്പെടേണ്ടത്?'), ('A', 'A', 'ഒറ്റ കോൺടാക്റ്റ് നമ്പർ വെക്കുക'), ('V', 'wide', 'കോൺടാക്റ്റ് വിവരം വാട്സാപ്പിൽ വാങ്ങുക')],
 'ഒറ്റ കോൺടാക്റ്റ്\nഉറപ്പായും വെക്കുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം യാത്രകളിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരു സിംഗിൾ കോൺടാക്റ്റ് ഉണ്ടായിരിക്കണം. ആരെ ബന്ധപ്പെടണമെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക.',
 cap_en='Have a single contact person for team trips to avoid confusion. Always get the contact details in writing.',
 cap_mg='Team trips-ൽ confusion ഒഴിവാക്കാൻ ഒരു single contact ഉണ്ടായിരിക്കണം. ആരെ contact ചെയ്യണമെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക.')

duo('cpd055', 'startup_team', 'A', 'office', 'സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് യാത്ര', [('A', 'wide', 'രാഹുലേ, പുതിയ സംരംഭം തുടങ്ങുകയാണോ?'), ('V', 'V', 'നേഹേ, ടീം യാത്ര പ്ലാൻ ചെയ്യാൻ ബുദ്ധിമുട്ടാണോ?'), ('A', 'A', 'ആവശ്യമായ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങി വെക്കൂ')],
 'പുതിയ സംരംഭം\nതുടങ്ങുന്ന സുഹൃത്തിന് അയക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='പുതിയ സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ. ടീം യാത്രകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഇത് സഹായിക്കും.',
 cap_en='Send this reel to your friend who is starting a new venture. It will help them plan team trips better.',
 cap_mg='പുതിയ business തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ reel അയക്കൂ. Team trips plan ചെയ്യുമ്പോൾ ഇത് വളരെ helpful ആണ്.')

