# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('plt211', 'nri_family', 'B', 'balcony', '3 കാര്യം: ബോട്ടിന് മുൻപേ\nഎന്തൊക്കെ പാക്ക് ചെയ്യണം?', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് പോകുമ്പോൾ ബാഗിൽ നിർബന്ധമായും വേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'അമ്മൂ, ഒന്നാമതായി എല്ലാവരുടെയും ഒറിജിനൽ ഐഡി കാർഡ് മറക്കാതെ എടുക്കണം.'), ('A', 'A', 'ഐഡി കാർഡ് മാത്രം മതിയോ? വേറെ എന്തെങ്കിലും പ്രത്യേകമായി വേണോ?'), ('V', 'wide', 'കൊതുകു തിരിക്കാനുള്ള മരുന്നും സൺസ്ക്രീനും കയ്യിൽ കരുതുന്നത് നല്ലതാണ്.'), ('V', 'V', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർക്ക് ആവശ്യമായ മരുന്നുകളും ലഘുഭക്ഷണവും കരുതുക.'), ('A', 'wide', 'ശരിയാണ്, കായലിൽ കൊതുക് ശല്യം ഉണ്ടാകാൻ സാധ്യതയുണ്ടല്ലോ, ഇതൊക്കെ കരുതാമ.')],
 'ഐഡി കാർഡും മരുന്നുകളും\nമറക്കാതെ കരുതുക', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപ് പാക്ക് ചെയ്യേണ്ട പ്രധാന കാര്യങ്ങൾ. ഐഡി കാർഡ്, കൊതുകു മരുന്ന്, സൺസ്ക്രീൻ എന്നിവ കരുതാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Things to pack before your Alleppey houseboat trip. Don't forget ID cards, mosquito repellent, and sunscreen. Comment PLAN for more tips.",
 cap_mg='Houseboat yathraykku munpu ID card, repellent, sunscreen enniva pack cheyyan marakkallu. Kooduthal ariyan Plan ennu comment cheyyoo.')

duo('pld214', 'multi_day_kerala', 'A', 'sunset', 'റൂട്ട് നേരത്തെ ചോദിക്കണോ?\nഇതറിയാതെ ബുക്ക് ചെയ്യരുത്', [('A', 'wide', 'ലിജോ, എല്ലാ ഹൗസ്ബോട്ടുകളും ഒരേ റൂട്ടിലൂടെയാണോ പോകുന്നത്?'), ('V', 'V', 'രശ്മീ, അല്ല, ഓരോ ബോട്ടിനും അവരുടേതായ റൂട്ടുകൾ ഉണ്ടായിരിക്കും.'), ('A', 'A', 'അപ്പോൾ നമ്മൾ കാണാൻ ആഗ്രഹിക്കുന്ന സ്ഥലം അതിൽ ഉണ്ടാവുമോ?'), ('V', 'wide', 'പോകുന്ന റൂട്ട് ഏതൊക്കെയാണെന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'ചിലപ്പോൾ കാലാവസ്ഥ അനുസരിച്ചും റൂട്ടിൽ മാറ്റങ്ങൾ വന്നേക്കാം.'), ('A', 'wide', 'റൂട്ട് നേരത്തെ അറിഞ്ഞാൽ നമുക്ക് പ്ലാൻ ചെയ്യാൻ എളുപ്പമായിരിക്കും.')],
 'റൂട്ട് ഏതാണെന്ന് വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ റൂട്ട് വളരെ പ്രധാനമാണ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് റൂട്ട് ഏതൊക്കെയാണെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Routes vary for different houseboats in Alleppey. Always confirm the travel route in writing before booking. Comment PLAN for details.',
 cap_mg='Houseboat-inte route oro boat-inum vyathyasamaayirikkum. Booking-nu munpu route chodhichu manassilaakkuka. Plan ennu comment cheyyoo.')

