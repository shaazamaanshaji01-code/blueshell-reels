# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd320', 'bachelor_trip', 'A', 'jetty', 'ബാച്ചിലർ ഗ്രൂപ്പിന് ഹൗസ്ബോട്ട്\nകിട്ടുമോ എന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴയിൽ ബാച്ചിലർ ഗ്രൂപ്പിന് മാത്രമായി ഹൗസ്ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, തീർച്ചയായും കിട്ടും, പക്ഷെ ഓരോ ബോട്ടിനും അവരുടെതായ റൂൾസ് ഉണ്ട്.'), ('A', 'A', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എന്താണ് അവരോട് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'ബാച്ചിലർ ഗ്രൂപ്പിനെ അവർ അനുവദിക്കുമോ എന്ന് ആദ്യം തന്നെ ചോദിക്കണം.'), ('V', 'V', 'ചില ബോട്ടുകളിൽ ഫാമിലിക്ക് മാത്രമായിരിക്കും പ്രവേശനം ഉണ്ടാവുക.'), ('A', 'wide', 'അത് ശരിയാണല്ലോ, വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഉറപ്പിക്കാം.')],
 'ബുക്കിംഗിന് മുൻപ്\nഗ്രൂപ്പ് ടൈപ്പ് പറയൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ബാച്ചിലർ ഗ്രൂപ്പിന് പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് ശ്രദ്ധിക്കൂ. ഓരോ ബോട്ടിനും വ്യത്യസ്ത നിയമങ്ങളാണ്. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Planning a bachelor trip on an Alleppey houseboat? Check the specific rules for each boat before booking. Ask if they allow bachelor groups.',
 cap_mg='Bachelor group-inu houseboat kittumo? Booking-nu munpu ee karyangal chodikku. Kooduthal ariyan message cheyyu.')

duo('grd323', 'girls_trip', 'B', 'balcony', 'ഈ വീഡിയോ ആ\nഗ്രൂപ്പ് അഡ്മിന് അയക്കൂ', [('A', 'wide', 'വിവേക്, ഗേൾസ് ട്രിപ്പിന് പോകുമ്പോൾ ബെഡ്റൂം എണ്ണം എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'V', 'അമ്മൂ, ഗ്രൂപ്പിലുള്ളവരുടെ എണ്ണം അനുസരിച്ച് ബെഡ്റൂമുകൾ ചോദിക്കണം.'), ('A', 'A', 'എല്ലാവർക്കും കൂടി ഒരു റൂം മതിയോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും ബെഡ്റൂം കപ്പാസിറ്റി വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('V', 'V', 'എത്ര പേർക്ക് ഒരു റൂമിൽ കിടക്കാം എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'ഇത് പ്ലാൻ ചെയ്യുന്ന അഡ്മിനോട് ഇപ്പോൾ തന്നെ പറയാം.')],
 'യാത്ര പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഗേൾസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ബെഡ്റൂം സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കണം. ഈ വീഡിയോ നിങ്ങളുടെ ഗ്രൂപ്പ് അഡ്മിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Planning a girls' trip to Alleppey? Ask about the bedroom capacity before booking. Send this to your group admin.",
 cap_mg='Girls trip plan cheyyunundo? Bedroom count chodikkanam. Ee video group admin-u ayakkuka.')

duo('grd324', 'big_gang', 'B', 'railway', 'രണ്ട് ബോട്ട് വേണോ?\nഇങ്ങനെ തീരുമാനിക്കാം', [('A', 'wide', 'ദിനേശേ, ഞങ്ങളുടെ ഗ്രൂപ്പിൽ മുപ്പത് പേരുണ്ട്, എല്ലാവർക്കും ഒരു ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'ഷീബേ, വലിയ ബോട്ടുകൾ ഉണ്ടെങ്കിലും അത് നേരത്തെ ചോദിച്ച് ഉറപ്പാക്കണം.'), ('A', 'A', 'രണ്ട് ബോട്ടുകൾ എടുക്കുന്നതാണോ നല്ലത്?'), ('V', 'wide', 'ഒന്നിച്ചുള്ള യാത്രയാണെങ്കിൽ വലിയ ബോട്ട് ഉണ്ടോ എന്ന് ആദ്യം നോക്കാം.'), ('V', 'V', 'ലഭ്യമല്ലെങ്കിൽ മാത്രം രണ്ട് ബോട്ടുകളെ കുറിച്ച് ചിന്തിക്കാം.'), ('A', 'wide', 'എന്നാൽ അവൈലബിലിറ്റി ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'വലിയ ഗ്രൂപ്പിന്\nനേരത്തെ പ്ലാൻ', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പായി വരുമ്പോൾ ഒരു ബോട്ട് മതിയോ അതോ രണ്ട് വേണോ? ഹൗസ്ബോട്ട് പ്ലാനിംഗിലെ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. സംശയമുണ്ടോ?',
 cap_en='One large houseboat or two smaller ones for a big group? Check the availability and capacity first. Ask us for tips.',
 cap_mg='Randu boat veno? Big group planning-il ithu sredhikkoo. Kooduthal ariyan message cheyyu.')
