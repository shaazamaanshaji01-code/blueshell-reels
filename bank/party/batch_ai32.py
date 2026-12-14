# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptt135', 'proposal', 'B', 'canal', '3 കാര്യം: പ്രൊപ്പോസ് ചെയ്യാൻ\nബോട്ടിൽ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'സുനിലേ, കനാലിലൂടെ പോകുമ്പോൾ പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'പ്രിയേ, എപ്പോഴാണ് ഏറ്റവും മികച്ച സമയം എന്ന് അറിയാമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് റൂട്ടും സമയവും ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വിവരങ്ങൾ ചോദിക്കൂ\nഉറപ്പാക്കൂ', topics.CTAS['party'][0], theme='tip',
 cap_ml='ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹമുണ്ടോ? ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ അറിയൂ. വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Want to propose during a boat trip? Here are three things to keep in mind. Get everything confirmed on WhatsApp.',
 cap_mg='Boat yatrayil propose cheyyan aagrahamundo? Sraddhikkenda moonnu karyangal ariyoo. WhatsApp-il chodichu manassilakkoo.')

duo('ptd137', 'reunion', 'A', 'veranda', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ\nയാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ?', [('A', 'wide', 'ബാലാ, സുഹൃത്തുക്കളുമൊത്ത് ഒരു യാത്ര പോകുമ്പോൾ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ശാന്തേ, റൂട്ടും ക്രൂസിംഗ് സമയവും എല്ലാവർക്കും അറിയാമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് റൂട്ട് വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'റൂട്ട് ചോദിക്കുക\nവിവരങ്ങൾ നേടുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുമൊത്തുള്ള ഒത്തുകൂടൽ യാത്രയ്ക്ക് എന്തൊക്കെ തയ്യാറെടുപ്പുകൾ വേണം? ഓപ്പറേറ്ററോട് ചോദിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Planning a reunion trip with friends? Here is how to check route details and timing with your operator.',
 cap_mg='Koottukarumothulla othukkoodal yatrayukku entokkeyaennu thayarെടുppukal venam? Operator-od chodikkenda karyangal.')

