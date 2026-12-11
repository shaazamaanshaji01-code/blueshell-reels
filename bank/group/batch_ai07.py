# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd033', 'office_friends', 'A', 'office', 'ഗ്രൂപ്പിൽ ആളുകൾ കൂടിയാൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ടീം ഫുൾ വരുന്നുണ്ട്. ആളെണ്ണം കൂടിയാൽ കുഴപ്പമാകുമോ?'), ('V', 'V', 'നേഹേ, അതറിയാൻ ബുക്കിംഗിന് മുൻപ് തന്നെ ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിനും കൃത്യമായ ഗസ്റ്റ് ലിമിറ്റ് ഉണ്ട്.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങുന്നതാണ് സുരക്ഷിതം.')],
 'ആളെണ്ണം കൂടിയാൽ\nനേരത്തെ അറിയിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ അവസാന നിമിഷം ആളുകൾ കൂടിയാൽ ബോട്ട് മാറ്റി ക്രമീകരിക്കേണ്ടി വരാം. ഓരോ ബോട്ടിനും അനുവദിച്ച ആളുകളുടെ എണ്ണത്തിൽ വ്യത്യാസമുണ്ട്. കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കാറുണ്ടോ?',
 cap_en='Guest limits vary by boat. Always inform the operator in advance if your group size changes to avoid last-minute issues. Do you get booking terms in writing?',
 cap_mg='Group yathrakalil aalenam koodiyaal advance aayi ariyikkano? Ellam WhatsApp-il ezhuthi vaanguka.')

duo('grd035', 'big_gang', 'B', 'veranda', 'വലിയ ഗ്രൂപ്പിന്\nരണ്ട് ബോട്ട് വേണമെന്നുണ്ടോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ വലിയൊരു ഗ്രൂപ്പാണ്, എല്ലാവർക്കും ഒരു ബോട്ട് മതിയോ?'), ('V', 'V', 'ശാന്തേ, ആളുകളുടെ എണ്ണവും മുറികളുടെ ആവശ്യവും അനുസരിച്ചാണ് തീരുമാനം.'), ('A', 'A', 'ചിലപ്പോൾ രണ്ട് ബോട്ടുകൾ വേണ്ടി വന്നേക്കാം.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിച്ച് വാങ്ങുക.')],
 'ആളുകളുടെ എണ്ണം\nകൃത്യമായി പറയുക', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് ഒരു ബോട്ട് മതിയോ അതോ രണ്ട് ബോട്ട് വേണമെന്നോ തീരുമാനിക്കുന്നത് ഗസ്റ്റ് ലിമിറ്റ് നോക്കിയാണ്. ബെഡ്റൂമുകളുടെ എണ്ണവും പ്രധാനമാണ്. ഗ്രൂപ്പ് യാത്രകൾ പ്ലാൻ ചെയ്യാറുണ്ടോ?',
 cap_en='Depending on group size and bedroom requirements, you might need more than one boat. Always clarify capacity beforehand. Are you planning a big group trip?',
 cap_mg='Valiya group aanengil ethra boat venam? Booking-nu munpu ചോദിച്ചു ഉറപ്പാക്കൂ.')

duo('grd037', 'girls_trip', 'A', 'balcony', 'യാത്ര സമയം\nഎല്ലാവർക്കും ഒരുപോലെയാണോ?', [('A', 'wide', 'വിവേക്, ഗേൾസ് ട്രിപ്പാണ്, ക്രൂയിസിംഗ് സമയം എത്ര മണിക്കൂറാണ്?'), ('V', 'V', 'അമ്മൂ, ബോട്ടിന്റെ സമയം, ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് എന്നിവ വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'ഓരോ ബോട്ടിനും റൂട്ടും എസി സമയവും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങിയ ശേഷം മാത്രം പ്ലാൻ ചെയ്യുക.')],
 'സമയ വിവരങ്ങൾ\nലിഖിതമായി വാങ്ങുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടുകളുടെ ക്രൂയിസിംഗ് സമയവും എസി പ്രവർത്തിക്കുന്ന സമയവും വ്യത്യസ്തമാണ്. ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങൾ മുൻകൂട്ടി ഉറപ്പാക്കുക. വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങാറുണ്ടോ?',
 cap_en='Cruising hours and AC timings are not fixed across all boats. Check-in and check-out times vary by day and boat. Do you get your schedule in writing?',
 cap_mg='Cruising timing ellavarkkum onnano? Details munkootti WhatsApp-il vaanguka.')

duo('grd038', 'big_gang', 'B', 'jetty', 'ഗ്രൂപ്പ് യാത്രയിൽ\nഭക്ഷണം എങ്ങനെയാണ്?', [('A', 'wide', 'അജ്മലേ, വലിയ ഗ്രൂപ്പാണ്, എല്ലാവർക്കും ഒരുപോലത്തെ ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, മെനുവും ഭക്ഷണ സമയവും ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'പ്രത്യേക ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ നേരത്തെ അറിയിക്കണം.'), ('V', 'wide', 'മെനു വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക.')],
 'ഭക്ഷണ വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['group'][0], theme='new',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ ഭക്ഷണ മെനുവും സമയവും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുന്നത് നന്നായിരിക്കും. വെജിറ്റേറിയൻ അല്ലെങ്കിൽ മറ്റ് മാറ്റങ്ങൾ ഉണ്ടെങ്കിൽ നേരത്തെ അറിയിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Food menus and timings vary between houseboats. Always communicate special food preferences to the operator in advance. What is your favourite houseboat meal?',
 cap_mg='Group trip-il food menu ethaanu? Booking samayathu thanne chodichu urappaakku.')
