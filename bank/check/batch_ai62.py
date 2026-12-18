# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd282', 'burned_before', 'B', 'balcony', 'ബോട്ട് വീഡിയോ ചോദിച്ചോ?\nപഴയ ഫോട്ടോ വിശ്വസിക്കരുത്', [('A', 'wide', 'വിവേക്, ഫോട്ടോയിൽ കണ്ട പോലെയല്ല ഞാൻ കഴിഞ്ഞ തവണ കണ്ട ബോട്ട്, ആകെ മോശമായിരുന്നു.'), ('V', 'V', 'അമ്മൂ, പഴയ ഫോട്ടോകൾ കണ്ട് ബുക്ക് ചെയ്യരുത്, ഇപ്പോഴത്തെ വീഡിയോ ചോദിക്കണം.'), ('A', 'A', 'വീഡിയോ തരാൻ പറഞ്ഞാൽ അവർ തരുമോ? അത് ബുദ്ധിമുട്ടാവില്ലേ?'), ('V', 'wide', 'ബോട്ടിലെ ബാത്റൂമും പരിസരവും കാണിക്കുന്ന ലേറ്റസ്റ്റ് വീഡിയോ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'ബോട്ടിന്റെ പേരും വീഡിയോയും ഉണ്ടെങ്കിൽ നമുക്ക് ഉറപ്പിക്കാം.'), ('A', 'wide', 'ഇനി മുതൽ വീഡിയോ കണ്ടിട്ട് മാത്രമേ ഞാൻ അഡ്വാൻസ് അയക്കൂ.')],
 'ലേറ്റസ്റ്റ് വീഡിയോ ചോദിക്കൂ\nക്ലീൻ ആണെന്ന് ഉറപ്പാക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ പഴയ ഫോട്ടോകളിൽ വീഴരുത്. ബോട്ടിന്റെ ഇപ്പോഴത്തെ അവസ്ഥ അറിയാൻ ഒരു വീഡിയോ ചോദിച്ചു വാങ്ങുന്നത് എപ്പോഴും നല്ലതാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en="Don't rely on old photos for your Alleppey houseboat booking. Ask for a recent video showing the interiors and bathroom. Need more tips?",
 cap_mg='Houseboat book cheyyumpol pazhaya photo nambaru. Boat-inte ippozhathe video chodichu vaangunnathaanu nallathu. Kooduthal vivarathinu comment cheyyu.')

duo('ckd283', 'online_booker', 'B', 'veranda', 'മഴ വന്നാൽ റീഫണ്ട് കിട്ടുമോ?\nഈ നിയമം അറിയണം', [('A', 'wide', 'ബാലാ, യാത്ര ദിവസം നല്ല മഴ പെയ്താൽ നമ്മുടെ ബുക്കിംഗ് എന്ത് ചെയ്യും?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിനും മഴയത്ത് വ്യത്യസ്തമായ ക്യാൻസലേഷൻ നിയമങ്ങളാണുള്ളത്.'), ('A', 'A', 'പണം തിരികെ കിട്ടുമോ അതോ വേറെ ദിവസം തരുമോ?'), ('V', 'wide', 'മോശം കാലാവസ്ഥ വന്നാൽ പണം തിരികെ തരുമോ എന്ന് മുൻപേ ചോദിക്കണം.'), ('V', 'V', 'റീഫണ്ട് നിയമങ്ങൾ വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുന്നത് സുരക്ഷിതമാണ്.'), ('A', 'wide', 'അത് ശരിയാണ്, മഴക്കാലത്ത് ഇത് ചോദിക്കുന്നത് വളരെ പ്രധാനമാണ്.')],
 'മഴ വന്നാൽ എന്ത്?\nക്യാൻസലേഷൻ നിയമം ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='മഴ പെയ്താൽ ഹൗസ്ബോട്ട് യാത്ര മുടങ്ങുമോ? റീഫണ്ട് ലഭിക്കുമോ? ബുക്കിംഗിന് മുൻപ് തന്നെ ക്യാൻസലേഷൻ നിയമങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ സേവ് ചെയ്തു വെക്കൂ.',
 cap_en='What happens to your houseboat booking if it rains? Cancellation and refund rules vary during bad weather. Ask your operator in advance and get it in writing.',
 cap_mg='Mazha peythaal yaathra mudungumo? Refund rules munpe chodichu manassilaakkuka. Ee video save cheythu vekkoo.')

duo('ckd284', 'far_away_booker', 'A', 'weddinghall', 'അഡ്വാൻസ് പണം അയക്കുമ്പോൾ\nറിസീറ്റ് ചോദിക്കാറുണ്ടോ?', [('A', 'wide', 'ശരത്, ഞാൻ ഓൺലൈൻ വഴി കുറച്ച് പണം അഡ്വാൻസ് അയച്ചു, ഇനി എന്ത് ചെയ്യണം?'), ('V', 'V', 'കാവ്യേ, പണം അയച്ചാൽ ഉടൻ തന്നെ അതിന്റെ റിസീറ്റ് ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'സ്ക്രീൻഷോട്ട് മാത്രം പോരെ? അത് തെളിവല്ലേ?'), ('V', 'wide', 'ബോട്ടിന്റെ പേരും തീയതിയും കാണിക്കുന്ന ഒഫീഷ്യൽ റിസീറ്റ് കയ്യിൽ ഉണ്ടാവണം.'), ('V', 'V', 'ആർക്കാണ് പണം അയച്ചത് എന്നതും കൃത്യമായി നോട്ട് ചെയ്യണം.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷിതമായ യാത്രയ്ക്ക് അതാണ് നല്ലത്.')],
 'അഡ്വാൻസ് അയച്ചാൽ\nറിസീറ്റ് ചോദിച്ചു വാങ്ങൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗിനായി അഡ്വാൻസ് നൽകുമ്പോൾ ശ്രദ്ധിക്കുക. പണമയച്ച ശേഷം കൃത്യമായ റിസീറ്റ് ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Always ask for an official receipt after paying the advance for your houseboat booking. A screenshot alone might not be enough. Have questions about booking?',
 cap_mg='Houseboat booking-nu advance kodukkumpol receipt chodichu vaanguka. Screenshot maathram pora. Ningalkku doubts undo?')

duo('ckd285', 'big_group_booking', 'B', 'weddinghall', 'ഷെയർഡ് ആണോ പ്രൈവറ്റ് ആണോ?\nഗ്രൂപ്പ് യാത്രക്കാർക്ക് ഇത് വേണം', [('A', 'wide', 'ശരത്, ഞങ്ങൾ ഒരു വലിയ ഗ്രൂപ്പ് ആണ്, ബോട്ട് മുഴുവൻ ഞങ്ങൾക്ക് മാത്രമായി കിട്ടുമോ?'), ('V', 'V', 'കാവ്യേ, ബോട്ട് പ്രൈവറ്റ് ആണോ അതോ വേറെ ആളുകൾ ഉണ്ടാകുമോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'വേറെ ആളുകൾ ഉണ്ടായാൽ ഞങ്ങളുടെ പ്രൈവസി പോകില്ലേ?'), ('V', 'wide', 'അതുകൊണ്ടാണ് ബുക്കിംഗിന് മുൻപ് ഇത് വാട്സാപ്പിൽ കൺഫേം ചെയ്യണം എന്ന് പറയുന്നത്.'), ('V', 'V', 'എത്ര ബെഡ്റൂം ഉണ്ടെന്നും എത്ര പേർക്ക് വരെ കയറാമെന്നും ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ മെസ്സേജ് അയച്ച് ഇത് ഉറപ്പിക്കാം.')],
 'ഗൾഫിലുള്ള ആൾക്ക് അയക്കൂ\nനാട്ടിൽ വരുമ്പോൾ ഉപകരിക്കും', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പായി ആലപ്പുഴയ്ക്ക് വരുമ്പോൾ ഹൗസ്ബോട്ട് പ്രൈവറ്റ് ആണെന്ന് ഉറപ്പാക്കുക. ഈ വിവരം അറിയേണ്ട നിങ്ങളുടെ പ്രവാസിയായ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a group trip to Alleppey? Confirm if the houseboat is private or shared before booking. Send this to your brother or friend in the Gulf.',
 cap_mg='Group aayi Alleppey varumpol houseboat private aano ennu urappaakku. Gulf-ilulla ninnude friend-inu ithu ayachu kodukku.')

