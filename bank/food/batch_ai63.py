# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt304', 'first_kerala_meal', 'B', 'balcony', '3 കാര്യം: കേരള ഊണ് കഴിക്കാൻ അറിയേണ്ടത്', [('A', 'wide', 'വിവേക്, ആദ്യമായി ഹൗസ്ബോട്ടിൽ കേരള ഊണ് കഴിക്കാൻ പോവുകയാണ്.'), ('V', 'V', 'അമ്മൂ, അത് നല്ലൊരു അനുഭവമാണ്, എന്നാൽ ചില കാര്യങ്ങൾ അറിയണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് ആ മൂന്ന് കാര്യങ്ങൾ?'), ('V', 'wide', 'ഏതൊക്കെ മീൻ കറികൾ കിട്ടും, വെജ് എന്തൊക്കെ എന്ന് നോക്കണം.'), ('V', 'V', 'മെനു ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടും എന്നത് ഓർക്കുക.'), ('A', 'wide', 'ഞാൻ ഇവയെല്ലാം ഇപ്പോൾ തന്നെ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'കേരള ഊണ്\nശ്രദ്ധിച്ച് കഴിക്കൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='ആദ്യമായി അലപ്പുഴ ഹൗസ്ബോട്ടിൽ കേരള ഊണ് കഴിക്കുന്നുവോ? ഈ മൂന്ന് കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുക. ബോട്ട് യാത്രയ്ക്ക് മുൻപ് ഫുഡ് ചോദിക്കുക.',
 cap_en='First time having Kerala meals on an Alleppey houseboat? Remember these 3 tips for your Alappuzha backwater trip.',
 cap_mg='First time Alleppey houseboat-il Kerala meals? Ee 3 karyangal ariyuka. Booking-nu munpu menu chodichu manassilakkuka.')
