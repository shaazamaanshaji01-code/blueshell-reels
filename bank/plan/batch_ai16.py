# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld080', 'out_of_state', 'B', 'hotellobby', 'എസി സമയം ബോട്ട് അനുസരിച്ച് മാറും', [('A', 'wide', 'ജെയ്സൺ, ബോട്ടിൽ എസി രാത്രി മുഴുവൻ കിട്ടുമോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'നീതൂ, എല്ലാ ബോട്ടിലും എസി സമയം ഒരേപോലെയാണോ?'), ('A', 'A', 'എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങി വ്യക്തത വരുത്തൂ.')],
 'എസി സമയം ചോദിക്കൂ\nയാത്ര വ്യക്തമാക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടുകളിലെ എസി പ്രവർത്തന സമയം, ക്രൂയിസിംഗ് സമയം എന്നിവ ഒരോ ബോട്ടിലും വ്യത്യാസപ്പെട്ടിരിക്കും. കൃത്യമായ വിവരങ്ങൾ ബുക്കിംഗിന് മുൻപ് തന്നെ വാട്സ്ആപ്പിൽ വാങ്ങി വയ്ക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='AC hours, cruising timing, and check-in details vary by boat and season. Never assume standard times; always ask the operator to provide the rules in writing on WhatsApp. Do you double check your boat details?',
 cap_mg='AC samayam ellam boattilum onnalla. Check in samayavum AC samayavum clear aayi WhatsAppil vaanguka. Ningalude samseyangal comment cheyyu.')

duo('pld081', 'nri_family', 'A', 'home', 'ഗൾഫിൽ നിന്നും വരുന്നവർ ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, നാട്ടിൽ വരുമ്പോൾ പെട്ടെന്ന് ഒരു ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുകയാണോ?'), ('V', 'V', 'സ്നേഹേ, മുറികളുടെ എണ്ണവും ആൾക്കാരുടെ പരിധിയും എങ്ങനെ തിട്ടപ്പെടുത്തും?'), ('A', 'A', 'ഓരോ ബോട്ടിലെയും മുറികളുടെ എണ്ണവും ആളുകളുടെ എണ്ണവും മാറും.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിച്ച് വാട്സ്ആപ്പിൽ വിവരങ്ങൾ വാങ്ങി വെക്കുക.')],
 'പ്രവാസി സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='കുടുംബവുമായി വരുന്നവർ ഹൗസ്ബോട്ടിലെ ബെഡ്റൂം എണ്ണവും ആളുകളുടെ പരിധിയും മുൻകൂട്ടി ചോദിച്ചറിയണം. കൃത്യമായ വിവരങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങാം. ഈ വിവരങ്ങൾ നാട്ടിൽ വരാൻ പ്ലാൻ ചെയ്യുന്ന പ്രവാസി സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Family limits and bedroom counts vary from boat to boat. Check everything in writing before confirming your trip. Send this to a friend starting their travel plan!',
 cap_mg='Nattil varunna pravasi koottukarkanu ethu aavasyam. Bedroom counting aalkakarude limits ellam clear aayi WhatsAppil chodichu vaanguka. Ee video nattil varan nilkkunna pravasi suhruthinu ayachu kodukkoo.')

duo('plt082', 'multi_day_kerala', 'A', 'veranda', '3 കാര്യം: ബോട്ട് പ്ലാനിംഗിൽ അറിയാൻ', [('A', 'wide', 'ബാലാ, ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ചോദിക്കണം?'), ('V', 'V', 'ശാന്തേ, ഭക്ഷണ രീതിയും ക്രൂയിസിംഗ് സമയവും എങ്ങനെ ഉറപ്പാക്കും?'), ('A', 'A', 'ക്രൂയിസിംഗ് സമയം, റൂട്ട്, മെനു എന്നിവ ചോദിച്ച് മനസ്സിലാക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സ്ആപ്പിൽ സന്ദേശമായി വാങ്ങി സൂക്ഷിക്കുക.')],
 'ചോദിച്ചു മനസ്സിലാക്കൂ\nയാത്ര രസകരമാക്കൂ', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ക്രൂയിസിംഗ് സമയം, മെനു, ചെക്ക് ഇൻ സമയം എന്നിവ മാറാറുണ്ട്. ഇതെല്ലാം നേരിട്ട് ചോദിച്ച് വാട്സ്ആപ്പിൽ ഉറപ്പുവരുത്തുക. നിങ്ങളുടെ അടുത്ത ആലപ്പുഴ യാത്ര എന്നേക്കാണ്?',
 cap_en='Cruising hours, food menu, and check-in details are not fixed across all boats. Learn to ask questions and get details via WhatsApp. When are you visiting Alappuzha?',
 cap_mg='Cruising samayam, menu, check-in samayam ellam varied aaanu. Operatorodu chodichu WhatsAppil vaanguka. Ningalude adutha trip eppozhanu?')
