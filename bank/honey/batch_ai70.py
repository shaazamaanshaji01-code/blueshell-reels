# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd329', 'newly_married', 'A', 'houseboat', 'ഹണിമൂൺ യാത്രയ്ക്ക് ഷെയറിങ് ബോട്ട്\nഒഴിവാക്കേണ്ടത് എന്തുകൊണ്ടാണ്?', [('A', 'wide', 'ബൈജൂ, ഹണിമൂൺ യാത്രയ്ക്ക് ആളെണ്ണം കുറഞ്ഞ ഷെയറിങ് ബോട്ട് എടുത്താൽ മതിയോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഹൗസ്ബോട്ടിൽ ഷെയറിങ് എടുക്കുമ്പോൾ നിങ്ങൾക്ക് ഒരു മുറി മാത്രമേ കിട്ടൂ.'), ('A', 'A', 'അതുകൊണ്ട് വേറെ എന്തെങ്കിലും ബുദ്ധിമുട്ട് ഉണ്ടോ?'), ('V', 'wide', 'ഭക്ഷണവും സിറ്റിംഗ് ഏരിയയും മറ്റു യാത്രക്കാർക്കൊപ്പം പങ്കിടേണ്ടി വരും.'), ('V', 'V', 'ഹണിമൂൺ യാത്രയിൽ കൂടുതൽ പ്രൈവസി ആഗ്രഹിക്കുന്നുണ്ടെങ്കിൽ പ്രൈവറ്റ് ബോട്ട് ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ പ്രൈവറ്റ് ബോട്ട് തന്നെ നോക്കാം.')],
 'പ്രൈവസി വേണമെങ്കിൽ\nപ്രൈവറ്റ് ബോട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രൈവസി ആഗ്രഹിക്കുന്നവർ ഇതറിയുക. ഷെയറിങ് ബോട്ടിൽ പ്രൈവസി കുറവായിരിക്കും. ഹണിമൂൺ യാത്രയ്ക്ക് ഇത് ശ്രദ്ധിക്കൂ.',
 cap_en='Planning a houseboat trip in Alleppey? Know why shared boats might not be ideal for honeymoons. Ask about private boat options for better privacy.',
 cap_mg='Alleppey houseboat yathrayil privacy agrahikkunnavar ithariyuka. Honeymoon yathraykku private boat chodikkanam. Ithu sradhikkumo?')

duo('hnd331', 'budget_couple', 'A', 'home', 'ബെഡ്റൂം ഫോട്ടോ പോലെ തന്നെയാണോ?\nബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കൂ', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ കിട്ടുന്ന മുറി ഫോട്ടോയിൽ കാണുന്നത് പോലെ തന്നെയായിരിക്കുമോ?'), ('V', 'V', 'സ്നേഹേ, പഴയ ഫോട്ടോകൾ കണ്ട് പറ്റിക്കപ്പെടാതിരിക്കാൻ പുതിയ വീഡിയോ ചോദിക്കണം.'), ('A', 'A', 'വീഡിയോ അയച്ചു തരുമോ എന്ന് ചോദിച്ചാൽ മതിയോ?'), ('V', 'wide', 'ബോട്ടിലെ ബെഡ്റൂമിന്റെയും ബാത്റൂമിന്റെയും റീസെന്റ് വീഡിയോ അയക്കാൻ പറയുക.'), ('V', 'V', 'ഫോട്ടോകൾ എഡിറ്റ് ചെയ്തതാകാൻ സാധ്യതയുണ്ട്, അതുകൊണ്ട് വീഡിയോ ആണ് വിശ്വസനീയം.'), ('A', 'wide', 'ശരിയാണ്, ഇപ്പോൾ തന്നെ വീഡിയോ അയക്കാൻ പറയാം.')],
 'ബുക്കിംഗിന് മുൻപ്\nപുതിയ വീഡിയോ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ബെഡ്റൂം നേരിട്ട് കാണാൻ പറ്റില്ലല്ലോ. അതുകൊണ്ട് മുറിയുടെയും ബാത്റൂമിന്റെയും പുതിയ വീഡിയോ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. ഫോട്ടോ മാത്രം വിശ്വസിക്കരുത്.',
 cap_en="Don't rely only on photos when booking a houseboat. Always ask for a recent video of the bedroom and bathroom to ensure quality. Get it on WhatsApp.",
 cap_mg='Houseboat book cheyyumbol bedroom photo mathram nokkaruthu. Puthiya video chodichu vangunnu ennu urappu varuthuka. Ithu sradhikkumo?')

duo('hnd333', 'newly_married', 'B', 'weddinghall', 'ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്നവർക്ക്\nഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ശരത്, കല്യാണം കഴിഞ്ഞു ആലപ്പുഴയ്ക്ക് പോകാൻ പ്ലാൻ ചെയ്യുന്നുണ്ട്, എന്ത് ശ്രദ്ധിക്കണം?'), ('V', 'V', 'കാവ്യേ, ഹൗസ്ബോട്ടിൽ എസി എപ്പോഴൊക്കെ പ്രവർത്തിക്കുമെന്ന് കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'മുറിയിൽ എപ്പോഴും എസി കിട്ടില്ലേ?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും ഓരോ എസി ടൈമിംഗ് ആണ്, അത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'V', 'രാത്രി മാത്രം എസി ഉള്ള ബോട്ടുകളും ഫുൾ ടൈം എസി ഉള്ള ബോട്ടുകളും ഉണ്ട്.'), ('A', 'wide', 'ഇത് ഞാൻ ശ്രദ്ധിച്ചിരുന്നില്ല, ഉടനെ ചോദിക്കാം.')],
 'ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്കായി ആലപ്പുഴ ഹൗസ്ബോട്ട് തിരഞ്ഞെടുക്കുന്നവർ എസി ടൈമിംഗ് പ്രത്യേകം ശ്രദ്ധിക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a honeymoon in an Alleppey houseboat? Make sure to clarify the AC timings with the operator. Send this to someone planning their trip.',
 cap_mg='Honeymoon yathra plan cheyyunnavar AC timing sradhikkuka. Ithu ningalude koottukaranu ayachu kodukkumo?')
