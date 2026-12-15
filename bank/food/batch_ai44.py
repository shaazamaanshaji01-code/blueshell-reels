# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt207', 'kids_food', 'B', 'veranda', '3 കാര്യം: കുട്ടികളുടെ ഭക്ഷണം അറിയാൻ', [('A', 'wide', 'ബാലാ, കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, അത് ഓരോ ബോട്ടിന്റെ ക്രമീകരണത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'ഞങ്ങൾ എങ്ങനെ ഇത് മുൻകൂട്ടി അറിയും?'), ('V', 'wide', 'കുട്ടികളുടെ ആഹാരത്തെക്കുറിച്ച് ബുക്കിംഗ് സമയത്ത് ചോദിക്കണം.'), ('V', 'V', 'എരിവുകുറഞ്ഞ ഭക്ഷണം ലഭ്യമാണോ എന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഇത് ചോദിച്ചുറപ്പാക്കാം.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ ആഹാരകാര്യത്തിൽ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. മുൻകൂട്ടി ചോദിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ.\nഈ ടിപ്പ് മറ്റുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="3 things to check about kids' food before booking your Alleppey houseboat trip. Get details in writing via WhatsApp.\nSend this helpful tip to others.",
 cap_mg='3 karyangal: Kuttikalkku erivu illatha food houseboat-il kittumo? Booking-nu munpu chodichu manassilakkuka.\nSend this tip to your friends.')
