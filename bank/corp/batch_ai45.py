# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd190', 'client_hosting', 'B', 'veranda', 'ക്ലയന്റിനൊപ്പം യാത്ര പോകുമ്പോൾ\nഇൻവോയിസ് വേണോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങളുടെ കമ്പനി ക്ലയന്റ്സിനെ ആലപ്പുഴയിൽ കൊണ്ട് പോകുന്നുണ്ട്, ഇൻവോയിസ് കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, തീർച്ചയായും കിട്ടും, പക്ഷേ ബുക്കിംഗ് സമയത്ത് തന്നെ അത് പറയണം.'), ('A', 'A', 'അത് നിർബന്ധമാണോ? നേരിട്ട് ചെന്ന് ചോദിച്ചാൽ പോരേ?'), ('V', 'wide', 'ഓരോ ഓപ്പറേറ്ററുടെയും ബില്ലിംഗ് രീതികൾ വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'ജിഎസ്ടി വിവരങ്ങൾ മുൻകൂട്ടി നൽകിയാൽ യാത്രയ്ക്ക് ശേഷം ബുദ്ധിമുട്ട് ഒഴിവാക്കാം.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ ആ വിവരം കൈമാറാം.')],
 'ബില്ലിംഗ് കാര്യങ്ങൾ\nനേരത്തെ പറയൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ക്ലയന്റ്സിനെ ആലപ്പുഴയിൽ കൊണ്ട് പോകുമ്പോൾ ഇൻവോയിസ് ആവശ്യമുണ്ടോ? ജിഎസ്ടി വിവരങ്ങൾ ബുക്കിംഗ് സമയത്ത് തന്നെ അറിയിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Hosting clients on a houseboat? Ensure you request an invoice at the time of booking. Share your GST details early for a smooth trip. Comment CORPORATE for info.',
 cap_mg='Client trip plan cheyyുമ്പോൾ invoice veno? Booking samayathu thanne GST details nalkuka. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

duo('cpd191', 'offsite_day', 'B', 'jetty', 'ബോർഡിംഗ് പോയിന്റ് എവിടെയാണ്?\nനേരത്തെ ചോദിക്കണം', [('A', 'wide', 'അജ്മലേ, ടീം മൊത്തം ആലപ്പുഴയിൽ എത്തി, ബോട്ട് എവിടെയാണെന്ന് അറിയില്ലല്ലോ!'), ('V', 'V', 'ഫാത്തിമാ, ബോർഡിംഗ് പോയിന്റ് ഓരോ ബോട്ടിനും ഓരോ സ്ഥലത്തായിരിക്കും.'), ('A', 'A', 'ഫിക്സഡ് ആയ ഒരു സ്ഥലം ഇല്ലേ?'), ('V', 'wide', 'ഇല്ല, പല ബോട്ടുകളും പല ജെട്ടികളിൽ നിന്നാണ് സ്റ്റാർട്ട് ചെയ്യുന്നത്.'), ('V', 'V', 'കൃത്യമായ ലൊക്കേഷൻ മാപ്പ് വാട്സാപ്പിൽ അയക്കാൻ പറയുന്നതാണ് ബുദ്ധി.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാവരെയും ഒരേ സ്ഥലത്ത് എത്തിക്കാൻ അത് സഹായിക്കും.')],
 'ലൊക്കേഷൻ മാപ്പ്\nമുൻകൂട്ടി വാങ്ങൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഹൗസ് ബോട്ട് യാത്ര തുടങ്ങുന്ന സ്ഥലം കൃത്യമായി മനസ്സിലാക്കൂ. ഓരോ ബോട്ടിനും വ്യത്യസ്ത ബോർഡിംഗ് പോയിന്റുകൾ ഉണ്ടാകാം. കൂടുതൽ വിവരങ്ങൾക്ക് കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't get lost looking for your houseboat. Every boat has a different boarding point in Alleppey. Ask for the location map in advance. Comment CORPORATE for details.",
 cap_mg='Boarding point evideyanennu munpe chodikkuka. Oro bottinum vyathyastha sthalangal aayirikkum. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

duo('cpd192', 'startup_team', 'A', 'houseboat', 'ടീം യാത്രയിൽ ഒരാൾ മാത്രം\nവിവരങ്ങൾ ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, ഞങ്ങളുടെ സ്റ്റാർട്ടപ്പ് ടീം ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നു, പലരും പലതാണ് ചോദിക്കുന്നത്.'), ('V', 'V', 'ലക്ഷ്മീ, ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരാളെ മാത്രം കോൺടാക്റ്റ് പേഴ്സൺ ആക്കുക.'), ('A', 'A', 'അതെന്തിനാണ്? എല്ലാവർക്കും വിവരങ്ങൾ അറിയണ്ടേ?'), ('V', 'wide', 'ഭക്ഷണവും സമയവും ഒക്കെ ഒരാൾ വഴി കൈമാറുന്നതാണ് നല്ലത്.'), ('V', 'V', 'വാട്സാപ്പിൽ ഒരു ഗ്രൂപ്പ് ഉണ്ടാക്കി ലിസ്റ്റ് അയച്ചു കൊടുക്കാം.'), ('A', 'wide', 'എങ്കിൽ ഞങ്ങളുടെ ടീമിൽ നിന്ന് ഒരാളെ മാത്രം ഇതിനായി ചുമതലപ്പെടുത്താം.')],
 'സിംഗിൾ കോൺടാക്റ്റ്\nആശയക്കുഴപ്പം കുറയ്ക്കും', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം യാത്രകളിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരു സിംഗിൾ കോൺടാക്റ്റ് പേഴ്സണെ വെക്കുക. ഭക്ഷണവും സമയവും കൃത്യമായി പ്ലാൻ ചെയ്യാൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Avoid confusion during your startup team trip. Assign one person to communicate with the boat operator regarding food and timing. Comment CORPORATE to know more.',
 cap_mg='Team trip planningil confusion ozhivakkan orale mathram contact person aakkuka. Food detailsum samayavum mumbu thirumanikkuka. Comment CORPORATE.')
