# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd120', 'summer_holiday', 'B', 'jetty', 'സീസൺ തിരക്ക് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, അവധി ദിവസങ്ങളിൽ നല്ല തിരക്കാകും.'), ('V', 'V', 'ഫാത്തിമാ, റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരവും എഴുതി വാങ്ങുക.')],
 'തിരക്കുള്ള ദിവസങ്ങളിൽ\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['season'][1], theme='crm',
 cap_ml='അവധി ദിവസങ്ങളിലും ഫെസ്റ്റിവൽ സീസണിലും ആലപ്പുഴയിൽ നല്ല തിരക്ക് അനുഭവപ്പെടാറുണ്ട്. യാത്രാ റൂട്ടും സമയവും മാറുമോ എന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Peak season and holidays can be very busy in Alleppey. Ask in advance if routes and timings change. Send this to friends.',
 cap_mg='Peak season and holidays-il Alleppey-il nalla thirakkundu. Route and timings marum ennariyipidikkuka. ee vivaram friends-ine send cheyyuka.')

duo('snd122', 'winter_visitor', 'A', 'homestay', 'വിന്റർ സീസൺ യാത്ര എപ്പോൾ?', [('A', 'wide', 'ജോമോനേ, ഈ സമയത്ത് നല്ല കാലാവസ്ഥയാണ്.'), ('V', 'V', 'ടീനേ, എല്ലാ ദിവസവും തിരക്ക് വരുമോ?'), ('A', 'A', 'ദിവസങ്ങൾ അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ചോദിച്ച് വ്യക്തത വരുത്തുക.')],
 'വിന്റർ സീസൺ യാത്ര\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='വിന്റർ സീസണിൽ ആലപ്പുഴയിലേക്ക് നിരവധി സഞ്ചാരികൾ എത്താറുണ്ട്. ആ സമയത്തെ റൂട്ടുകളും എസി സമയവും ബോട്ട് ഉടമകളോട് ചോദിച്ചു മനസ്സിലാക്കുക. സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Winter brings many visitors to Alleppey. Ask operators about routes and AC hours for that season. Comment SEASON.',
 cap_mg='Winter season-il Alleppey-ilekku varumbol routesum AC hoursum operatorsnod chodichu manassilakkuka. Comment SEASON.')

duo('snt124', 'summer_holiday', 'B', 'balcony', 'സമ്മർ അവധി യാത്ര ചെയ്യുമ്പോൾ', [('A', 'wide', 'വിവേക്, ചൂട് കൂടുതലുള്ള സമയമാണിത്.'), ('V', 'V', 'അമ്മൂ, എസി സമയം എങ്ങനെ അറിയും?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'സമ്മർ യാത്രകളിൽ\nഎസി സമയം ചോദിക്കൂ', topics.CTAS['season'][1], theme='tip',
 cap_ml='കടുത്ത ചൂടിൽ യാത്ര ചെയ്യുമ്പോൾ എസി പ്രവർത്തിക്കുന്ന സമയത്തെക്കുറിച്ച് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ബോട്ടിനനുസരിച്ച് ഇത് മാറാറുണ്ട്. ഈ വിവരം നിങ്ങളുടെ സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask clearly about AC working hours during summer trips as it varies by boat. Send this reel to your brother.',
 cap_mg='Summer trip-il AC working hours engane ennulla karyam boat operatornod chodichu manassilakkuka. ee reel your brother-ilekku send cheyyuka.')

