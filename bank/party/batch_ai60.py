# party: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd265', 'anniversary', 'B', 'sunset', 'സൺസെറ്റ് സർപ്രൈസ്? ടൈമിംഗ് തെറ്റിയാൽ?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സൺസെറ്റ് സർപ്രൈസ് പ്ലാൻ. എപ്പോൾ ബോട്ടിൽ കയറണം?'), ('V', 'V', 'രശ്മീ, ക്രൂയിസിംഗ് ഹോഴ്സ് ഓരോ ദിവസവും മാറും. സൺസെറ്റ് സമയത്ത് ബോട്ട് സമുദ്രത്തിൽ ആകണമെങ്കിൽ മുൻപ് ചോദിക്കണം.'), ('A', 'A', 'റൂട്ട് മാറിയാൽ സൺസെറ്റ് നഷ്ടപ്പെടാമോ?'), ('V', 'wide', 'അതെ. കാലാവസ്ഥ അല്ലെങ്കിൽ ബോട്ടിന്റെ സകുലത അനുസരിച്ച് റൂട്ട് മാറാം. സൺസെറ്റ് സമയത്ത് റൂട്ട് എങ്ങനെയാകും എന്ന് എഴുതിയ്ക്കണം.'), ('V', 'V', 'എഴുതിയ ശ്രദ്ധിക്കുക. വാക്കിലുള്ള ഉറപ്പ് മാത്രം മതിയല്ല.'), ('A', 'wide', 'ഞാൻ ഓപ്പറേറ്ററിനോട് ടൈമിംഗ് എഴുതിയ്ക്കും.')],
 'സൺസെറ്റ് സമയം\nഎഴുതിയ്ക്കണം', topics.CTAS['party'][0], theme='faq',
 cap_ml='സൺസെറ്റ് സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ ക്രൂയിസിംഗ് ഹോഴ്സ് പരിശോധിക്കുക. ഓരോ ദിവസവും റൂട്ട് മാറാം, അതിനാൽ സൺസെറ്റ് സമയത്ത് ബോട്ട് സമുദ്രത്തിൽ ആകുമോ എന്ന് ഓപ്പറേറ്ററിനോട് എഴുതിയ്ക്കുക. ഈ ടിപ്പ് ആനിവേഴ്സറി പ്ലാൻ ചെയ്യുന്നവർക്ക് അയയ്ക്കൂ.\nനിങ്ങളുടെ ആനിവേഴ്സറി ബോട്ടിൽ ആണോ?',
 cap_en='Planning a sunset surprise? Check the cruising hours. Routes change daily, so ask the operator in writing if the boat will be out at sunset. Send this to someone planning an anniversary trip.\nIs your anniversary on a houseboat?',
 cap_mg='Sunset surprise plan cheyyumbol cruising hours parishochichu. Oru divasamum route maarum, athinakiya sunset samayathu boat samudrathil aakumo onnum operator-ond eduthikku. Iye tip anniversary plan cheyyunnavarku ayyanku.\nNingalude anniversary boat-il aanu?')

duo('ptt266', 'anniversary', 'A', 'veranda', '3 കാര്യം: ആനിവേഴ്സറി പ്ലാൻ.', [('A', 'wide', 'ബാലാ, ആനിവേഴ്സറി ബോട്ടിൽ. 3 കാര്യം ചോദിക്കണം എന്ന് പറയുന്നു.'), ('V', 'V', 'ശാന്തേ, ആദ്യം, റൂട്ട് എങ്ങനെയാകും? സൺസെറ്റ് സമയത്ത് ബോട്ട് സമുദ്രത്തിൽ ആകുമോ?'), ('A', 'A', 'രണ്ടാമതെന്ത്?'), ('V', 'wide', 'മൂന്നാമത്, കേക്ക് അല്ലെങ്കിൽ സർപ്രൈസ് ഓപ്പറേറ്റർ നൽകുമോ? നിങ്ങൾ കൊണ്ടുവരണം എന്ന് എഴുതിയ്ക്കണം.'), ('V', 'V', 'ഈ 3 കാര്യം വാട്സാപ്പിൽ എഴുതിയ്ക്കുക. അല്ലെങ്കിൽ പ്ലാൻ തെറ്റാം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾതന്നെ ചോദിക്കാം.')],
 '3 കാര്യം\nഎഴുതിയ്ക്കണം', topics.CTAS['party'][0], theme='tip',
 cap_ml='ആനിവേഴ്സറി ബോട്ടിൽ പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ചോദിക്കുക: റൂട്ട്, സൺസെറ്റ് സമയം, കേക്ക്. ഓരോ ബോട്ടിലും വ്യത്സതയുണ്ട്, അതിനാൽ എഴുതിയ്ക്കുക. ഈ ടിപ്പ് ആനിവേഴ്സറി പ്ലാൻ ചെയ്യുന്നവർക്ക് അയയ്ക്കൂ.\nനിങ്ങളുടെ ആനിവേഴ്സറി ബോട്ടിൽ ആണോ?',
 cap_en='Planning an anniversary on a boat? Ask 3 things: route, sunset time, and cake. Every boat is different, so get it in writing. Send this to someone planning an anniversary.\nIs your anniversary on a boat?',
 cap_mg='Anniversary boat-il plan cheyyumbol 3 karyam chodikkan: route, sunset samayam, cake. Oru boat-il vyathsathu unnu, athinakiya eduthikku. Iye tip anniversary plan cheyyunnavarku ayyanku.\nNingalude anniversary boat-il aanu?')

