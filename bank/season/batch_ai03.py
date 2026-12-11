# season: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd007', 'monsoon_lover', 'B', 'houseboat', 'മഴ പെയ്യുമോ എന്ന് അറിയില്ലേ', [('A', 'wide', 'ബൈജൂ, ഓഗസ്റ്റ് മാസം പോകാൻ ഞാൻ ആഗ്രഹിക്കുന്നു, പക്ഷേ മഴ പെയ്യുമോ എന്ന് ഭയമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എപ്പോഴും മഴ പെയ്യുന്നില്ലല്ലോ? എങ്ങനെ തീരുമാനിക്കും?'), ('A', 'A', 'പുതിയ തീയതി പ്രഖ്യാപിക്കുന്നതുവരെ കാത്തിരിക്കുക, IMD പ്രവചനം പരിശോധിക്കുക.'), ('V', 'wide', 'മതിലിന്റെ മഴ സ്വാഗതം ചെയ്യുന്നു, പക്ഷേ പുരോഗതി നോക്കണം.')],
 'മഴയുടെ സൗന്ദര്യം\nപ്രവചനം നോക്കിയാൽ മാത്രം', topics.CTAS['season'][0], theme='faq',
 cap_ml='നേഹ്റു ട്രോഫി തീയതി മാറാറുണ്ട്. യാത്ര തീരുമാനിക്കുന്നതിന് മുമ്പ് IMD പ്രവചനം പരിശോധിക്കുക. നിങ്ങളുടെ യാത്ര എപ്പോഴാണ്?',
 cap_en='Nehru Trophy dates can shift. Check IMD forecasts before confirming your trip. When are you planning to go?',
 cap_mg='Nehru Trophy dates can change. Check IMD forecast before you go. When is your trip?')

duo('snd008', 'festival_seeker', 'B', 'jetty', 'ഓണം ദിവസം ജെട്ടി നിറയും', [('A', 'wide', 'അജ്മലേ, ഓണം ദിവസം ജെട്ടിയിൽ വന്നാൽ ഞങ്ങൾക്ക് കയറാൻ കഴിയില്ലെന്ന് കേട്ടിട്ടുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, എത്ര കൂടുതൽ ആളുകളായിരിക്കും എന്ന് ನೀങ്ങൾ ഊഹിക്കാമോ?'), ('A', 'A', 'ദിനം മാറാൻ സാധ്യതയുണ്ട്, അതിനാൽ മുൻപ് തീരുമാനിക്കുക, എഴുതി തരണം.'), ('V', 'wide', 'ആഘോഷം നൽകുന്ന സമയം, പക്ഷേ മുൻപ് ഏർപ്പാടുകൾ ചെയ്യുക.')],
 'ആഘോഷം നൽകുന്ന സമയം\nമുൻപ് അറിയാൻ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഓണം ദിവസം ജെട്ടി നിറയും. മുൻപ് എഴുതി തരണം. നിങ്ങളുടെ ഓണം പദ്ധതി എന്താണ്?',
 cap_en='Jetty will be full on Onam. Get it in writing early. What is your Onam plan?',
 cap_mg='Jetty will be full on Onam. Get it in writing early. What is your Onam plan?')

duo('snd009', 'long_weekend', 'B', 'ferry', 'അവധി ദിവസം സമയം മാറും', [('A', 'wide', 'ടോണീ, അവധി ദിവസം പോകാൻ ഞാൻ ആഗ്രഹിക്കുന്നു, പക്ഷേ സമയം മാറുമോ എന്ന്'), ('V', 'V', 'മീരേ, അതെ, ദിവസം മാറാൻ സാധ്യതയുണ്ട്, എങ്ങനെ അറിയാം?'), ('A', 'A', 'എഴുതി തരണം, അന്ന് മാത്രം മാറ്റം വരാം, അതിനാൽ മുൻപ് ചോദിക്കുക.'), ('V', 'wide', 'അവധി ദിവസം സമയം മാറാം, പക്ഷേ മുൻപ് അറിയാം.')],
 'അവധി ദിവസം\nസമയം മാറാം', topics.CTAS['season'][0], theme='new',
 cap_ml='അവധി ദിവസം സമയം മാറാം. മുൻപ് ചോദിക്കുക. നിങ്ങളുടെ അവധി എപ്പോഴാണ്?',
 cap_en='Timings may change on holidays. Ask in advance. When is your holiday?',
 cap_mg='Timings may change on holidays. Ask in advance. When is your holiday?')

duo('snd010', 'monsoon_lover', 'B', 'balcony', 'മഴ പെയ്യുമ്പോൾ യാത്രയ്ക്ക്', [('A', 'wide', 'വിവേക്, മഴ പെയ്യുമ്പോൾ യാത്രയ്ക്ക് പോകാൻ എനിക്ക് ഭയമാണ്, പക്ഷേ സുഹൃത്ത് പറഞ്ഞു.'), ('V', 'V', 'അമ്മൂ, അവർ എന്താണ് പറഞ്ഞത്? മഴക്കാലത്ത് പോകാൻ സാധിക്കില്ലേ?'), ('A', 'A', 'IMD പ്രവചനം നോക്കിയാൽ മാത്രം, മഴ ഇടയ്ക്കിടെയായിരിക്കാം.'), ('V', 'wide', 'മഴക്കാലത്ത് യാത്ര, പക്ഷേ പ്രവചനം നോക്കിയാൽ മാത്രം.')],
 'മഴക്കാലത്ത് യാത്ര\nപ്രവചനം നോക്കിയാൽ മാത്രം', topics.CTAS['season'][0], theme='crm',
 cap_ml='മഴക്കാലത്ത് യാത്ര ചെയ്യാം. IMD പ്രവചനം നോക്കുക. നിങ്ങളുടെ സുഹൃത്ത് മഴ കാണണമോ?',
 cap_en='You can travel in monsoon. Check IMD forecast. Should your friend see the rain?',
 cap_mg='You can travel in monsoon. Check IMD forecast. Should your friend see the rain?')

duo('snt011', 'winter_visitor', 'A', 'beach', '3 കാര്യം:', [('A', 'wide', 'നിഖിലേ, ശീതകാലത്ത് യാത്രയ്ക്ക് പോകുമ്പോൾ 3 കാര്യം ഓർക്കണം.'), ('V', 'V', 'ദിവ്യേ, എന്തൊക്കെയാണ് ആ 3 കാര്യം? പറയൂ.'), ('A', 'A', 'IMD പ്രവചനം, എഴുതി തരണം, സമയം മാറാം.'), ('V', 'wide', 'ശീതകാലം ശാന്തതയ്ക്കാണ്, പക്ഷേ മുൻപ് അറിയാം.')],
 'ശീതകാലം ശാന്തതയ്ക്കാണ്\nമുൻപ് അറിയാം', topics.CTAS['season'][0], theme='tip',
 cap_ml='ശീതകാലത്ത് യാത്രയ്ക്ക് 3 കാര്യം: IMD, എഴുതി തരണം, സമയം. നിങ്ങളുടെ ശീതകാല പദ്ധതി എന്താണ്?',
 cap_en='3 things for winter travel: IMD, written confirmation, timings. What is your winter plan?',
 cap_mg='3 things for winter travel: IMD, written confirmation, timings. What is your winter plan?')

