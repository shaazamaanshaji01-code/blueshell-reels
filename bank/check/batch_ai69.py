# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd312', 'avoid_surprises', 'B', 'houseboat', 'എസി രാത്രി മുഴുവൻ കിട്ടുമോ? ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ എസി മുഴുവൻ സമയം കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ചില ബോട്ടുകളിൽ രാത്രി മാത്രമാകും എസി പ്രവർത്തിക്കുന്നത്.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'ജനറേറ്റർ ഉപയോഗിക്കുന്നതിനാൽ സമയം നിശ്ചയിച്ചിട്ടുണ്ടാകും.'), ('V', 'V', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എസി സമയങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് വാട്സാപ്പിൽ എഴുതി വാങ്ങാം.')],
 'എസി സമയം ചോദിക്കുക\nഎഴുതി വാങ്ങുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ എസി സമയങ്ങളെക്കുറിച്ച് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് എപ്പോഴും സുരക്ഷിതമാണ്. നിങ്ങളുടെ യാത്രാ അനുഭവങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Planning an Alleppey houseboat trip? Always ask about AC timings and get it in writing before booking your boat house to avoid surprises.',
 cap_mg='Alappuzha houseboat trip-il AC timings-um mathrathil chodhichu manasilakkuka. Whatsapp-il ezhuthi vanguka.')

duo('ckd316', 'big_group_booking', 'B', 'veranda', 'ഷെയർഡ് ബോട്ട് ആണോ പ്രൈവറ്റ് ആണോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ വലിയൊരു സംഘമായാണ് പോകുന്നത്, ബോട്ട് മുഴുവൻ നമുക്ക് മാത്രമാണോ?'), ('V', 'V', 'ശാന്തേ, ഷെയർഡ് ബോട്ട് ആണോ പ്രൈവറ്റ് ആണോ എന്ന് ആദ്യം തന്നെ ചോദിക്കണം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ഉറപ്പുവരുത്തുക?'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് വാട്സാപ്പിൽ ഇത് വ്യക്തമായി ചോദിക്കുക.'), ('V', 'V', 'കൂടുതൽ ആളുകൾ ഉണ്ടെങ്കിൽ ബെഡ്\u200cറൂം വിവരങ്ങളും ചോദിച്ചറിയണം.'), ('A', 'wide', 'ഞാൻ ഇക്കാര്യം ഉടൻ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'പ്രൈവറ്റ് ബോട്ട് ഉറപ്പാക്കുക\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് സുഹൃത്തുക്കളോടൊപ്പം പോകുമ്പോൾ ബോട്ട് മുഴുവനായി ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക.',
 cap_en='Always confirm in writing whether the whole houseboat is exclusively for your group before booking in Alleppey.',
 cap_mg='Alleppey houseboat group booking cheyyumbol boat full aano ennariyanam.')
