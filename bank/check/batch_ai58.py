# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd260', 'far_away_booker', 'B', 'office', 'അഡ്വാൻസ് പണം അയക്കുമ്പോൾ\nഈ 1 കാര്യം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'രാഹുലേ, ദൂരെ നിന്ന് ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ പണം അയക്കാൻ പേടിയാകുന്നു.'), ('V', 'V', 'നേഹേ, അഡ്വാൻസ് അയക്കുന്നതിന് മുൻപ് അത് ആർക്കാണ് അയക്കുന്നത് എന്ന് ചോദിക്കണം.'), ('A', 'A', 'പണം അയച്ചു കഴിഞ്ഞാൽ പിന്നെ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'പണം കിട്ടിയാൽ ഉടൻ തന്നെ അതിന്റെ ഒരു റിസീറ്റ് ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്.'), ('V', 'V', 'വാട്സാപ്പിൽ പേയ്മെന്റ് സ്ഥിരീകരണം വാങ്ങി വെക്കുന്നത് സുരക്ഷിതമാണ്.'), ('A', 'wide', 'അത് ശരിയാണ്, റിസീറ്റ് ഉണ്ടെങ്കിൽ പേടിക്കാനില്ലല്ലോ.')],
 'അഡ്വാൻസ് നൽകിയാൽ\nറിസീറ്റ് വാങ്ങൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യാൻ അഡ്വാൻസ് അയക്കുമ്പോൾ ശ്രദ്ധിക്കുക. പണം അയച്ചാൽ ഉടൻ റിസീറ്റ് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം. ഇത് നിങ്ങളുടെ ബുക്കിംഗ് സുരക്ഷിതമാക്കും.',
 cap_en='Sending an advance for a houseboat booking? Always ask for a receipt or WhatsApp confirmation immediately. Stay safe while booking.',
 cap_mg='Advance panam ayakkumbol receipt chodikkaan marakkalle. WhatsApp confirmation vaangi vekkunnathaanu nallathu.')

duo('ckd261', 'online_booker', 'A', 'balcony', 'മഴ പെയ്താൽ യാത്ര മുടങ്ങുമോ?\nറീഫണ്ട് നിയമം അറിയണം', [('A', 'wide', 'വിവേക്, ആലപ്പുഴയിൽ പെട്ടെന്ന് മഴ വന്നാൽ ഹൗസ്ബോട്ട് യാത്ര നടക്കുമോ?'), ('V', 'V', 'അമ്മൂ, ശക്തമായ മഴയോ കാറ്റോ ഉണ്ടെങ്കിൽ സുരക്ഷ കണക്കിലെടുത്ത് യാത്ര മാറ്റാറുണ്ട്.'), ('A', 'A', 'അങ്ങനെയെങ്കിൽ കൊടുത്ത പണം തിരികെ കിട്ടുമോ?'), ('V', 'wide', 'അതാണ് ബുക്കിംഗിന് മുൻപ് ക്യാൻസലേഷൻ നിയമം ചോദിക്കണം എന്ന് പറയുന്നത്.'), ('V', 'V', 'കാലാവസ്ഥ മോശമായാൽ പണം തിരികെ കിട്ടുമോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ഇനി ബുക്ക് ചെയ്യുമ്പോൾ ഈ കാര്യം ആദ്യം തന്നെ ചോദിക്കാം.')],
 'ക്യാൻസലേഷൻ നിയമം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='മഴക്കാലത്ത് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ കാലാവസ്ഥ ശ്രദ്ധിക്കണം. യാത്ര മുടങ്ങിയാൽ പണം തിരികെ കിട്ടുമോ എന്ന നിയമം ബുക്കിംഗിന് മുൻപ് തന്നെ ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Will you get a refund if rain cancels your houseboat trip? Check the cancellation rules regarding weather before you pay the advance.',
 cap_mg='Mazha vannaal trip mudungumo? Cancellation rule munkootti chodikkuka. Panam thirike kittumo ennariyuka.')
