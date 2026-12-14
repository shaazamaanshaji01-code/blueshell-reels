# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd226', 'big_gang', 'B', 'jetty', 'ഗ്രൂപ്പിൽ എത്ര പേർ ഒരു ബോട്ടിൽ\nകയറാൻ സാധിക്കും?', [('A', 'wide', 'അജ്മലേ, വലിയ സംഘമായി വരുമ്പോൾ എത്ര പേർക്ക് ഒന്നിച്ച് കയറാം?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിന്റെയും ശേഷി വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'ആളുകളുടെ എണ്ണത്തിനനുസരിച്ച് രണ്ട് ബോട്ട് വേണമോ എന്ന് ചോദിച്ചറിയുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി കൺഫോം ചെയ്യുക.')],
 'ആളെണ്ണം കൃത്യമായി പറയുക\nബോട്ട് കൺഫോം ചെയ്യുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാൻ പറ്റും എന്ന സംശയം സ്വാഭാവികമാണ്. ബോട്ടിന്റെ ശേഷി മാറുന്നതുകൊണ്ട് ആളെണ്ണം മുൻകൂട്ടി പറയണം. രണ്ട് ബോട്ട് ആവശ്യമാണോ എന്ന് ചോദിച്ച് മനസ്സിലാക്കുക. കൂട്ടുകാർക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Going with a large group? Guest capacity differs from one houseboat to another. Always check how many people one boat can take and if you need an extra boat. Send this to your gang.',
 cap_mg='Valiya sanghamayi houseboat-il pokumbol oru boat-il ethra perkku kayaran pattum? Capacity vary cheyyum. Randu boat veno ennariyuthu clear cheyyuka. Send this to your trip group.')

duo('grd227', 'office_friends', 'B', 'office', 'യാത്രയ്ക്കിടയിൽ ആളെണ്ണം മാറിയാൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, ട്രിപ്പ് പ്ലാൻ ചെയ്ത ശേഷം ആളുകൾ കൂടുകയോ കുറയുകയോ ചെയ്യാറുണ്ട്.'), ('V', 'V', 'നേഹേ, ഇങ്ങനെ സംഭവിച്ചാൽ ബോട്ട് മാറാൻ പറ്റുമോ?'), ('A', 'A', 'ആളെണ്ണം മാറിയാൽ ചെയ്യേണ്ട കാര്യങ്ങൾ ബുക്കിംഗിന് മുൻപ് ചോദിക്കുക.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'മാറ്റങ്ങൾ മുൻകൂട്ടി പറയുക\nസുരക്ഷിതമായി യാത്ര ചെയ്യുക', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ പെട്ടെന്ന് ആളെണ്ണം മാറിയേക്കാം. അത്തരം സാഹചര്യങ്ങളിൽ എന്താണ് ചെയ്യേണ്ടത് എന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുന്നത് നല്ലതാണ്. ഈ ചെറിയ കാര്യം ശ്രദ്ധിച്ചാൽ വലിയ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം. ഈ റീൽ നിങ്ങളുടെ കൂടെ വരുന്ന സഹപ്രവർത്തകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Group size changed after planning the trip? Know what happens if your headcount increases or decreases. Always ask these policies beforehand and get it in writing. Share this with your office group.',
 cap_mg='Trip plan cheytha sesham aalennam mariyal enthu cheyyum? Policy boat-inanusarichu marum. Booking-nu munpu chodhichariyuka. Share this with your office friends.')

duo('grd228', 'college_friends', 'A', 'canal', 'പത്ത് പേർക്ക് ഒരേ ബോട്ടിൽ\nയാത്ര ചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'സുനിലേ, കോളജ് കൂട്ടുകാർ ഒന്നിച്ചു യാത്ര ചെയ്യാൻ ആഗ്രഹിക്കുമ്പോൾ ഇത് പ്രധാനമാണ്.'), ('V', 'V', 'പ്രിയേ, എല്ലാ ബോട്ടുകളിലും വലിയ ഗ്രൂപ്പുകളെ ഉൾക്കൊള്ളാൻ കഴിഞ്ഞെന്ന് വരില്ല.'), ('A', 'A', 'കിടപ്പറകളുടെ എണ്ണവും ആളുകളുടെ പരിധിയും ഓരോ ബോട്ടിനും മാറും.'), ('V', 'wide', 'ആദ്യം തന്നെ ആളെണ്ണം പറഞ്ഞ് ബോട്ടിന്റെ വിവരങ്ങൾ ചോദിക്കുക.')],
 'റൂമുകളുടെ എണ്ണം നോക്കുക\nകൃത്യമായി ചോദിച്ചറിയുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='കോളജ് കൂട്ടുകാർ എല്ലാവരും കൂടി ഒരു ഹൗസ്ബോട്ടിൽ പോകാൻ പ്ലാൻ ചെയ്യുമ്പോൾ റൂമുകളും ബെഡ്\u200cറൂം കൗണ്ടുമൊക്കെ പ്രധാനമാണ്. എല്ലാ ബോട്ടുകൾക്കും ഒരേ ശേഷി ആയിരിക്കില്ല. അതിനാൽ ആളെണ്ണം കൃത്യമായി പറഞ്ഞ് ബോട്ട് തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ കോളെജ് കൂട്ടുകാർക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Can ten friends travel in a single houseboat? Bedroom count and guest limits vary by boat. Always check before booking. Send this to your college gang.',
 cap_mg='10 perkku oru boat mathiyo? Bedroom count and guest limits boat-inanusarichu marum. Chodhichu manassilakkuka. Send this to your college friends.')

duo('grd229', 'bachelor_trip', 'A', 'hotellobby', 'രണ്ട് ബോട്ട് ആവശ്യമായി വന്നാൽ\nഎങ്ങനെ കോർഡിനേറ്റ് ചെയ്യണം?', [('A', 'wide', 'ജെയ്സൺ, വലിയൊരു സംഘം വരുമ്പോൾ ഒരേ ബോട്ടിൽ ഉൾക്കൊള്ളാൻ കഴിഞ്ഞെന്ന് വരില്ല.'), ('V', 'V', 'നീതൂ, അങ്ങനെയെങ്കിൽ രണ്ട് ബോട്ടുകൾ വേണ്ടി വന്നേക്കാം.'), ('A', 'A', 'ഇത്തരം സാഹചര്യങ്ങളിൽ എങ്ങനെ ക്രമീകരിക്കണം എന്ന് ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'രണ്ട് ബോട്ട് പ്ലാൻ ചെയ്യുക\nനേരത്തെ ചോദിച്ചറിയുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ ഗ്രൂപ്പായി വരുമ്പോൾ ഒരൊറ്റ ഹൗസ്ബോട്ടിൽ എല്ലാവർക്കും കയറാൻ കഴിഞ്ഞെന്നു വരില്ല. രണ്ട് ബോട്ട് വേണ്ടിവരുന്ന സാഹചര്യങ്ങളിൽ എങ്ങനെ കോർഡിനേറ്റ് ചെയ്യണം എന്ന് മുൻകൂട്ടി ചോദിച്ചറിയണം. ഈ വിവരം നിങ്ങളുടെ ട്രിപ്പ് ഗ്രൂപ്പിലേക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Need two boats for a large group? Coordination is key. Always ask how multiple boats are managed for big gatherings and get details on WhatsApp. Send this to your trip partner.',
 cap_mg='Randu boat vendi vannal engane coordinate cheyyum? Munpootu chodichariyuka. Send this to your trip group.')
