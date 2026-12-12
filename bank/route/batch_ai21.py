# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd093', 'first_timer_route', 'B', 'houseboat', 'ബോട്ട് എങ്ങോട്ടൊക്കെ പോകും എന്ന്\nആദ്യം ചോദിക്കാത്തത് എന്തുകൊണ്ട്?', [('A', 'wide', 'ബൈജൂ, റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന് കരുതുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെയാണ് മാറുന്നത്?'), ('A', 'A', 'ബോട്ടും ദിവസവും അനുസരിച്ച് മാറും.'), ('V', 'wide', 'റിട്ടൺ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.')],
 'റൂട്ട് മാറാം\nഎഴുതി വാങ്ങൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് എപ്പോഴും ഒരേപോലെ ആയിരിക്കില്ല. ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് ഇത് മാറാറുണ്ട്. ഏത് വഴിയാണ് പോകുന്നത് എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക.',
 cap_en='Houseboat routes are never fixed. They vary by boat and day. Always ask for the route details in writing on WhatsApp before you go.',
 cap_mg='Houseboat route eppozhum orepole ayirikilla. Oru boatinum divasathinum അനുസരിച്ച് ഇത് maarum. Ethu vazhiyanu pokunnathu ennnu WhatsAppil chodichu urappakuka.')

duo('rtd094', 'lake_vs_canal', 'A', 'jetty', 'വലിയ കായലും തോടും കാണാൻ\nഏത് വഴി നോക്കണം?', [('A', 'wide', 'അജ്മലേ, വെമ്പനാട് കായൽ മാത്രം കാണാം.'), ('V', 'V', 'ഫാത്തിമാ, തോടുകളിലൂടെ പോകാൻ പറ്റുമോ?'), ('A', 'A', 'അത് ബോട്ടിന്റെ വലിപ്പം പോലെയാണ്.'), ('V', 'wide', 'ഏത് പ്രദേശങ്ങൾ കാണുമെന്ന് ചോദിക്കുക.')],
 'കായലും തോടും\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='വലിയ വെമ്പനാട് കായലും ചെറിയ തോടുകളും കാണാൻ ആഗ്രഹമുണ്ടോ? ഈ ട്രിപ്പ് എവിടെയൊക്കെ പോകുമെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Want to see both the large Vembanad lake and narrow canals? Ask in advance which areas the trip will cover.',
 cap_mg='Valiya Vembanad kayalum cheriya thodukalum kanan agrahamundo? Ee trip evideyokke pokumennu munkooti chodichu manassilakkuka.')

duo('rtd095', 'village_life', 'B', 'canal', 'ഗ്രാമ കാഴ്ചകൾ കാണാൻ\nവഴി അറിയാമോ?', [('A', 'wide', 'സുനിലേ, എല്ലാ ബോട്ടും ഒരേ വഴിയിലല്ല.'), ('V', 'V', 'പ്രിയേ, പിന്നെ എങ്ങനെയാണ് വഴി?'), ('A', 'A', 'ജലനിരപ്പും സീസണും നോക്കിയാണ്.'), ('V', 'wide', 'വഴി വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ഗ്രാമ കാഴ്ചകൾ\nറൂട്ട് നോക്കാം', topics.CTAS['route'][0], theme='crm',
 cap_ml='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ കാണാൻ റൂട്ട് വളരെ പ്രധാനമാണ്. സർക്കാര് നിയമങ്ങളും ജലനിരപ്പും അനുസരിച്ച് റൂട്ട് മാറാം.',
 cap_en='Village views depend a lot on the route. Routes can change based on water levels and government rules.',
 cap_mg='Nattinpurathe kazhchakal kanan route valaya pradhanamanu. Sarkar niyamangalum jalanirappum അനുസരിച്ച് route maram.')
