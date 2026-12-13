# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sht112', 'prewedding', 'B', 'houseboat', '3 കാര്യം: പ്രീ വെഡ്ഡിംഗ് ലൈറ്റ്', [('A', 'wide', 'ബൈജൂ, മികച്ച വെളിച്ചം എപ്പോൾ കിട്ടും?'), ('V', 'V', 'ലക്ഷ്മീ, രാവിലെയും വൈകിട്ടുമാണോ നല്ലത്?'), ('A', 'A', 'ഗോൾഡൻ അവർ ലൈറ്റ് തിരഞ്ഞെടുക്കൂ.'), ('V', 'wide', 'ബോട്ട് ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കൂ.')],
 'മികച്ച ലൈറ്റിംഗ്\nഷൂട്ടിന് അത്യന്താപേക്ഷിതം', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='പ്രീ വെഡ്ഡിംഗ് ഷൂട്ടിന് മികച്ച ലൈറ്റ് കിട്ടാൻ എന്ത് ചെയ്യണം? രാവിലെയും വൈകിട്ടും ഉള്ള സമയം നോക്കാം. ഇത് നിങ്ങളുടെ ഫോട്ടോകൾക്ക് ഭംഗി കൂട്ടും.',
 cap_en='Want the best light for your pre-wedding shoot? Learn when to plan your outdoor shots on the backwaters for stunning results.',
 cap_mg='Pre-wedding shoot-nu best light eppol? Morning-um evening-um nokki shoot cheyyuka. Boat operator-od chodichu manasilaakkuka.')

duo('shd115', 'brand_shoot', 'B', 'balcony', 'ബ്രാൻഡ് ഷൂട്ടിന് വസ്ത്രങ്ങൾ മാറ്റാൻ', [('A', 'wide', 'വിവേക്, സ്ഥലം പരതി നടക്കുകയാണോ?'), ('V', 'V', 'അമ്മൂ, ബോட்டில் സൗകര്യങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'മുൻകൂട്ടി കാര്യങ്ങൾ ചോദിച്ചു അറിയുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'ചോദിച്ച് ഉറപ്പിക്കുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ബ്രാൻഡ് ഷൂട്ടിനായി വസ്ത്രങ്ങൾ മാറാൻ ബോട്ടിനുള്ളിൽ സൗകര്യമുണ്ടോ? ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിച്ച് മനസ്സിലാക്കുക.',
 cap_en='Need costume changes during your brand shoot on a houseboat? Always check facilities and confirm details in writing.',
 cap_mg='Brand shoot cheyyumpol dress change cheyyan sthalam undo? Booking-nu munpu ivaryangal whatsapp-il chodhichu manasilaakkuka.')
