# check: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd092', 'first_booking', 'B', 'jetty', 'അഡ്വാൻസ് കൊടുക്കുമ്പോൾ റിസീറ്റ്?', [('A', 'wide', 'അജ്മലേ, പണം കൈമാറി, പക്ഷേ റിസീറ്റ് വാങ്ങിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, അത് വലിയ പിഴവാണേ.'), ('A', 'A', 'എങ്ങനെ, മൊത്തം വാട്സാപ്പിലും ചോദിച്ചോ, റിസീറ്റും.'), ('V', 'wide', 'പണം കൈമാറുമ്പോൾ റിസീറ്റ് അത്യാവശ്യം.')],
 'റിസീറ്റ് ഇല്ലെങ്കിൽ\nപണം വെറുതെ.', topics.CTAS['check'][0], theme='faq',
 cap_ml='അഡ്വാൻസ് പണം കൊടുക്കുമ്പോൾ റിസീറ്റ് വാങ്ങുന്നത് അത്യാവശ്യമാണ്. അതില്ലെങ്കിൽ പിന്നെ തർക്കമുണ്ടായാൽ തെളിവ് ഒന്നുമില്ല. നിങ്ങൾ റിസീറ്റ് എടുത്തുണ്ടോ?',
 cap_en='Getting a receipt when paying the advance is essential. Without it, you have no proof if a dispute arises later. Have you always kept your receipts?',
 cap_mg='Advance panna kodukkumpol receipt vaangunathu athyavasyamaanu. Athillennkil pinn thanar-kum undayaal theliv onnum illa. Nangal receipt eduthu undoo?')

duo('ckd093', 'burned_before', 'A', 'hotellobby', 'മഴ വന്നാൽ റഫണ്ടില്ലാത്തോ?', [('A', 'wide', 'ജെയ്സൺ, മഴ വന്നതുകൊണ്ട് യാത്ര റദ്ദാക്കി, പണം മടങ്ങിയില്ല.'), ('V', 'V', 'നീതൂ, എങ്ങനെയാണ് അത്?'), ('A', 'A', 'റഫണ്ട് നിയമം അല്ലെ ചോദിക്കേണ്ടത്, മഴയ്ക്കും.'), ('V', 'wide', 'നിയമം എഴുത്ത് വാങ്ങണം, വാക്ക് മാത്രം.')],
 'നിയമം എഴുത്ത്\nവാങ്ങാൻ മറക്കരുത്.', topics.CTAS['check'][0], theme='crm',
 cap_ml='യാത്ര റദ്ദാക്കേണ്ടി വന്നാൽ പണം മടങ്ങുമോ എന്ന് മുമ്പ് ചോദിക്കണം. മഴ പോലുള്ള സാഹചര്യങ്ങൾക്കുള്ള നിയമവും എഴുത്ത് വാങ്ങണം. നിങ്ങൾക്ക് അറിയാമോ ഇത്?',
 cap_en='Ask about the refund policy before booking, especially for weather-related cancellations. Get the rules in writing, including what happens if it rains. Do you know this policy?',
 cap_mg='Yatra radakkanadhi vannathu para panna madangumoo enum munppu chodikkanam. Mazha polella saahacharyangalkkuzhil niyamamum ezuth vaanganam. Ninge ariyamo ith?')

duo('ckd094', 'big_group_booking', 'A', 'ferry', 'ആളുകൾ കൂടിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ടോണീ, കൂട്ടത്തിൽ ഒരാൾ കൂടുതൽ വന്നു, ബോട്ട് നികർത്തി.'), ('V', 'V', 'മീരേ, അത് സാധാരണ കാര്യമാണോ?'), ('A', 'A', 'അധികാവേശ്യത നിയമം അല്ലെ ചോദിക്കേണ്ടത്.'), ('V', 'wide', 'ആളുകൾ കണക്കുകൂട്ടി, എഴുത്ത് വാങ്ങി.')],
 'അധികം ആളുകൾ\nഎഴുത്ത് വാങ്ങാം.', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂട്ടമായി യാത്ര പോകുമ്പോൾ അധികം ആളുകൾ വന്നാൽ എന്ത് ചെയ്യുമെന്ന് ചോദിക്കണം. അതിനുള്ള നിയമം എഴുത്ത് വാങ്ങുന്നത് സുരക്ഷിതമാണ്. നിങ്ങൾക്ക് അറിയാമോ ഇത് നിയമം?',
 cap_en='When traveling in a group, ask what happens if extra people join. Getting the extra-person rule in writing is the safe way to go. Do you know this rule?',
 cap_mg='Kootamaayi yaatra pokumpol adhikam aalukal vannal enna cheyyumenum chodikkanam. Athinnulusil niyamam ezuth vaangunathu surakshithamaanu. Ninge ariyamo ith? niyamam?')

duo('ckd095', 'far_away_booker', 'B', 'classroom', 'ദൂരെയുള്ളവർക്ക് ഇത് അറിയില്ല.', [('A', 'wide', 'ആദർശേ, ദൂരെ നിന്ന് ബുക്കിംഗ് ചെയ്തു, ബോർഡിംഗ് സ്ഥലം മറിഞ്ഞു.'), ('V', 'V', 'നിമ്മീ, എങ്ങനെയാണ് അത് പറ്റിയത്?'), ('A', 'A', 'കൃത്യമായ ബോർഡിംഗ് പോയിന്റും കോൺടാക്റ്റും ചോദിക്കണം.'), ('V', 'wide', 'സ്ഥലം + ഫോൺ നമ്പർ, ഇത് രണ്ടും വേണം.')],
 'സ്ഥലം + ഫോൺ\nനമ്പർ എഴുത്ത്.', topics.CTAS['check'][0], theme='new',
 cap_ml='ദൂരെ നിന്ന് യാത്ര ബുക്ക് ചെയ്യുമ്പോൾ കൃത്യമായ ബോർഡിംഗ് സ്ഥലം അറിയാൻ ശ്രദ്ധിക്കുക. അന്ന് വിളിക്കേണ്ട ആളിന്റെ ഫോൺ നമ്പറും എഴുത്ത് വാങ്ങുക. നിങ്ങൾക്ക് അറിയാമോ ഇത്?',
 cap_en='When booking from far away, be sure to ask for the exact boarding point. Also get the phone number of the person to contact on that day in writing. Do you know this?',
 cap_mg='Dooru ninna yaatra book cheyyumpol krutyamaayi boarding sthalam ariyana shradhikkuka. Appan vilikkenna aalinte phone numberum ezuth vaangu. Ninge ariyamo ith?')
