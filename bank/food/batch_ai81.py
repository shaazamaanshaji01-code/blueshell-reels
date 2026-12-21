# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd376', 'seafood_lover', 'B', 'houseboat', 'ഹൗസ്ബോട്ടിൽ എല്ലാ ദിവസവും\nകരിമീൻ കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ കരിമീൻ ഫ്രൈ എല്ലാ ദിവസവും എല്ലാവർക്കും കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഹൗസ്ബോട്ടിലെ മെനു ഓരോ ബോട്ടിലും ഓരോ ദിവസവും മാറിക്കൊണ്ടിരിക്കും.'), ('A', 'A', 'അപ്പോൾ കരിമീൻ വേണമെന്ന് നിർബന്ധമുള്ളവർ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ബുക്കിംഗിന് മുൻപ് തന്നെ കരിമീൻ മെനുവിൽ ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'സീസൺ അനുസരിച്ചും ലഭ്യത അനുസരിച്ചും മെനുവിൽ മാറ്റങ്ങൾ വരാം.'), ('A', 'wide', 'ശരിയാണ്, വാട്സാപ്പിൽ മെനു എഴുതി വാങ്ങുന്നത് തന്നെയാ നല്ലത്.')],
 'മെനു വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും. യാത്രക്ക് മുൻപ് മെനു ചോദിച്ചു മനസ്സിലാക്കൂ. ഈ വീഡിയോ ഒന്ന് കണ്ടു നോക്കൂ.',
 cap_en='Planning to have Karimeen on a houseboat? Menus vary by boat and day. Always ask for the menu before booking. Watch this for details.',
 cap_mg='Houseboat-il Karimeen kazhikkan aagrahundo? Menu oro boatilum vyathyasthamayirikkum. Booking-nu munpu menu chodhichu manassilaakku. Ee video onnu kandu nokku.')

duo('fdd380', 'seafood_lover', 'A', 'ferry', 'സീഫുഡ് പ്രേമിയായ സുഹൃത്തിന്\nഇതൊന്ന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ടോണീ, ബോട്ടിൽ ചെമ്മീനും ഞണ്ടും വേണമെന്ന് ഉണ്ടെങ്കിൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'മീരേ, സീഫുഡ് ഐറ്റംസ് മെനുവിൽ ഉണ്ടോ എന്ന് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും ഇത് കിട്ടാറില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'പ്രത്യേക ഡിഷ് വേണമെങ്കിൽ അത് നേരത്തെ വാട്സാപ്പിൽ പറഞ്ഞു ഉറപ്പിക്കുക.'), ('A', 'wide', 'എന്റെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കാം, അവൻ മീൻ പ്രേമിയാണ്.')],
 'സീഫുഡ് ഇഷ്ടമുള്ള\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ സീഫുഡ് പ്രേമിയായ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. ഹൗസ്ബോട്ടിലെ സ്പെഷ്യൽ വിഭവങ്ങളെ കുറിച്ച് അവർ അറിയട്ടെ. അയച്ചു കൊടുക്കില്ലേ?',
 cap_en='Send this to your seafood lover friend. Let them know about special dishes on houseboats. Send it to that person.',
 cap_mg='Ningalude seafood lover aaya suhruthinu ee video ayachu kodukku. Houseboat-ile special vibhavangale kurichu avar ariyatte. Ayachu kodukkille?')
