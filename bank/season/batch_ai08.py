# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd035', 'winter_visitor', 'A', 'jetty', 'തിരക്കുളള സീസണിൽ സമയം തെറ്റാറുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ജെട്ടിയിൽ എത്തുമ്പോൾ തിരക്ക് കാരണം ബുദ്ധിമുട്ടാകാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, എന്തുകൊണ്ടാണ് അങ്ങനെ സംഭവിക്കുന്നത്?'), ('A', 'A', 'ചെക്ക് ഇൻ സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം ഉറപ്പാക്കുക.')],
 'തിരക്കേറിയ സീസൺ\nശ്രദ്ധയോടെ തുടരൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='സീസൺ സമയത്ത് ബോട്ട് യാത്രയ്ക്ക് പോകുമ്പോൾ സമയക്രമം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് എപ്പോഴും നല്ലതാണ്. സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Always get check-in timings and details in writing on WhatsApp during peak seasons. Comment SEASON to know more.',
 cap_mg='Peak season time il timings whatsappil ezhuthi vanguka. Aalu koodunna samayathu ithu romba important aanu. Season ennu comment cheyyu.')

duo('snd036', 'festival_seeker', 'B', 'canal', 'വള്ളംകളി ദിവസത്തെ റൂട്ട് അറിയാമോ?', [('A', 'wide', 'സുനിലേ, ആഘോഷ ദിവസങ്ങളിൽ റൂട്ട് മാറാറുണ്ടോ എന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'പ്രിയേ, എങ്ങനെയാണ് ഇത് കൃത്യമായി അറിയുക?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പുവരുത്തുക.'), ('V', 'wide', 'വ്യക്തത വരുത്തി യാത്ര ചെയ്യുക.')],
 'ആഘോഷ ദിനങ്ങൾ\nവ്യക്തതയോടെ കാണാം', topics.CTAS['season'][0], theme='new',
 cap_ml='വള്ളംകളി ദിവസങ്ങളിൽ റൂട്ടിൽ മാറ്റങ്ങൾ വരാൻ സാധ്യതയുണ്ട്. അതിനാൽ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Route changes can happen on boat race days. Always confirm details in advance. Comment SEASON to know more.',
 cap_mg='Vallamkali daysil route maran sadhyatha undu. Munputhane chodichu manassilakkuka. Season ennu comment cheyyu.')

duo('snt037', 'summer_holiday', 'A', 'homestay', '3 കാര്യം: സമ്മർ സീസൺ യാത്ര', [('A', 'wide', 'ജോമോനേ, സീസൺ സമയത്ത് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.'), ('V', 'V', 'ടീനേ, എന്തൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'റൂട്ടും എസി സമയവും എഴുതി വാങ്ങുക.'), ('V', 'wide', 'വിവരങ്ങൾ കൃത്യമായി ചോദിക്കുക.')],
 'സമ്മർ യാത്ര\nസന്തോഷകരമാക്കൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='അവധിക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട ചില പ്രധാന കാര്യങ്ങൾ. റൂട്ടും സമയവും എപ്പോഴും മുൻകൂട്ടി ചോദിക്കുക. സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Important things to keep in mind while planning a holiday season trip. Always get details in writing. Comment SEASON to know more.',
 cap_mg='Holiday seasonil trip plan cheyyumbol arinjirikkanulla karyangal. Routeum timingsum ezhuthi vanguka. Season ennu comment cheyyu.')

duo('snd038', 'long_weekend', 'A', 'railway', 'ലോങ് വീക്കൻഡിൽ തിരക്ക് കൂടുമോ?', [('A', 'wide', 'ദിനേശേ, അവധി ദിവസങ്ങളിൽ ആളുകൾ ഏറെയെത്താറുണ്ട്.'), ('V', 'V', 'ഷീബേ, എങ്ങനെയാണ് തിരക്ക് ഒഴിവാക്കുന്നത്?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'ആസൂത്രണം യാത്ര എളുപ്പമാക്കും.')],
 'ലോങ് വീക്കൻഡ്\nനേരത്തെ അറിയാം', topics.CTAS['season'][0], theme='faq',
 cap_ml='ലോങ് വീക്കൻഡ് സമയത്ത് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ തിരക്ക് കൂടുതലായിരിക്കാം. അതിനാൽ മുൻകൂട്ടി തയാറെടുക്കുക. സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Long weekends usually see higher crowds. Plan ahead and confirm all details. Comment SEASON to know more.',
 cap_mg='Long weekend timeil crowd koodan sadhyatha undu. Munputhane ellam plan cheyyuka. Season ennu comment cheyyu.')

duo('snd040', 'festival_seeker', 'B', 'sunset', 'ഓണം സീസണിൽ യാത്ര പോകുന്നുണ്ടോ?', [('A', 'wide', 'ലിജോ, ഓണം അവധിക്ക് പോകുമ്പോൾ പല കാര്യങ്ങളും മാറാം.'), ('V', 'V', 'രശ്മീ, ആർക്കാണ് ഈ വിവരം ആവശ്യം വരിക?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'ഈ റീൽ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')],
 'ഓണം യാത്ര\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഓണം അവധിക്കാലത്ത് യാത്ര ചെയ്യാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ ആ കൂട്ടുകാരന് ഈ റീൽ ഇപ്പോൾ തന്നെ അയച്ചു കൊടുക്കൂ. സമയവും റൂട്ടും ചോദിക്കാൻ മറക്കരുത്.',
 cap_en="Send this reel right now to that friend who is planning an Onam season trip. Don't forget to check all details. Share this with your friend.",
 cap_mg='Onam seasonil trip plan cheyyunna ningalude aa friendinu ee reel ayachu kodukku. Details whatsappil chodichu vanguka.')

