# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd078', 'first_timer_route', 'B', 'houseboat', 'റൂട്ട് എപ്പോഴും ഒരേപോലെയാണോ?', [('A', 'wide', 'ബൈജൂ, റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന് കരുതുന്നവരുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ ഇത് മാറുന്നതാണോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും റൂട്ട് വ്യത്യാസമുണ്ട്.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കുക.')],
 'റൂട്ട് മാറാം\nഎഴുതി വാങ്ങുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന് കരുതുന്നവരുണ്ട്. ബോട്ടിനനുസരിച്ച് റൂട്ട് മാറും. വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കുക. റൂട്ട് മാറ്റങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?',
 cap_en='Many think routes are fixed. They vary by boat and day. Always check in writing. Did you know routes can change?',
 cap_mg='റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന് കരുതുന്നവരുണ്ട്. ബോട്ടിനനുസരിച്ച് റൂട്ട് മാറും. വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കുക. റൂട്ട് മാറ്റങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?')

duo('rtd079', 'lake_vs_canal', 'A', 'canal', 'വലിയ കായലും തോടും കാണാമോ?', [('A', 'wide', 'സുനിലേ, രണ്ടും ഒരുപോലെ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, ഇത് ബോട്ടിന്റെ അളവിനെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'എല്ലാ സ്ഥലത്തും വലിയ ബോട്ട് പോകില്ല.'), ('V', 'wide', 'പോണ വഴി വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'വഴി ചോദിക്കുക\nവ്യക്തത വരുത്തുക', topics.CTAS['route'][0], theme='new',
 cap_ml='വലിയ കായലും തോടുകളും ഒരുപോലെ കാണാൻ കഴിയുമോ? അത് ബോട്ടിന്റെ വലുപ്പത്തെ ആശ്രയിച്ചിരിക്കുന്നു. വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തത വരുത്തുക.',
 cap_en='Can you see both large lakes and canals? It depends on the boat size. Always ask via WhatsApp for clarity.',
 cap_mg='വലിയ കായലും തോടുകളും ഒരുപോലെ കാണാൻ കഴിയുമോ? അത് ബോട്ടിന്റെ വലുപ്പത്തെ ആശ്രയിച്ചിരിക്കുന്നു. വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തത വരുത്തുക.')

duo('rtd081', 'short_time', 'A', 'jetty', 'സമയം കുറവാണെങ്കിൽ റൂട്ട് മാറ്റാമോ?', [('A', 'wide', 'അജ്മലേ, ഒരു ദിവസം കൊണ്ട് എല്ലാം കാണണം.'), ('V', 'V', 'ഫാത്തിമാ, സമയം കുറയുമ്പോൾ എന്ത് ചെയ്യും?'), ('A', 'A', 'ട്രിപ്പ് നീളത്തിനനുസരിച്ച് റൂട്ട് മാറും.'), ('V', 'wide', 'വിവരങ്ങൾ എഴുതി വാങ്ങുക.')],
 'സമയം നോക്കുക\nറൂട്ട് ചോദിക്കുക', topics.CTAS['route'][0], theme='new',
 cap_ml='സമയം കുറവാണെങ്കിൽ റൂട്ട് എങ്ങനെ മാറ്റാം? ട്രിപ്പ് നീളത്തിനനുസരിച്ച് റൂട്ട് മാറും. വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ചു വാങ്ങുക.',
 cap_en='Short on time? Routes change based on trip duration. Always get the details in writing via WhatsApp.',
 cap_mg='സമയം കുറവാണെങ്കിൽ റൂട്ട് എങ്ങനെ മാറ്റാം? ട്രിപ്പ് നീളത്തിനനുസരിച്ച് റൂട്ട് മാറും. വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ചു വാങ്ങുക.')
