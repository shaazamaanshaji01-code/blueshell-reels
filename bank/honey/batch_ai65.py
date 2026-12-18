# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd303', 'surprise_planner', 'A', 'office', 'ഹണിമൂൺ ബോട്ടിൽ സർപ്രൈസ് കേക്ക്\nആര് റെഡിയാക്കും?', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ടിൽ വൈകുന്നേരം ഒരു കേക്ക് സർപ്രൈസ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, പക്ഷെ ഇത് ബോട്ട് ഓപ്പറേറ്റർ തന്നെ ചെയ്യുമോ എന്ന് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'എല്ലാവരും ഇത് ചെയ്തു തരാറില്ലേ?'), ('V', 'wide', 'ഇല്ല, ചിലർ പുറത്തുനിന്ന് വാങ്ങി എത്തിച്ചു തരും, ചിലർക്ക് അതിനുള്ള സൗകര്യം കാണില്ല.'), ('V', 'V', 'കേക്ക് ഡിസൈനും സമയവും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ അവരോട് ചോദിച്ചു മെസ്സേജ് വാങ്ങി വെക്കാം.')],
 'സർപ്രൈസുകൾ മുൻകൂട്ടി\nഎഴുതി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഒരു സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? കേക്ക് അറേഞ്ച്മെന്റ്സ് ആര് ചെയ്യുമെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a surprise cake on a houseboat? Always confirm who will arrange it beforehand. Share this with someone planning a trip.',
 cap_mg='Houseboat-il surprise cake plan cheyyunundo? Ithoke aaru arrange cheyyum ennu munkootti chodikkuka. Share this with your partner.')

duo('hnd307', 'newly_married', 'A', 'veranda', 'ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ വേണോ?\nഇതൊന്ന് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബാലാ, ഹണിമൂൺ യാത്രയ്ക്ക് മുറിയിൽ പൂക്കളും മറ്റും വെച്ച് അലങ്കരിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, പറ്റും, പക്ഷെ ഡെക്കറേഷൻ ചെയ്യുന്നതിന് മുൻപ് അതിന്റെ രീതി ചോദിക്കണം.'), ('A', 'A', 'അതെന്താ അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'ചിലർ നാടൻ പൂക്കളാണ് ഉപയോഗിക്കുക, മറ്റു ചിലർ വിദേശ പൂക്കൾ ഉപയോഗിക്കും.'), ('V', 'V', 'എന്തൊക്കെ സാധനങ്ങൾ ഉപയോഗിക്കുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'അത് നന്നായി, എങ്കിൽ അലങ്കാരത്തിന്റെ ഡീറ്റെയിൽസ് ചോദിക്കാം.')],
 'അലങ്കാരങ്ങളുടെ വിവരങ്ങൾ\nഎഴുതി വാങ്ങൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് മുറി അലങ്കരിക്കാൻ പ്ലാൻ ഉണ്ടോ? എങ്ങനെയുള്ള ഡെക്കറേഷൻ ആണ് നൽകുന്നതെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ പങ്കാളിക്കായി അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to decorate your houseboat room? Confirm the details and type of decoration with the operator first. Send this to your partner.',
 cap_mg='Houseboat room decoration plan undo? Enganulla decoration aanu nalkunnathu ennu munkootti chodikkuka. Send this to your partner.')
