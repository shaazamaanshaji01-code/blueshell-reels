# group: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd268', 'office_friends', 'B', 'office', 'ഹൗസ്ബോട്ടിൽ മ്യൂസിക് വെക്കാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, ഓഫീസ് ട്രിപ്പിൽ ബോട്ടിൽ പാട്ട് വെക്കാൻ അനുവാദമുണ്ടോ?'), ('V', 'V', 'നേഹേ, മ്യൂസിക് സിസ്റ്റം ഉപയോഗത്തിനും രാത്രിയിലെ സമയത്തിനും നിയന്ത്രണങ്ങൾ ഉണ്ട്.'), ('A', 'A', 'രാത്രി സമയത്ത് പാട്ട് വെക്കാൻ കഴിയില്ലേ?'), ('V', 'wide', 'രാത്രി ഒൻപത് മണിക്ക് ശേഷം ശബ്ദം കുറയ്ക്കണം എന്ന് നിയമമുണ്ട്.'), ('V', 'V', 'സ്പീക്കർ സൗകര്യവും സമയവും വാട്സ്ആപ്പിൽ ചോദിച്ചു വ്യക്തത വരുത്തുക.'), ('A', 'wide', 'ഓഫീസ് ഗ്രൂപ്പിൽ ഈ കാര്യം ഞാൻ പറയാം.')],
 'സംഗീത നിയന്ത്രണം\nമുൻകൂട്ടി മനസ്സിലാക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ മ്യൂസിക് റൂളുകൾ മുൻകൂട്ടി മനസ്സിലാക്കുക. രാത്രി സമയത്തെ നിയന്ത്രണങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിക്കാം. നിങ്ങൾക്ക് മ്യൂസിക് സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Know the music rules for your Alleppey houseboat trip. Ask about night volume restrictions on WhatsApp. Have questions about music onboard?',
 cap_mg='Alappuzha houseboat trip-il music rules munputhi chodhikkuka. Night restrictions WhatsApp-il urappakkuka. Ningalkku doubts undo?')

duo('grd270', 'big_gang', 'B', 'veranda', 'വലിയ ഗ്രൂപ്പിന് രണ്ട് ഹൗസ്ബോട്ട് വേണോ?', [('A', 'wide', 'ബാലാ, വലിയ സംഘത്തിന് ഒറ്റ ബോട്ട് മതിയോ അതോ രണ്ട് ബോട്ട് വേണോ?'), ('V', 'V', 'ശാന്തേ, ആളുകളുടെ എണ്ണവും ബെഡ്റൂം ആവശ്യവും അനുസരിച്ചാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'രണ്ട് ബോട്ട് ആണെങ്കിൽ ഒന്നിച്ച് സഞ്ചരിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'രണ്ട് ബോട്ടുകൾ ഒന്നിച്ച് റൂട്ട് പോകുന്ന കാര്യം ഉടമയോട് സംസാരിക്കണം.'), ('V', 'V', 'സമയവും ബോട്ട് സൗകര്യങ്ങളും വാട്സ്ആപ്പിൽ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഇത് ഞാൻ ബൂക്കിംഗിന് മുൻപ് വാട്സ്ആപ്പിൽ ചോദിക്കാം.')],
 'വലിയ സംഘത്തിന്\nകൃത്യമായ പ്ലാനിംഗ് പ്രധാനം', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ സംഘമായി അലപ്പുഴ ഹൗസ്ബോട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ഒന്നോ രണ്ടോ ബോട്ട് വേണമെന്ന് മുൻകൂട്ടി ഉറപ്പാക്കുക. വാട്സ്ആപ്പിൽ വിശദാംശങ്ങൾ ചോദിക്കാം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Decide whether to get one or two houseboats for your big group in Alleppey. Get all details confirmed via WhatsApp. Have questions?',
 cap_mg='Big group Alappuzha houseboat trip-nu 1 or 2 boats vendathenthu WhatsApp-il confirm cheyyoo. Doubts undo?')
