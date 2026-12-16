# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd285', 'bachelor_trip', 'A', 'jetty', 'ബാച്ചിലർ ഗ്രൂപ്പിന് ഹൗസ്ബോട്ട്\nകിട്ടുമോ? ആദ്യം ചോദിക്കേണ്ടത്', [('A', 'wide', 'അജ്മലേ, ബാച്ചിലർ ട്രിപ്പിന് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് കിട്ടാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'ഫാത്തിമാ, അങ്ങനെയല്ല, പക്ഷേ ഓരോ ബോട്ടിലും ഓരോ നിയമങ്ങളാണ് ഉള്ളത്.'), ('A', 'A', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് എന്താണ് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'ബാച്ചിലർ ഗ്രൂപ്പിനെ അവർ സ്വീകരിക്കുമോ എന്ന് കൃത്യമായി വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ചില ബോട്ടുകളിൽ കുടുംബങ്ങൾക്കും മറ്റുള്ളവർക്കും മാത്രമാണ് പ്രവേശനം.'), ('A', 'wide', 'ശരിയാണ്, കൺഫർമേഷൻ എഴുതി വാങ്ങുന്നത് തന്നെ നല്ലത്.')],
 'ഗ്രൂപ്പ് നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ ബാച്ചിലർ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ട് ഹൗസ് നിയമങ്ങൾ ശ്രദ്ധിക്കണം. ഓരോ ബോട്ടിലും വ്യത്യസ്ത പോളിസികളാണ്. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിച്ചു മനസ്സിലാക്കുന്നത് എങ്ങനെ?',
 cap_en='Planning a bachelor trip in Alleppey? Houseboat rules vary from boat to boat. Do you know what to ask before booking?',
 cap_mg='Alleppey bachelor trip plan cheyyunundo? Boat house rules mumbukooti chodichu manassilaakkoo. Ningal ithu sredhikkaaro?')

duo('grd288', 'big_gang', 'B', 'homestay', 'രണ്ട് ബോട്ട് വേണോ?\nകൺഫ്യൂഷൻ തീർക്കാം', [('A', 'wide', 'ജോമോനേ, ഞങ്ങളുടെ ഗ്രൂപ്പ് വലുതാണ്, രണ്ട് ബോട്ട് എടുക്കുന്നതാണോ നല്ലത്?'), ('V', 'V', 'ടീനേ, അത് നിങ്ങളുടെ ഗ്രൂപ്പിന്റെ എണ്ണവും ബോട്ടിന്റെ കപ്പാസിറ്റിയും നോക്കി തീരുമാനിക്കണം.'), ('A', 'A', 'രണ്ട് ബോട്ട് എടുത്താൽ ഒരേപോലെ പോകാൻ പറ്റുമോ?'), ('V', 'wide', 'രണ്ട് ബോട്ടുകളും ഒരേ റൂട്ടിൽ പോകുമോ എന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'V', 'ഭക്ഷണവും സൗകര്യങ്ങളും ഒരേപോലെ കിട്ടുമെന്ന് വാട്സാപ്പിൽ കൺഫേം ചെയ്യണം.'), ('A', 'wide', 'എങ്കിൽ രണ്ട് ബോട്ട് വേണോ എന്ന് ഇപ്പോൾ തീരുമാനിക്കാം.')],
 'വലിയ ഗ്രൂപ്പുകൾക്ക്\nബോട്ടുകൾ പ്ലാൻ ചെയ്യാം', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് ഒരു ബോട്ട് മതിയോ അതോ രണ്ട് വേണോ? ഹൗസ്ബോട്ട് യാത്രയിലെ ഈ കൺഫ്യൂഷൻ മാറ്റാൻ ഈ കാര്യങ്ങൾ ചോദിക്കൂ.',
 cap_en='Should a large group take one houseboat or two? Ask these questions to clear your confusion. Is your group large?',
 cap_mg='Valiya groupinu oru bot mathiyo? Houseboat yathrayile ee sandeham maattan ithu sredhikkoo. Ningalude group ethra valuthanu?')

