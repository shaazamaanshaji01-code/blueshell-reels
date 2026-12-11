# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd045', 'first_timer_route', 'A', 'houseboat', 'റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന്\nകരുതുന്നവരാണോ നിങ്ങൾ?\nസത്യം അറിയാം.', [('A', 'wide', 'ബൈജൂ, എല്ലാ ബോട്ടും ഒരേ വഴിയിലാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, അല്ല, ഓരോ ബോട്ടിനും റൂട്ട് മാറും.'), ('A', 'A', 'ട്രിപ്പ് നീളവും സീസണും നോക്കും.'), ('V', 'wide', 'റൂട്ട് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'റൂട്ട് ചോദിക്കുക\nഉറപ്പുവരുത്തുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് ഫിക്സ്ഡ് അല്ലെന്ന് അറിയാമോ? ഓരോ ബോട്ടിനും റൂട്ട് വ്യത്യാസപ്പെടാം. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Did you know houseboat routes are not fixed? They vary by boat and season. Send this to someone who needs it.',
 cap_mg='ഹൗസ്ബോട്ട് റൂട്ട് ഫിക്സ്ഡ് അല്ലെന്ന് അറിയാമോ? ഓരോ ബോട്ടിനും റൂട്ട് വ്യത്യാസപ്പെടാം. Send this to a friend.')

duo('rtd046', 'lake_vs_canal', 'A', 'canal', 'വലിയ കായലും തോടും\nഒരുപോലെ കാണാമോ?\nഅറിയേണ്ടത്.', [('A', 'wide', 'സുനിലേ, വെമ്പനാട് കായൽ മാത്രം മതിയോ?'), ('V', 'V', 'പ്രിയേ, ഇടത്തരം തോടുകൾ കൂടി വേണം.'), ('A', 'A', 'ബോട്ട് സൈസ് അനുസരിച്ച് റൂട്ട് മാറും.'), ('V', 'wide', 'പോകുന്ന വഴികൾ കൃത്യമായി ചോദിക്കണം.')],
 'വഴികൾ ചോദിക്കുക\nഎഴുതി വാങ്ങുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ കായലും ഇടുങ്ങിയ തോടുകളും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? നിങ്ങളുടെ അടുത്ത ട്രിപ്പിന് ഇത് സഹായിക്കും.',
 cap_en='What is the difference between the main lake and narrow canals? This will help your next trip plan.',
 cap_mg='വലിയ കായലും ഇടുങ്ങിയ തോടുകളും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? Plan your trip accordingly.')

duo('rtd047', 'village_life', 'B', 'veranda', 'ഗ്രാമ കാഴ്ചകൾ കാണാൻ\nഏത് വഴിയിലൂടെ പോകണം?', [('A', 'wide', 'ബാലാ, നാട്ടിൻപുറം കാണാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ശാന്തേ, എല്ലാ റൂട്ടിലും അത് കിട്ടില്ല.'), ('A', 'A', 'ചെറിയ തോടുകളുള്ള വഴി ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ റൂട്ട് ഡെയിൽസ് വാങ്ങുക.')],
 'ഗ്രാമ കാഴ്ചകൾ\nഅറിഞ്ഞു പോകുക', topics.CTAS['route'][0], theme='new',
 cap_ml='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ ആസ്വദിക്കാൻ ഏത് റൂട്ടാണ് നല്ലത്? ഈ കാര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുക.',
 cap_en='Which route is best to enjoy village life? Always ask these details in advance.',
 cap_mg='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ ആസ്വദിക്കാൻ ഏത് റൂട്ടാണ് നല്ലത്? Ask these details beforehand.')

duo('rtt048', 'short_time', 'B', 'ferry', '3 കാര്യം: സമയം\nകുറവാണെങ്കിൽ റൂട്ട്\nഎങ്ങനെ മാറ്റാം?', [('A', 'wide', 'ടോണീ, ഒരു ദിവസം മാത്രം സമയമുണ്ട്.'), ('V', 'V', 'മീരേ, എല്ലാം കാണാൻ പറ്റുമോ?'), ('A', 'A', 'ട്രിപ്പ് ലെങ്ത് അനുസരിച്ച് റൂട്ട് മാറും.'), ('V', 'wide', 'പ്രധാന സ്ഥലങ്ങൾ മാത്രം ചോദിക്കുക.')],
 'സമയം കുറവാണെങ്കിൽ\nറൂട്ട് ചുരുക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='സമയം കുറഞ്ഞ ട്രിപ്പുകളിൽ റൂട്ട് എങ്ങനെ തിരഞ്ഞെടുക്കണം? ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='How to choose a route for a short trip? Keep these three things in mind.',
 cap_mg='സമയം കുറഞ്ഞ ട്രിപ്പുകളിൽ റൂട്ട് എങ്ങനെ തിരഞ്ഞെടുക്കണം? Keep these three things in mind.')

duo('rtd049', 'lake_vs_canal', 'A', 'jetty', 'വെമ്പനാട് കായലിൽ\nമാത്രം കറങ്ങിയാൽ\nമതിയാകുമോ?', [('A', 'wide', 'അജ്മലേ, കായൽ മാത്രം കാണാൻ തോന്നും.'), ('V', 'V', 'ഫാത്തിമാ, എന്നാൽ തോടുകളും കാണേണ്ടേ?'), ('A', 'A', 'റൂട്ട് ഓരോ ബോട്ടിനും മാറും.'), ('V', 'wide', 'എതൊക്കെ ഏരിയ കവർ ചെയ്യും ചോദിക്കൂ.')],
 'എല്ലാ വഴികളും\nചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='വെമ്പനാട് കായലും ചെറിയ തോടുകളും ഒരേപോലെ കാണാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?',
 cap_en='What to look for to experience both the main lake and narrow canals?',
 cap_mg='വെമ്പനാട് കായലും ചെറിയ തോടുകളും ഒരേപോലെ കാണാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?')
