# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnt134', 'budget_couple', 'A', 'canal', 'സൂര്യസമയത്ത് ബോട്ട് എവിടെയായിരിക്കും?', [('A', 'wide', 'സുനിലേ, സൂര്യൻ മറയുന്ന സമയം ബോട്ട് എവിടെയായിരിക്കും?'), ('V', 'V', 'പ്രിയേ, എല്ലാ ദിവസവും കാഴ്ചകൾ ഒരേപോലെ ആകണമെന്നില്ല.'), ('A', 'A', 'റൂട്ട് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'നല്ല കാഴ്ചകൾ കാണാൻ സമയം ശ്രദ്ധിക്കുക.')],
 'സൂര്യാസ്തമയ സമയം\nമുൻകൂട്ടി ചോദിച്ചറിയുക.', topics.CTAS['honey'][0], theme='tip',
 cap_ml='സൂര്യൻ മറയുന്ന സമയത്ത് ബോട്ട് എവിടെയായിരിക്കും എന്ന് ചോദിച്ചറിയുക. കായലിലെ കാഴ്ചകൾ ആസ്വദിക്കാൻ റൂട്ട് പ്രധാനമാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Know where your boat will be during sunset. The route matters a lot to enjoy the best evening views. Share this with your friends.',
 cap_mg='Sunset samayathu boat evide aayirikkum ennu chodichariyyuka. Route romba mukhyamanu. Idhu friend-nu send cheyyuka.')

duo('hnd135', 'nri_couple', 'B', 'jetty', 'ഹണിമൂൺ ബോട്ട്-ൽ ഡെക്കറേഷൻ കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, സ്പെഷ്യൽ അലങ്കാരവും കേക്കും ബോട്ടിൽ കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ട് ഉടമകളും നൽകുന്ന സൗകര്യങ്ങൾ മാറും.'), ('A', 'A', 'ആരാണ് ഇതൊക്കെ ഒരുക്കുന്നതെന്ന് ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഉറപ്പ് വരുത്തുക.')],
 'ഡെക്കറേഷന്റെ കാര്യത്തിൽ\nവ്യക്തത വരുത്തുക.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷനും കേക്കും കിട്ടുമോ എന്ന് ചോദിക്കുക. ഇത് ഓരോ സ്ഥലത്തും വ്യത്യാസപ്പെടാം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Check if decoration and cake are arranged on the honeymoon boat. Get all details confirmed in advance. Send this to someone who needs it.',
 cap_mg='Honeymoon boat-il decoration/cake kittumo ennu chodikkuka. Idhu clear cheyyuka. Idhu friend-nu send cheyyuka.')

duo('hnd136', 'anniversary_couple', 'A', 'homestay', 'ബെഡ്റൂം ഫോട്ടോ പോലെ തന്നെയാണോ?', [('A', 'wide', 'ജോമോനേ, ചിത്രങ്ങളിൽ കാണുന്നതുപോലെ തന്നെയാണോ മുറി?'), ('V', 'V', 'ടീനേ, നേരത്തെ കണ്ട ഫോട്ടോയും യാഥാർത്ഥ്യവും വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'മുറിയുടെ പുതിയ വീഡിയോ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'ചിത്രങ്ങൾ കണ്ട് മാത്രം\nതീരുമാനമെടുക്കാതിരിക്കുക.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിലെ ബെഡ്റൂം ഫോട്ടോയിൽ കണ്ടതുപോലെ തന്നെയാണോ? പുതിയ വീഡിയോ വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Is the bedroom exactly like the photos? Always ask for a recent video on WhatsApp to be sure. Send this to your travel partner.',
 cap_mg='Bedroom photo pole thanne aano? Recent video whatsapp-il chodichariyyuka. Idhu partner-nu send cheyyuka.')
