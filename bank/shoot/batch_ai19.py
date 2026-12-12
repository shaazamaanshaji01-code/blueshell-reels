# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd088', 'prewedding', 'B', 'houseboat', 'പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ട് ലൈറ്റ്\nഏത് സമയം കിട്ടും?', [('A', 'wide', 'ബൈജൂ, വെളിച്ചം കുറഞ്ഞ് ഫോട്ടോ മങ്ങിപ്പോയോ'), ('V', 'V', 'ലക്ഷ്മീ, ഗോൾഡൻ അവർ സമയം ചോദിച്ചോ'), ('A', 'A', 'രാവിലെയും വൈകുന്നേരവും നോക്കൂ'), ('V', 'wide', 'കൃത്യമായ സമയം മുൻകൂട്ടി ചോദിക്കുക')],
 'നല്ല വെളിച്ചത്തിൽ\nഫോട്ടോ എടുക്കാം', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ടിന് നല്ല വെളിച്ചം ലഭിക്കാൻ എപ്പോഴാണ് അനുയോജ്യമായ സമയം എന്ന് അറിയാമോ? ബോട്ട് യാത്രയിൽ ഫോട്ടോ എടുക്കുമ്പോൾ ഇത് പ്രധാനമാണ്. നിങ്ങളുടെ ഷൂട്ടിംഗ് സമയത്തെക്കുറിച്ച് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി സംസാരിച്ചിട്ടുണ്ടോ?',
 cap_en='Do you know the best time to get good lighting for a pre-wedding shoot? This is important when taking photos during a boat trip. Have you talked to the operator about your shooting time in advance?',
 cap_mg='Pre-wedding shootinu nalla velicham labhikkan eppozhanu anuyojyaya samayam ennu ariyamo? Boat yatrayil foto edukkumbol ithu pradhanamanu. Ningalude shooting samayathekkurichu operatorodu munkooti samsarichittundo?')

duo('shd089', 'content_creator', 'B', 'canal', 'കണ്ടന്റ് ഷൂട്ട് ചെയ്യുമ്പോൾ\nഡ്രോൺ പറത്താമോ?', [('A', 'wide', 'സുനിലേ, ഡ്രോൺ പെട്ടെന്ന് പറത്തി പ്രശ്നമായോ'), ('V', 'V', 'പ്രിയേ, ചട്ടങ്ങൾ എന്താണെന്ന് നോക്കിയോ'), ('A', 'A', 'ഇന്ത്യൻ ഡ്രോൺ ചട്ടങ്ങൾ ബാധകമാണ്'), ('V', 'wide', 'പറത്തുന്നതിന് മുൻപ് അനുമതി തേടുക')],
 'ചട്ടങ്ങൾ അറിഞ്ഞ്\nമാത്രം പറത്തുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='കണ്ടന്റ് ഷൂട്ടിനിടയിൽ ഡ്രോൺ പറത്തുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? അനുമതി ഇല്ലാതെയുള്ള പറത്തൽ പ്രശ്നമാകും. ഇന്ത്യയിലെ ഡ്രോൺ ചട്ടങ്ങൾ അനുസരിച്ച് മുൻകൂർ അനുമതി ആവശ്യമാണ്.',
 cap_en="What should you keep in mind while flying a drone during a content shoot? Flying without permission can cause trouble. Prior permission is required according to India's drone rules.",
 cap_mg='Content shootinidayil drone parathumbol enthokke shraddhikkanam? Anumathi illathayulla parathal prashnamakum. Indiayile drone chathangal anusarichu munkoor anumathi avashyamanu.')

duo('shd091', 'brand_shoot', 'B', 'balcony', 'ബ്രാൻഡ് ഷൂട്ട് ലൊക്കേഷൻ\nപെട്ടെന്ന് മാറിയോ?', [('A', 'wide', 'വിവേക്, റൂട്ടും സമയവും മാറി ബുദ്ധിമുട്ടായോ'), ('V', 'V', 'അമ്മൂ, എല്ലാം കൃത്യമായി ചോദിച്ചറിഞ്ഞോ'), ('A', 'A', 'എല്ലാ വിവരവും വാട്സാപ്പിൽ വാങ്ങുക'), ('V', 'wide', 'മാറ്റങ്ങൾ മുൻകൂട്ടി ഉറപ്പാക്കുക')],
 'വിവരങ്ങൾ വാട്സാപ്പിൽ\nവാങ്ങി വെക്കുക', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ബ്രാൻഡ് ഷൂട്ടിനിടയിൽ റൂട്ടോ സമയമോ പെട്ടെന്ന് മാറിയാൽ എന്തുചെയ്യും? ഇത്തരം കാര്യങ്ങൾ ബുദ്ധിമുട്ടാകാതിരിക്കാൻ മുൻകൂട്ടി സംസാരിക്കണം. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് എങ്ങനെയുണ്ട്?',
 cap_en="What to do if the route or time changes suddenly during a brand shoot? Talk in advance so such things don't cause trouble. How about getting all details in writing on WhatsApp?",
 cap_mg='Brand shootinidayil routo samayamo pettennu mariyal enthucheyyum? Ithrem karyangal budhimuttakathirikkan munkooti samsarikkanam. Ella விவரങ്ങളും whatsappil ezhuthi vangunnathu enganeyundu?')

duo('shd092', 'save_the_date', 'B', 'sunset', 'സേവ് ദി ഡേറ്റ് ഷൂട്ട്\nവസ്ത്രങ്ങൾ മാറ്റാൻ വിഷമമോ?', [('A', 'wide', 'ലിജോ, ബോട്ടിനുള്ളിൽ സ്ഥലം പരതിയോ'), ('V', 'V', 'രശ്മീ, വസ്ത്രങ്ങൾ മാറ്റാൻ ബുദ്ധിമുട്ടാണോ'), ('A', 'A', 'ആവശ്യമായ സൗകര്യം മുൻകൂട്ടി ചോദിക്കുക'), ('V', 'wide', 'ഓപ്പറേറ്ററോട് കാര്യങ്ങൾ സംസാരിക്കാം')],
 'മുൻകൂട്ടി ചോദിച്ചാൽ\nബുദ്ധിമുട്ട് ഒഴിവാക്കാം', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ടിനിടയിൽ വസ്ത്രങ്ങൾ മാറാൻ ബോട്ടിനുള്ളിൽ സൗകര്യമുണ്ടോ? ഇത് ഓരോ ബോട്ടിനെയും ആശ്രയിച്ച് മാറും. ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാൻ യാത്രയ്ക്ക് മുൻപ് തന്നെ ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Is there a facility inside the boat to change clothes during a save the date shoot? This varies depending on each boat. Ask and understand from the operator before the trip to avoid troubles.',
 cap_mg='Save the date shootinidayil vasthrangal maran bottinullil saukaryamundo? Ithu oro botteyinum ashrayichu marum. Budhimuttukal ozhivakkan yatraykkum munpu thanne operatorodu chochithu manassilakkuka.')

duo('shd094', 'prewedding', 'A', 'ferry', 'പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ട് പ്ലാൻ\nതെറ്റിപ്പോയോ?', [('A', 'wide', 'ടോണീ, സമയം തെറ്റി യാത്ര മുടങ്ങിയോ'), ('V', 'V', 'മീരേ, കാര്യങ്ങൾ ചോദിക്കാൻ മറന്നോ'), ('A', 'A', 'ബോട്ട് യാത്രയിലെ വിവരങ്ങൾ തിരക്കുക'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങുക')],
 'സുഹൃത്തിന് ഈ\nറീൽ അയച്ചു കൊടുക്കൂ', topics.CTAS['shoot'][0], theme='new',
 cap_ml='പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന ഒരു സുഹൃത്ത് നിങ്ങളോടൊപ്പമുണ്ടോ? എങ്കിൽ ഈ വിവരം അവർക്ക് ഉപകാരപ്പെടും. ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Is there a friend planning a pre-wedding shoot with you? Then this info will be useful to them. Send this reel to that friend planning a shoot.',
 cap_mg='Pre-wedding shoot plan cheyyunna oru suhruth ningalodoppamundo? Engil ee vivaram avarkku upakarappedom. Shoot plan cheyyunna aa suhruthinu ee reel ayachu kodukku.')

