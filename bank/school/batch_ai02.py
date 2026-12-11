# school: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd007', 'school_teacher', 'A', 'classroom', 'സ്കൂൾ ടൂർ പ്ലാൻ ചെയ്യുമ്പോൾ\nഈ ഒരു കാര്യം ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'ആദർശേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യാൻ എല്ലാവരും കൂടി വിളിച്ചാൽ മതിയോ?'), ('V', 'V', 'നിമ്മീ, അത് വലിയ കൺഫ്യൂഷൻ ഉണ്ടാക്കും, ഒരാളെ മാത്രം കോൺടാക്റ്റ് ആക്കൂ.'), ('A', 'A', 'അപ്പോൾ ബാക്കിയുള്ളവർക്ക് വിവരങ്ങൾ എങ്ങനെ കൃത്യമായി കിട്ടും?'), ('V', 'wide', 'വാട്സാപ്പിൽ എല്ലാം എഴുതി ചോദിച്ചു വാങ്ങിയാൽ ആർക്കും ഡൗട്ട് വരില്ല.')],
 'ഒരാൾ മാത്രം\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ഗ്രൂപ്പുകൾ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Important tips for school groups booking houseboats. Always get all details in writing via WhatsApp. Want to know more?',
 cap_mg='School group bookingil ee karyangal dharichirikkuka. Ellam WhatsAppil ezhuthi vanguka. Kooduthal ariyan agrahamundo?')

duo('scd008', 'college_rep', 'B', 'houseboat', 'കോളേജ് ട്രിപ്പിൽ കുട്ടികളുടെ\nഎണ്ണം മാറിയാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'ബൈജൂ, ബുക്കിംഗിന് ശേഷം കുറച്ചു പേർ കൂടി വരാമെന്ന് പറയുന്നുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ ബോട്ടിനും അതിന്റേതായ ഗസ്റ്റ് ലിമിറ്റ് ഉണ്ടെന്ന് ഓർക്കണം.'), ('A', 'A', 'അപ്പോൾ നേരത്തെ പറഞ്ഞ എണ്ണം മാറിയാൽ ബോട്ട് മാറേണ്ടി വരുമോ?'), ('V', 'wide', 'അതുകൊണ്ട് കൃത്യമായ എണ്ണവും പ്രായവും ചോദിച്ചു ബോധ്യപ്പെടുക.')],
 'കൃത്യമായ എണ്ണം\nനേരത്തെ പറയുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ കുട്ടികളുടെ കൃത്യമായ എണ്ണം അറിയിക്കേണ്ടത് അത്യാവശ്യമാണ്. ഓരോ ബോട്ടിനും പരിധികളുണ്ട്. ഇത് നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Accurate head count is crucial for college boat trips. Every boat has guest limits. Do you keep track of this?',
 cap_mg='College trip plan cheyyumpol head count correct ayirikkana. Oro boatnum limits undu. Ithu ningal dharichittundo?')

duo('scd009', 'tuition_centre', 'A', 'office', 'ട്യൂഷൻ സെന്റർ ടൂറിന്\nഭക്ഷണത്തിന് എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ബോട്ടിനുള്ളിലെ മെനു നമുക്ക് ഇഷ്ടമുള്ളത് പോലെ മാറ്റാമോ?'), ('V', 'V', 'നേഹേ, ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും, അത് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'കുട്ടികൾക്ക് പ്രത്യേക തരം ഭക്ഷണം വേണമെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ഭക്ഷണ കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു കൺഫേം ചെയ്യുകയാണ് നല്ലത്.')],
 'മെനു വിവരങ്ങൾ\nനേരത്തെ ചോദിക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് ട്രിപ്പുകളിൽ ഭക്ഷണ കാര്യങ്ങൾ മുൻകൂട്ടി ചർച്ച ചെയ്യണം. ഓരോ ബോട്ടിനും വ്യത്യസ്ത രീതികളാണുള്ളത്. നിങ്ങൾ ഇത് ചോദിക്കാറുണ്ടോ?',
 cap_en='Discuss food menus in advance for group trips. Every boat follows different styles. Do you ask about this?',
 cap_mg='Group tripukalil food menu nerathe chodikkanam. Oro boatnum different aanu. Ningal ithu chodikkarundo?')

duo('sct011', 'pta_planner', 'A', 'park', '3 കാര്യങ്ങൾ:\nസ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'അനന്തു, കുട്ടികളുമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ ആദ്യം ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'ഗായത്രീ, ഒന്ന്, എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'രണ്ട്, ഡെക്കിൽ കുട്ടികളെ എപ്പോഴും നിരീക്ഷിക്കാൻ ആളുണ്ടാകണം.'), ('V', 'wide', 'മൂന്ന്, എല്ലാ നിബന്ധനകളും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക.')],
 'സുരക്ഷയും വിവരങ്ങളും\nകൃത്യമായിരിക്കണം', topics.CTAS['school'][0], theme='tip',
 cap_ml='കുട്ടികളുമൊത്തുള്ള ഹൗസ്ബോട്ട് യാത്രയിൽ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. സുരക്ഷയാണ് പ്രധാനം. കൂടുതൽ ടിപ്പുകൾ വേണോ?',
 cap_en='Keep these 3 things in mind for houseboat trips with kids. Safety first. Want more tips?',
 cap_mg='Kuttikalumayi houseboatil pokumpol ee 3 karyangal sradhikkuka. Safety aanu main. Kooduthal tips veno?')

