# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd138', 'first_kerala_meal', 'A', 'houseboat', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ ഭക്ഷണം ലഭിക്കും?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ ഏതൊക്കെ നേരത്തെ ഭക്ഷണം കിട്ടുമെന്ന് സംശയമുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഉച്ചയൂണും വൈകുന്നേരത്തെ ചായയും രാത്രി ഭക്ഷണവും കാണുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിലും ഉൾപ്പെടുന്ന ഭക്ഷണ കാര്യങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'വാട്സ്ആപ്പിൽ മെനു ചോദിച്ചു ബോധ്യപ്പെടുക.')],
 'മെനു മുൻകൂട്ടി\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഏതൊക്കെ സമയത്തെ ഭക്ഷണമാണ് ഉൾപ്പെടുന്നത് എന്ന് മുൻകൂട്ടി അറിയാം. ഓരോ ബോട്ടിലെയും മെനുവും ഭക്ഷണ സമയവും വ്യത്യാസപ്പെടാം. ബുക്കിംഗിന് മുൻപ് ഇതെല്ലാം വാട്സ്ആപ്പിൽ ചോദിച്ചു വ്യക്തമാക്കുക. നിങ്ങൾ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Find out what meals are included in your houseboat booking in Alleppey backwaters. Menus and meal timings vary by boat. Always get the exact menu details on WhatsApp before booking. Planning a trip soon?',
 cap_mg='Houseboat yaathrayil enthokke food kittum ennariyano? Booking-nu munpu menu WhatsApp-il chodichu urappaakkanam. Ningal Alleppey yaathra plan cheyyunno?')
