# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd296', 'newly_married', 'A', 'houseboat', 'ബോട്ടിൽ കേക്ക് ഓർഡർ ചെയ്യാമോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ കേക്ക് വേണം. ആരാണ് ഒരുക്കുന്നത്?'), ('V', 'V', 'ലക്ഷ്മീ, ഓപറേറ്ററോട് ചോദിക്കണം. എല്ലാ ബോട്ടിലും ഇത് ഉണ്ടെന്നില്ല.'), ('A', 'A', 'അപ്പോൾ എന്ത് ചെയ്യും? ഫോണിൽ പറഞ്ഞാൽ മതിയാണോ?'), ('V', 'wide', 'വൃത്താകൃതിയിലുള്ള കേക്ക് വേണോ, വിഷ്ബോർഡ് വേണോ എന്ന് നേരത്തെ ചോദിക്കൂ.'), ('V', 'V', 'വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങിയാൽ പിന്നെ പ്രശ്നമില്ല. വായ്മിനേക്കാൾ എഴുതിയത് നല്ലത്.'), ('A', 'wide', 'അപ്പോൾ ഞാൻ ഇന്ന് തന്നെ വാട്ട്സാപ്പിൽ ചോദിക്കാം.')],
 'കേക്ക് വേണോ? \nഎഴുതി വാങ്ങൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ കേക്ക് വേണോ? ഓപറേറ്ററോട് നേരത്തെ ചോദിക്കുക. വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങിയാൽ സുരക്ഷിതം. നിങ്ങളുടെ പ്ലാനിംഗ് എങ്ങനെയാണ്?',
 cap_en='Want a cake on your Alleppey houseboat? Ask the operator early. Getting it in writing on WhatsApp is safer. How is your planning going?',
 cap_mg='Alappuzha houseboat-il cake vendoro? Operator-od neerathe chodikkanu. WhatsApp-il ezhuthi varngiyala surakshitham. Ninge planning engane?')

duo('hnd302', 'surprise_planner', 'B', 'hotellobby', 'സർപ്രൈസ് കേക്ക് വേണം. ആരാണ്?', [('A', 'wide', 'ജെയ്സൺ, സർപ്രൈസ് കേക്ക് വേണം. ആരാണ് ഒരുക്കുന്നത്?'), ('V', 'V', 'നീതൂ, ബോട്ട് ഓപറേറ്ററോട് ചോദിക്കുക. അവർ ഒരുക്കണോ, ഇല്ലാതെ നൽകണം?'), ('A', 'A', 'അവർ ചെയ്യില്ലെങ്കിൽ? ഞാൻ അടുത്തടുത്തുള്ള പേക്കേജിംഗ് കോംപനി വിളിക്കാമോ?'), ('V', 'wide', 'അവർ അനുവദിച്ചാൽ മാത്രം. ബോട്ടിൽ കേക്ക് വെയ്ക്കാനുള്ള സ്ഥലം ചോദിക്കുക.'), ('V', 'V', 'കേക്ക് വെയ്ക്കുന്ന സമയം, ലൈറ്റിംഗ്, മ്യൂസിക് എന്നിവ നേരത്തെ തീരുമാനിക്കുക.'), ('A', 'wide', 'അപ്പോൾ ഞാൻ കോംപനിയുമായി ബന്ധപ്പെടാം.')],
 'ഓപറേറ്ററോട് \nചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ കേക്ക് കാര്യം ശ്രദ്ധിക്കുക. ഓപറേറ്ററോട് ചോദിക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് അയയ്ക്കൂ.',
 cap_en='When planning a honeymoon surprise, pay attention to the cake. Ask the operator. Send this video to your loved one.',
 cap_mg='Honeymoon surprise plan choyyumppol cake karyam shradhikkuk. Operator-od chodikkanu. Ee video ninge priyappettavarkku ayaykkuk.')

