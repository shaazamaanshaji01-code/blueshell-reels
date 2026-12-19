# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt287', 'veg_family', 'B', 'home', '3 കാര്യം: വെജ് ഫുഡ് അറിയാൻ', [('A', 'wide', 'അരുണേ, വെജിറ്റേറിയൻ ഫാമിലിക്കായി ഹൗസ്ബോട്ടിൽ ഫുഡ് എങ്ങനെ ക്രമീകരിക്കും?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം തന്നെ ബോട്ടിലെ മെനു ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'മറ്റെന്തൊക്കെ കാര്യങ്ങളാണ് നമ്മൾ ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'വെജ് മീൽസ് മാത്രം ആണോ എന്ന് വ്യക്തമായി ചോദിക്കുക.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ ഈ മൂന്ന് കാര്യങ്ങളും കൃത്യമായി പാലിക്കാം.')],
 'വെജ് ഫുഡ്\nഉറപ്പായി ചോദിക്കൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='വെജിറ്റേറിയൻ ഫാമിലിക്കായി ഹൗസ്ബോട്ടിൽ ഫുഡ് എങ്ങനെ ക്രമീകരിക്കും? മെനു മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഈ ടിപ്പ് ഉപകാരപ്രദമായ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='How to arrange veg food on a houseboat for a family? Ask for the menu in advance. Get everything in writing on WhatsApp. Send this tip to a friend.',
 cap_mg='Veg familykkayi houseboat-il food engane kramikarikkum? Menu munkooti chodhichu manassilakkuka. Ella karyangalum WhatsApp-il ezhuthi vanguka. Send this tip to your friend.')

