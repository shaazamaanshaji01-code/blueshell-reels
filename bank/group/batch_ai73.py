# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd360', 'girls_trip', 'B', 'balcony', 'ഗേൾസ് ട്രിപ്പിൽ റൂം എണ്ണം എങ്ങനെ?', [('A', 'wide', 'വിവേക്, ഗേൾസ് ട്രിപ്പിന് പോകുമ്പോൾ റൂമുകൾ എങ്ങനെ കിട്ടും?'), ('V', 'V', 'അമ്മൂ, അത് ബോട്ടിന്റെ സൗകര്യങ്ങളെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'എല്ലാവർക്കും പ്രത്യേക റൂം ലഭിക്കുമോ?'), ('V', 'wide', 'ഓവർനൈറ്റ് യാത്രകളിൽ ബെഡ്റൂം കൗണ്ട് വളരെ പ്രധാനം.'), ('V', 'V', 'ഇത് ബോട്ട് ഉടമയോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'ശരി, വാട്സാപ്പിൽ ചോദിച്ചു വിവരങ്ങൾ എഴുതി വാങ്ങാം.')],
 'റൂമുകളുടെ വിവരങ്ങൾ\nവാട്സാപ്പിൽ ചോദിച്ചറിയുക.', topics.CTAS['group'][0], theme='new',
 cap_ml='പെൺകുട്ടികളുടെ യാത്രയിൽ റൂമുകളുടെ കാര്യത്തിൽ വ്യക്തത വേണം. ബെഡ്റൂം എണ്ണം ഓരോ ബോട്ടിനും വ്യത്യസ്തമായിരിക്കും. ട്രിപ്പിന് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക. ഈ റീൽ നിങ്ങളുടെ കൂട്ടുകാരികൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Get clarity on room counts for a girls' trip on a houseboat. Bedroom numbers differ by boat. Confirm details on WhatsApp before the trip. Send this to your travel group.",
 cap_mg='Penkuttikalude yathrayil room-ukalude karyathil vyakthatha venam. Bedroom ennam oru boat-inum vyathyasappettirikkum. Trip-inu munpu WhatsApp-il chodichurappikkuka.')
