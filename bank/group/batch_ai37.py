# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd180', 'big_gang', 'B', 'jetty', 'ഗ്രൂപ്പിൽ എത്ര പേർ ഒരു ബോട്ട്-ിൽ?\nകണക്കുകൾ അറിയൂ', [('A', 'wide', 'അജ്മലേ, ഗ്രൂപ്പിൽ എത്ര പേർ ഒരു ബോട്ട്-ിൽ?'), ('V', 'V', 'ഫാത്തിമാ, ആളുകൾ കൂടുമ്പോൾ എന്ത് ചെയ്യും?'), ('A', 'A', 'ഓരോ ബോട്ടിനും പരിധികൾ ഉണ്ട്.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കി ബുക്ക് ചെയ്യുക.')],
 'കൃത്യമായ വിവരം\nനേടുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘമാണെങ്കിൽ ഒരു ബോട്ട് മതിയാകുമോ എന്ന് ചോദിക്കണം. ഓരോ ബോട്ടിനും അതിന്റേതായ യാത്രാ പരിധികൾ ഉണ്ട്. നിങ്ങളുടെ ഗ്രൂപ്പിലെ അംഗങ്ങളുടെ എണ്ണം ബോട്ട് ഉടമയോട് പറയുക.',
 cap_en='If you have a big gang, check if a single boat is enough. Every boat has different guest limits. Tell the operator your exact group size.',
 cap_mg='Valiya sangamanengil oru boat mathiyakumo ennu chodikkanam. Oru boat-inum athinteyaya yathra paridhikal und. Ningalude group-ile angagalude ennum boat-odu parayuka.')

duo('grd181', 'college_friends', 'B', 'canal', 'മ്യൂസിക് വെക്കാമോ? രാത്രി നിയമങ്ങൾ\nഎന്തൊക്കെ?', [('A', 'wide', 'സുനിലേ, മ്യൂസിക് വെക്കാമോ? രാത്രി നിയമങ്ങൾ എന്തൊക്കെ?'), ('V', 'V', 'പ്രിയേ, രാത്രി സമയത്ത് നിയന്ത്രണങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും വ്യത്യസ്ത നിയമങ്ങളാണ്.'), ('V', 'wide', 'ചോദിച്ച് ഉറപ്പുവരുത്തുക.')],
 'നിയമങ്ങൾ പാലിച്ച്\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കുന്നതും രാത്രി സമയത്തെ യാത്രയും ഓരോ ബോട്ടിന്റെയും നിയമങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു. വാട്സാപ്പ് വഴി ഇവ ചോദിച്ചു മനസ്സിലാക്കുക. അലപ്പുഴ ബാക്ക്വാട്ടർ യാത്ര കൂടുതൽ സുരക്ഷിതമാക്കൂ.',
 cap_en='Playing music and night rules on a house boat depend on individual boat policies. Always check these details via WhatsApp before your Alleppey backwater trip.',
 cap_mg='Houseboat-il paattu vekkunathum rathri samayathe yathrayum oru boat-inteyum niyamangale ashrayichirikkunnu. WhatsApp vazhi iva chodichu manassilakkuka.')

duo('grt182', 'girls_trip', 'A', 'balcony', '3 കാര്യം: ഗ്രൂപ്പ് ഹൗസ്ബോട്ട് പ്ലാൻ\nശ്രദ്ധിക്കൂ', [('A', 'wide', 'വിവേക്, ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കൂ.'), ('V', 'V', 'അമ്മൂ, ആളുകളുടെ എണ്ണം കൃത്യമാണോ?'), ('A', 'A', 'ബോട്ട് നിയമങ്ങൾ ചോദിച്ചറിഞ്ഞോ?'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'കൃത്യമായ പ്ലാനിങ്\nവിജയം', topics.CTAS['group'][0], theme='tip',
 cap_ml='പെൺകുട്ടികളുടെ സംഘമോ സുഹൃത്തുക്കളോ ഒന്നിച്ചു യാത്ര പോകുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ബോട്ടിന്റെ നിയമങ്ങളും ആളെണ്ണവും കൃത്യമായി ചോദിച്ചറിയുക. അലപ്പുഴ യാത്ര അടിപൊളിയാക്കൂ.',
 cap_en='Keep these three things in mind when planning a group houseboat trip with friends. Check boat rules and guest limits carefully. Have a great Alleppey trip.',
 cap_mg='Pennkuttikalude sangamo suhruthukkalo onnichu yathra pokumbol ee moonu karyangal shradhikkuka. Boat-inte niyamangalum aalennavum kramamayi chodichariyuka.')
