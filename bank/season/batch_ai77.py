# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd370', 'winter_visitor', 'B', 'jetty', 'ക്രിസ്മസ് ന്യൂഇയർ പ്ലാൻ ഉണ്ടോ?\nഇപ്പോഴേ ബുക്ക് ചെയ്യൂ', [('A', 'wide', 'അജ്മലേ, ഡിസംബർ അവസാന വാരം ആലപ്പുഴയിൽ ഒരു ഹൗസ്ബോട്ട് കിട്ടാൻ പ്രയാസമാണോ?'), ('V', 'V', 'ഫാത്തിമാ, ആ സമയത്ത് ഭയങ്കര തിരക്കായിരിക്കും, ഇപ്പോഴേ പ്ലാൻ ചെയ്തില്ലെങ്കിൽ ബോട്ട് കിട്ടില്ല.'), ('A', 'A', 'അന്ന് റൂട്ടിലോ സമയത്തോ എന്തെങ്കിലും മാറ്റം വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'തിരക്ക് കാരണം ചെക്ക്-ഇൻ സമയത്തോ റൂട്ടിലോ മാറ്റങ്ങൾ വരാൻ ഇടയുണ്ട്.'), ('V', 'V', 'എസി വർക്ക് ചെയ്യുന്ന സമയവും റൂട്ടും വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കണം.'), ('A', 'wide', 'ശരിയാണ്, തിരക്ക് പേടിച്ച് അവസാന നിമിഷം വരെ കാത്തിരിക്കേണ്ടതില്ല.')],
 'സീസൺ യാത്രകൾ\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ക്രിസ്മസ് ന്യൂഇയർ സമയത്ത് ആലപ്പുഴയിൽ വലിയ തിരക്കായിരിക്കും. നിങ്ങളുടെ ഹൗസ്ബോട്ട് ബുക്കിംഗ് ഇപ്പോഴേ ഉറപ്പാക്കി പ്ലാൻ ചെയ്യൂ. നിങ്ങൾ എന്നത്തേക്കാണ് യാത്ര പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='Alleppey gets very busy during Christmas and New Year. Secure your houseboat booking now and plan ahead. When are you planning your trip?',
 cap_mg='Christmas New Year samayathu Alleppey-il valiya thirakkairikkum. Ningalude houseboat booking ippoze urappakki plan cheyyoo. Ningal ennathhekkanu yathra plan cheyyunnath?')
