# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd316', 'big_gang', 'B', 'houseboat', 'ഒരു ബോട്ടിൽ എത്ര പേർക്ക്\nകയറാൻ സാധിക്കും?', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾ വലിയൊരു ഗ്രൂപ്പാണ്, ആലപ്പുഴയിൽ ഒരു ബോട്ടിൽ തന്നെ എല്ലാവർക്കും കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, അത് ഓരോ ബോട്ടിന്റെയും കപ്പാസിറ്റി അനുസരിച്ചിരിക്കും. എല്ലാ ബോട്ടും ഒരുപോലെയല്ല.'), ('A', 'A', 'അപ്പോൾ വലിയ ഗ്രൂപ്പിന് രണ്ട് ബോട്ട് എടുക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'ആളെണ്ണം കൂടുതലാണെങ്കിൽ രണ്ട് ബോട്ട് വേണ്ടി വരും. അത് ബോട്ട് ഉടമയോട് ചോദിക്കണം.'), ('V', 'V', 'ഗസ്റ്റ് ലിമിറ്റ് എത്രയാണെന്ന് കൃത്യമായി ചോദിച്ച് വാട്സാപ്പിൽ കൺഫർമേഷൻ വാങ്ങണം.'), ('A', 'wide', 'അതറിയാതെ ബുക്ക് ചെയ്താൽ പണിയാകും അല്ലേ? ഞാൻ ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nനേരത്തെ ചോദിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്നത് ഓരോ ബോട്ടിനും വ്യത്യസ്തമാണ്. വലിയ ഗ്രൂപ്പാണെങ്കിൽ ഇത് കൃത്യമായി ചോദിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Guest limits vary for each houseboat in Alleppey. Always confirm the capacity for your group size before booking. Ask your doubts.',
 cap_mg='Houseboat-il ethra perkku kayaram ennathu oro boatinu vyathyasam aanu. Group size adyam parayu. Ningalude doubts chodikkoo.')

duo('grd318', 'girls_trip', 'A', 'balcony', 'ഗ്രൂപ്പായി വരുമ്പോൾ ഓരോ\nബോട്ടിലും എത്ര റൂമുകൾ ഉണ്ടാകും?', [('A', 'wide', 'വിവേക്, ഞങ്ങൾ പെൺകുട്ടികൾ മാത്രമുള്ള ഗ്രൂപ്പാണ്, എല്ലാവർക്കും കൂടി ഒരു ബോട്ടിൽ എത്ര റൂം കിട്ടും?'), ('V', 'V', 'അമ്മൂ, ഹൗസ്ബോട്ടുകളിൽ ഒന്ന് മുതൽ പത്തും അതിലധികവും റൂമുകൾ ഉള്ള ബോട്ടുകളുണ്ട്.'), ('A', 'A', 'അപ്പോൾ ഞങ്ങളുടെ എണ്ണത്തിന് അനുസരിച്ചുള്ള ബോട്ട് കിട്ടുമോ?'), ('V', 'wide', 'തീർച്ചയായും, പക്ഷേ നിങ്ങൾ എത്ര പേരുണ്ടെന്നും എത്ര റൂം വേണമെന്നും മുൻകൂട്ടി പറയണം.'), ('V', 'V', 'എസി വർക്ക് ചെയ്യുന്ന സമയം ഉൾപ്പെടെയുള്ള കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'റൂമുകളുടെ എണ്ണം കൃത്യമായി ചോദിച്ചിട്ട് തന്നെ ബുക്ക് ചെയ്യാം.')],
 'റൂമുകളുടെ എണ്ണം\nനേരത്തെ ഉറപ്പാക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ റൂമുകളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ആവശ്യമായ ബെഡ്റൂമുകൾ ഉള്ള ബോട്ട് തന്നെ തിരഞ്ഞെടുക്കാൻ ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Room counts vary in houseboats. Always confirm the number of bedrooms and AC timings before booking. Comment GROUP for details.',
 cap_mg='Group yathrakalil bedroom count mikacha reethiyil thiranjedukkanam. AC timings koodi chodichu manassilakku. Kooduthal ariyan GROUP ennu comment cheyyu.')

duo('grd319', 'big_gang', 'B', 'veranda', 'ഈ വീഡിയോ ആ വലിയ\nഗ്രൂപ്പിന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ബാലാ, ഗ്രൂപ്പായി ആലപ്പുഴയ്ക്ക് പോകുമ്പോൾ വലിയ ബോട്ട് മതിയോ അതോ രണ്ട് ചെറിയ ബോട്ട് മതിയോ?'), ('V', 'V', 'ശാന്തേ, അത് നിങ്ങളുടെ ഗ്രൂപ്പിന്റെ താല്പര്യം പോലെയിരിക്കും. രണ്ടിനും ഗുണങ്ങളുണ്ട്.'), ('A', 'A', 'രണ്ട് ബോട്ടാണെങ്കിൽ ഞങ്ങൾക്ക് ഒരുമിച്ച് യാത്ര ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'പകൽ സമയത്ത് രണ്ട് ബോട്ടും അടുത്തടുത്ത് തന്നെ പോകാൻ പറയാം, പക്ഷേ അത് നേരത്തെ സംസാരിക്കണം.'), ('V', 'V', 'ഭക്ഷണവും റൂട്ടും ഒക്കെ രണ്ട് ബോട്ടിലും ഒരുപോലെയാണോ എന്നും ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'ഇത് ആ ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന അനിയന് അയച്ചു കൊടുക്കാം.')],
 'ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന\nആൾക്ക് ഇത് അയക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പായി ആലപ്പുഴയിൽ വരുമ്പോൾ രണ്ട് ബോട്ട് വേണോ എന്നത് നേരത്തെ തീരുമാനിക്കണം. ഈ വീഡിയോ നിങ്ങളുടെ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ആൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a trip with a big gang? Decide early if you need one large boat or two. Send this to the person planning your trip.',
 cap_mg='Valiya group aayi Alleppey varumpol 2 boat veno ennathu nerathe theerumanikkanam. Ee video ningalude trip plan cheyyunna aalkku ayachu kodukkoo.')

