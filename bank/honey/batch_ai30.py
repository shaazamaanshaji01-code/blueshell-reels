# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd151', 'newly_married', 'A', 'weddinghall', 'ഹണിമൂണിന് ഷെയറിങ് ബോട്ട് വേണ്ടെന്ന്\nപറയുന്നത് എന്തുകൊണ്ടാണ്?', [('A', 'wide', 'ശരത്, ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത വേണമെന്ന് ആഗ്രഹമില്ലേ?'), ('V', 'V', 'കാവ്യേ, പിന്നെന്താ, അതിനു വേണ്ടിയാണ് പ്രൈവറ്റ് ബോട്ട് എടുക്കുന്നത്.'), ('A', 'A', 'ഷെയറിങ് ബോട്ടിൽ മറ്റ് കുടുംബങ്ങളും കാണും, അത് ബുദ്ധിമുട്ടാകില്ലേ?'), ('V', 'wide', 'അതുകൊണ്ട് രണ്ട് പേർക്ക് മാത്രമുള്ള ബോട്ട് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കൂ.')],
 'സ്വകാര്യതയ്ക്ക് വേണ്ടി\nപ്രൈവറ്റ് ബോട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്\u200cബോട്ട് യാത്രയിൽ സ്വകാര്യത ആഗ്രഹിക്കുന്നവർക്കായി ഒരു ടിപ്പ്. ഷെയറിങ് ബോട്ടും പ്രൈവറ്റ് ബോട്ടും തമ്മിലുള്ള വ്യത്യാസം ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങളുടെ യാത്ര മനോഹരമാക്കാൻ ഇത് സഹായിക്കും. ഹണിമൂൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='A tip for those who want privacy on their houseboat trip. Understand the difference between sharing and private boats. Ask on WhatsApp before booking. Comment HONEYMOON for details.',
 cap_mg='Houseboat yathrayil privacy agrahikkunnavarkkayi oru tip. Sharing boatum private boatum thammilulla vyathyasam chodichu manassilaakkoo. Honeymoon ennu comment cheyyoo.')

duo('hnd152', 'anniversary_couple', 'A', 'sunset', 'സൂര്യാസ്തമയ സമയത്ത് ബോട്ട്\nഎവിടെയായിരിക്കും? ഇത് അറിഞ്ഞിരിക്കണം', [('A', 'wide', 'ലിജോ, സൺസെറ്റ് കാണാൻ പറ്റിയ സ്ഥലത്ത് ബോട്ട് എത്തുമോ?'), ('V', 'V', 'രശ്മീ, അത് ഓരോ ബോട്ടും പോകുന്ന റൂട്ടിനെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'വൈകുന്നേരം എവിടെയായിരിക്കും ബോട്ട് നിർത്തുന്നത് എന്ന് മുൻകൂട്ടി ചോദിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ റൂട്ട് മാപ്പ് ചോദിച്ച് വാങ്ങുന്നത് നന്നായിരിക്കും.')],
 'സൺസെറ്റ് പോയിന്റ്\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹൗസ്\u200cബോട്ട് യാത്രയിൽ സൂര്യാസ്തമയം കാണാൻ എല്ലാവർക്കും ആഗ്രഹമുണ്ടാകും. ഓരോ ബോട്ടും നിർത്തുന്ന സ്ഥലം വ്യത്യസ്തമായിരിക്കും. ഇത് മുൻകൂട്ടി ചോദിക്കാൻ മറക്കരുത്. ഹണിമൂൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Everyone wants to see the sunset on a houseboat. The stopping points vary by boat. Don't forget to ask about the sunset spot beforehand. Comment HONEYMOON.",
 cap_mg='Houseboat yathrayil sunset kaanan ellavarkkum agrahamundaakum. Oro boatum nirthunna sthalam vyathyasam aayirikkum. Honeymoon ennu comment cheyyoo.')

duo('hnd154', 'budget_couple', 'B', 'jetty', 'ബെഡ്റൂം ഫോട്ടോയിൽ കാണുന്നത്\nപോലെ തന്നെയാണോ? ശ്രദ്ധിക്കുക', [('A', 'wide', 'അജ്മലേ, പഴയ ഫോട്ടോകൾ കണ്ട് റൂം ബുക്ക് ചെയ്താൽ പണി കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, അതൊരു വലിയ പ്രശ്നമാണ്, എപ്പോഴും പുതിയ വീഡിയോ ചോദിക്കണം.'), ('A', 'A', 'ബോട്ടിലെ ബെഡ്റൂമും ടോയ്\u200cലറ്റും കാണിക്കുന്ന ഒരു ലേറ്റസ്റ്റ് വീഡിയോ ചോദിക്കൂ.'), ('V', 'wide', 'ഇപ്പോഴത്തെ അവസ്ഥ കണ്ട് മാത്രം ബുക്കിംഗ് ഉറപ്പിക്കുക.')],
 'പുതിയ വീഡിയോ\nചോദിച്ചു വാങ്ങൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്\u200cബോട്ട് ബെഡ്റൂമുകൾ ഫോട്ടോയിൽ കാണുന്നത് പോലെ ആകണമെന്നില്ല. ഏറ്റവും പുതിയ വീഡിയോ അയച്ചു തരാൻ ആവശ്യപ്പെടുക. യാത്രയ്ക്ക് മുൻപ് ഇത് ഉറപ്പാക്കുക. ഹണിമൂൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Houseboat bedrooms might not look like the photos. Ask for a recent video of the room and toilet before booking your trip. Comment HONEYMOON for help.',
 cap_mg='Houseboat bedroomukal photoyil kaannunnathu pole aakanamennilla. Ettavum puthiya video ayachu tharaan aavashyappeduka. Honeymoon ennu comment cheyyoo.')

duo('hnd155', 'surprise_planner', 'B', 'office', 'ഫാമിലി ബോട്ട് ഹണിമൂണിന്\nഎടുത്താൽ പ്രശ്നമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കൂടുതൽ ബെഡ്റൂമുള്ള ബോട്ടിൽ രണ്ട് പേർക്ക് മാത്രമായി പോകാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പറ്റും, പക്ഷെ ആ റൂമുകൾ മാത്രം ലോക്ക് ചെയ്ത് തരാൻ പറയണം.'), ('A', 'A', 'ബാക്കി റൂമുകളിൽ വേറെ ആളുകൾ ഇല്ലെന്ന് വാട്സാപ്പിൽ ഉറപ്പ് വരുത്തുക.'), ('V', 'wide', 'ഇക്കാര്യം ഗൾഫിലുള്ള നിന്റെ അനിയന് ഒന്ന് അയച്ചു കൊടുത്തേക്കണേ.')],
 'ഗൾഫിലുള്ള അനിയന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്ക് വലിയ ബോട്ടുകൾ തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. പ്രൈവസി ഉറപ്പാക്കാൻ ഈ ടിപ്പ് ശ്രദ്ധിക്കൂ. ഈ വീഡിയോ നിന്റെ അനിയന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to note when choosing large boats for a honeymoon. Follow this tip to ensure privacy. Send this video to your brother in the Gulf.',
 cap_mg='Honeymoon yathraykku valiya boatukal thirannidukkumbol shradhikkenda kaaryangal. Ee video ninte aniyan ayachu kodukkoo.')
