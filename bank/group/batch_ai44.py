# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd220', 'bachelor_trip', 'A', 'balcony', 'ഫ്രണ്ട്സിനൊപ്പം ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ', [('A', 'wide', 'വിവേക്, സുഹൃത്തുക്കളുമൊത്ത് ഒരു ആലപ്പുഴ യാത്രയാണോ.'), ('V', 'V', 'അമ്മൂ, ആളുകൾക്ക് അനുയോജ്യമായ ബോട്ട് കണ്ടെത്തണം.'), ('A', 'A', 'വ്യത്യസ്ത ബോട്ടുകളുടെ സൗകര്യങ്ങൾ ചോദിച്ചറിയൂ.'), ('V', 'wide', 'ശരിയായ തീരുമാനം യാത്ര അടിപൊളിയാക്കും.')],
 'തീരുമാനമെടുക്കൂ\nആനന്ദമായി യാത്ര ചെയ്യൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='സുഹൃത്തുക്കളുമൊത്തുള്ള ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വേണ്ട പ്രധാന വിവരങ്ങൾ. ഓരോ ബോട്ടിന്റെയും പ്രത്യേകതകൾ മനസിലാക്കി പ്ലാൻ ചെയ്യുക. യാത്ര ഇഷ്ടപ്പെടുന്ന കൂട്ടുകാർക്ക് അയക്കൂ.',
 cap_en="Important details for an Alleppey houseboat trip with friends. Plan by understanding each boat's features. Send to travel-loving friends.",
 cap_mg='Suhrukkalumothulla Alappuzha housebot yathraykku venda pradhaana vivarangal. Ovvoru botinteyum prathyekathakal manassilakki plan cheyyuka.')

duo('grd221', 'big_gang', 'A', 'houseboat', 'വലിയ സംഘത്തിന് ബോട്ട് എങ്ങനെ?', [('A', 'wide', 'ബൈജൂ, വലിയൊരു കൂട്ടം ആളുകൾ വരുമ്പോൾ കൺഫ്യൂഷൻ ഉണ്ടാകാം.'), ('V', 'V', 'ലക്ഷ്മീ, എത്ര പേർക്ക് ഒരു ബോട്ട് എന്നത് പ്രധാനമാണ്.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എഴുതി വാങ്ങി ഉറപ്പുവരുത്തുന്നത് നല്ലതാണ്.')],
 'ചോദിച്ചറിയൂ\nഉറപ്പുവരുത്തൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ സംഘമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ടത്. നിങ്ങളുടെ കൂട്ടുകാരിൽ ആർക്കാണ് ഈ വിവരങ്ങൾ ഏറ്റവും ആവശ്യമുള്ളത്? അവൾക്ക് ഈ വീഡിയോ അയക്കൂ.',
 cap_en='Things to know when traveling as a large group in a houseboat. Who among your friends needs this info the most? Send this video to her.',
 cap_mg='Valiya sangamayi houseboat yatra cheyyumbol arinjirikkendathu. Ningalude kuttukaaril aarukkana ee vivarangal etraum avashyamullathu? Avalkku ee video ayakku.')

