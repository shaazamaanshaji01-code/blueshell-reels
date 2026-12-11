# check: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd018', 'burned_before', 'A', 'jetty', 'യറ്റം കിട്ടാതെ പോയതാണോ?', [('A', 'wide', 'അജ്മലേ, കഴിഞ്ഞ തവണ യാത്ര പാളിപ്പോയതാണോ?'), ('V', 'V', 'ഫാത്തിമാ, അതെ, പണം തിരികെ കിട്ടിയില്ല.'), ('A', 'A', 'ഇത്തവണ ക്യാൻസൽ പൊളിസി ഓൺലി വാട്സാപ്പിൽ വേണം.'), ('V', 'wide', 'എഴുത്ത് രുപം ഇല്ലാതെ പണം അടയ്ക്കരുത്.')],
 'ക്യാൻസൽ പൊളിസി\nഎഴുത്ത് വേണം', topics.CTAS['check'][0], theme='crm',
 cap_ml='യത്രികൾക്ക് സങ്കടം തോന്നുന്ന ഒരു കാര്യം ക്യാൻസൽ പൊളിസി. ഇത്തവണ അത് വാട്സാപ്പിൽ എഴുതി മാത്രമേ വേണം. നിങ്ങൾക്കും ഇത് പറ്റിയോ?',
 cap_en='Cancelling trips can be painful. This time, ask for the cancellation policy in writing on WhatsApp. Has this happened to you?',
 cap_mg='Trip cancel cheyyanam pain ah. Ivva time, cancellation policy ah WhatsApp la writing la velum. Ninnu mela ivdu pattiyayo?')

duo('ckd019', 'big_group_booking', 'B', 'veranda', 'കൂട്ടമായി പോകുമ്പോൾ ഇത് മറക്കരുത്!', [('A', 'wide', 'ബാലാ, കൂട്ടമായി യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കൂ.'), ('V', 'V', 'ശാന്തേ, എന്താ പ്രശ്നം, ബോട്ട് പരിധി?'), ('A', 'A', 'എത്ര മുറികൾ, എത്ര പേർ, അധികമാൾക്ക് എന്ത്, എല്ലാം എഴുത്ത് വേണം.'), ('V', 'wide', 'പരിധി മറന്നാൽ യാത്ര സുഖമാകില്ല.')],
 'ഗ്രൂപ്പ് സൈസ്\nഎഴുത്ത് രുപം', topics.CTAS['check'][0], theme='new',
 cap_ml='കൂട്ടമായി ബോട്ടിൽ പോകുമ്പോൾ പേരു കണക്കും മുറി കണക്കും എഴുത്ത് രുപത്തിൽ വേണം. അധികമാൾക്ക് മാറ്റം വന്നാൽ പ്രശ്നം. നിങ്ങൾക്ക് വേണോ?',
 cap_en='When travelling as a group, get the number of people and rooms in writing. Extra person rules can change. Do you need this?',
 cap_mg='Group la boat la podumpole pezu kanakku mu iru kanakkum writing la velum. Extra person rules change aakum. Ninnu nu vera?')

duo('ckd021', 'first_booking', 'A', 'hotellobby', 'ആദ്യ തവണ ബുക്കിംഗ് ചെയ്യുന്നുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ആദ്യ തവണ ബുക്കിംഗ് ചെയ്യുന്നുണ്ടോ?'), ('V', 'V', 'നീതൂ, അതെ, എന്തൊക്കെ ചോദിക്കണം?'), ('A', 'A', 'ബോർഡിംഗ് പോയിന്റ്, കോൺടാക്റ്റ് നമ്പർ, എല്ലാം എഴുത്ത് വേണം.'), ('V', 'wide', 'എഴുത്ത് രുപം കിട്ടിയിനാൽ സുരക്ഷിതം.')],
 'ബോർഡിംഗ് വിവരം\nഎഴുത്ത് വേണം', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആദ്യ തവണ ബോട്ട് ബുക്കിംഗ് ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റും കോൺടാക്റ്റ് നമ്പറും എഴുത്ത് രുപത്തിൽ വേണം. നിങ്ങൾക്ക് ഇത് വേണോ?',
 cap_en='When booking a boat for the first time, get the boarding point and contact number in writing. Do you need this?',
 cap_mg='First time la boat booking cheyyumpole boarding point contact number writing la velum. Ninnu nenu ivdu vera?')

duo('ckd022', 'online_booker', 'B', 'office', 'ഇത് ഒരാളെ അയയ്ക്കൂ!', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ബുക്കിംഗ് ചെയ്യുമ്പോൾ ഒരു കാര്യം മറക്കരുത്.'), ('V', 'V', 'നേഹേ, എന്താ, എന്റെ കൂടെ പോകുന്ന സുഹൃത്തുക്കൾക്ക് പറ്റിയത്.'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും, കുട്ടികൾക്കും, എഴുത്ത് രുപം വേണം.'), ('V', 'wide', 'സുരക്ഷ ഒന്നും മറക്കരുത്.')],
 'ലൈഫ് ജാക്കറ്റ്\nഎല്ലാവർക്കും', topics.CTAS['check'][0], theme='new',
 cap_ml='ഓൺലൈൻ ബുക്കിംഗ് ചെയ്യുമ്പോൾ ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും വേണമെന്ന് എഴുത്ത് രുപത്തിൽ ചോദിക്കൂ. ഇത് നിങ്ങളുടെ സുഹൃത്തുവിനും വേണം. അയയ്ക്കൂ.',
 cap_en='When booking online, ask in writing for life jackets for everyone. Your friend needs this too. Send it to them.',
 cap_mg='Online booking la life jacket evvaru ketum writing la chodikku. Ninnu friend kum vera. Ayaykku.')

duo('ckt023', 'first_booking', 'B', 'home', '3 കാര്യം: വാട്സാപ്പിൽ ചോദിക്കൂ!', [('A', 'wide', 'അരുണേ, ബുക്കിംഗിന് മുൻപ് 3 കാര്യം ചോദിക്കൂ.'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെ? ബോട്ടിന്റെ വീഡിയോ, ബോർഡിംഗ്, ക്യാൻസൽ.'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ എഴുത്ത് രുപത്തിൽ വേണം.'), ('V', 'wide', 'എഴുത്ത് രുപം കിട്ടിയിനാൽ സുരക്ഷിതം.')],
 'എഴുത്ത് രുപം\nനിങ്ങളുടെ സുരക്ഷ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ബുക്കിംഗിന് മുൻപ് 3 കാര്യം ചോദിക്കൂ: ബോട്ടിന്റെ വീഡിയോ, ബോർഡിംഗ് വിവരം, ക്യാൻസൽ പൊളിസി. എല്ലാം വാട്സാപ്പിൽ എഴുത്ത് രുപത്തിൽ വേണം. നിങ്ങൾക്ക് ഇത് വേണോ?',
 cap_en='Before booking, ask 3 things: boat video, boarding details, cancellation policy. Get all in writing on WhatsApp. Do you need this?',
 cap_mg='Booking la munn 3 karyam chodikku: boat video, boarding details, cancellation policy. Evva WhatsApp la writing la velum. Ninnu nenu ivdu vera?')

