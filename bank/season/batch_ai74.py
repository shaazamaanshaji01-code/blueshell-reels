# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd355', 'winter_visitor', 'B', 'office', 'ക്രിസ്മസ് ന്യൂഇയർ പ്ലാൻ ഉണ്ടോ?\nഇപ്പോഴേ ശ്രദ്ധിക്കണം!', [('A', 'wide', 'രാഹുലേ, ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ക്രിസ്മസ് സമയത്ത് പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, എങ്കിൽ ബുക്കിംഗ് ഇപ്പോഴേ ആലോചിക്കുന്നത് നല്ലതാണ്, തിരക്ക് കൂടും.'), ('A', 'A', 'ആ സമയത്ത് എന്തെങ്കിലും മാറ്റങ്ങൾ ഉണ്ടാകുമോ?'), ('V', 'wide', 'ചിലപ്പോൾ റൂട്ടിലോ സമയത്തോ മാറ്റം വരാം, അത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാം എഴുതി തന്നെ വാങ്ങാം.')],
 'സീസൺ തിരക്ക് മുന്നേ\nഅറിഞ്ഞു പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ക്രിസ്മസ് ന്യൂഇയർ സമയത്ത് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? തിരക്ക് കൂടുന്നതിന് മുൻപ് കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കൂ. പ്ലാനുണ്ടോ?',
 cap_en='Planning an Alleppey houseboat trip for Christmas or New Year? Check timings and routes in writing before booking. Any plans?',
 cap_mg='Christmas New Year samayathu Alleppey houseboat yathra plan cheyyunundo? Ellam choichu manassilaakkoo. Plan undo?')

duo('snd357', 'festival_seeker', 'B', 'home', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട്:\nഇതറിഞ്ഞില്ലെങ്കിൽ പണി കിട്ടും', [('A', 'wide', 'അരുണേ, ഓണത്തിന് ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യണം എന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ആ സമയത്ത് നല്ല തിരക്കായിരിക്കും, റൂട്ടുകളിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'റൂട്ട് മാറുമെന്ന് നമ്മൾ എങ്ങനെ അറിയും?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് തന്നെ റൂട്ടിനെ പറ്റി വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ഭക്ഷണത്തിന്റെ മെനുവും സമയവും ഓരോ ബോട്ടിലും മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'എല്ലാം ചോദിച്ചു മനസ്സിലാക്കി ബുക്ക് ചെയ്യാം.')],
 'ഓണം യാത്രകൾക്ക് മുൻപ്\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴയിൽ നല്ല തിരക്കായിരിക്കും. നിങ്ങളുടെ ഹൗസ്ബോട്ട് റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിക്കൂ. ഓണത്തിന് വരുന്നുണ്ടോ?',
 cap_en='Onam season is busy in Alleppey. Always confirm the houseboat route and timings via WhatsApp before your trip. Coming for Onam?',
 cap_mg='Onam season Alleppey-il nalla thirakkulla samayam aanu. Route-um timing-um munkootti choikkuka. Onathinu varunnundo?')
