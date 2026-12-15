# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd223', 'winter_visitor', 'A', 'office', 'ക്രിസ്മസ് ന്യൂഇയർ യാത്രകൾ\nഇപ്പോഴേ പ്ലാൻ ചെയ്തില്ലെങ്കിൽ പെടും', [('A', 'wide', 'രാഹുലേ, ഡിസംബറിൽ ആലപ്പുഴയിൽ ഒരു ഹൗസ്ബോട്ട് കിട്ടാൻ പാടാണോ?'), ('V', 'V', 'നേഹേ, അതെ, ആ സമയത്ത് തിരക്ക് വളരെ കൂടുതൽ ആയതുകൊണ്ട് നേരത്തെ ബുക്ക് ചെയ്യണം.'), ('A', 'A', 'റൂട്ടും ഭക്ഷണവും ഒക്കെ അന്ന് മാറാൻ സാധ്യത ഉണ്ടോ?'), ('V', 'wide', 'തിരക്കുള്ള ദിവസങ്ങളിൽ സമയക്രമവും റൂട്ടും മാറിയേക്കാം, അത് ചോദിക്കണം.'), ('V', 'V', 'എല്ലാം മുൻകൂട്ടി എഴുതി ചോദിച്ചു വാങ്ങിയാൽ പിന്നീട് ബുദ്ധിമുട്ട് വരില്ല.'), ('A', 'wide', 'അതെയല്ലേ, ഇപ്പോഴേ കാര്യങ്ങൾ ചോദിച്ചു തുടങ്ങാം.')],
 'നേരത്തെ ചോദിച്ചു\nയാത്ര ഉറപ്പിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഡിസംബർ സീസണിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ആഗ്രഹിക്കുന്നവർ ശ്രദ്ധിക്കുക. തിരക്ക് കൂടുന്ന സമയമായതിനാൽ മുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Alleppey houseboat bookings for Christmas and New Year are filling up. Plan ahead to avoid last-minute issues. Need more details?',
 cap_mg='December season Alleppey houseboat yathra plan cheyyunundo? Advance booking anu nallathu. Doubt undo? Comment cheyyu.')

duo('snd226', 'long_weekend', 'B', 'railway', 'ഒക്ടോബർ-മാർച്ച് vs ഏപ്രിൽ-മെയ്:\nഏത് സമയമാണ് നല്ലത്?', [('A', 'wide', 'ദിനേശേ, ആലപ്പുഴ യാത്രക്ക് ഏറ്റവും അനുയോജ്യമായ മാസം ഏതാണ്?'), ('V', 'V', 'ഷീബേ, ഓരോ സീസണിലും ഓരോ അനുഭവമാണ്, കാലാവസ്ഥ മാറുന്നതിനനുസരിച്ച് മാറ്റമുണ്ടാകും.'), ('A', 'A', 'വേനൽക്കാലത്ത് എസി സമയം മാറാൻ സാധ്യത ഉണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, എസി എത്ര മണിക്കൂർ കിട്ടും എന്ന് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയവും റൂട്ടും ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'എല്ലാം ചോദിച്ചു മനസ്സിലാക്കി ഒരു തീരുമാനമെടുക്കാം.')],
 'സീസൺ അനുസരിച്ചു\nസമയം ചോദിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രക്ക് അനുയോജ്യമായ സമയം ഏതാണ്? ഓരോ മാസത്തെയും പ്രത്യേകതകൾ അറിഞ്ഞു യാത്ര പ്ലാൻ ചെയ്യൂ. നിങ്ങൾക്ക് ഏത് സീസണാണ് ഇഷ്ടം?',
 cap_en='When is the best time for an Alleppey houseboat trip? AC hours and routes can vary by season. Which month are you planning to visit?',
 cap_mg='Alleppey trip pokan ethu masam anu nallathu? AC timings check cheyyan marakkalle. Ethu season anu ishtam? Comment cheyyu.')
