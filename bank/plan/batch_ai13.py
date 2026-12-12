# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld067', 'airport_arrival', 'B', 'hotellobby', 'എയർപോർട്ട് എത്തിയാൽ\nയാത്ര എങ്ങനെ പ്ലാൻ ചെയ്യും?\nഈ കാര്യം ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'ജെയ്സൺ, കൊച്ചി എയർപോർട്ടിൽ വന്നിറങ്ങി.'), ('V', 'V', 'നീതൂ, നേരെ ആലപ്പുഴയിലേക്ക് പോകാൻ പറ്റുമോ?'), ('A', 'A', 'യാത്രാ സമയം മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'വളരെ ശ്രദ്ധയോടെ പ്ലാൻ ചെയ്യുക.')],
 'എയർപോർട്ട് യാത്ര\nശ്രദ്ധിച്ച് പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='എയർപോർട്ടിൽ നിന്നും ആലപ്പുഴയിലേക്ക് വരുമ്പോൾ യാത്രാ സമയം കൃത്യമായി പ്ലാൻ ചെയ്യണം. ട്രാഫിക് സാഹചര്യം അനുസരിച്ച് സമയം വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ യാത്രാ പ്ലാൻ എങ്ങനെയാണ്?',
 cap_en='When traveling from the airport to Alappuzha, plan your travel time carefully. Traffic conditions can change. How do you plan your trip?',
 cap_mg='Airporthilninnu Alappuzhayekku varumbol yathra samayam kooti plan cheyyuka. Traffic anusarichu samayam maram. Ningalude yathra plan enganeyanu?')

duo('pld068', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ വൈകിയാൽ\nയാത്ര മുടങ്ങുമോ?\nഅറിഞ്ഞിരിക്കേണ്ട കാര്യം.', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ സമയം തെറ്റാറുണ്ടോ?'), ('V', 'V', 'ഷീബേ, ബോട്ടിൽ കയറാൻ വൈകിയാലോ?'), ('A', 'A', 'മുമ്പ് തന്നെ വിവരങ്ങൾ ചോദിച്ചറിയുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ ഉറപ്പുവരുത്തുക.')],
 'ട്രെയിൻ യാത്രയിൽ\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യുക', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ സമയത്തിൽ വ്യത്യാസം വന്നാൽ ബോട്ട് യാത്രയെ എങ്ങനെ ബാധിക്കും എന്ന് ചോദിച്ചറിയുക. കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ക്കുക. ട്രെയിൻ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കാറുണ്ട്?',
 cap_en='Ask how train delays might affect your boat trip. Get details confirmed on WhatsApp. What do you usually consider when planning train travel?',
 cap_mg='Train samayathil vyathyasam vannal boat yathraye engane badhikkum ennu chodichariyuka. Karyangal WhatsAppil ezhuthi vanguka. Train yathra plan cheyyumbol enthenkilum shraddhikkarundo?')

duo('plt071', 'airport_arrival', 'A', 'hotellobby', '3 കാര്യം:\nയാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'ജെയ്സൺ, ആദ്യം സമയം നോക്കുക.'), ('V', 'V', 'നീതൂ, രണ്ടാമത് ലഗ്ഗേജ് പ്ലാൻ ചെയ്യുക.'), ('A', 'A', 'മൂന്നാമത് വിവരങ്ങൾ ചോദിച്ചറിയുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ വാങ്ങുക.')],
 'മൂന്ന് കാര്യങ്ങൾ\nഎപ്പോഴും ഓർക്കുക', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ പ്രധാനമായി ശ്രദ്ധിക്കുക. വിവരങ്ങൾ ചോദിച്ചറിഞ്ഞ് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഇത്തരം ടിപ്പുകൾ ഉപകാരപ്പെടാറുണ്ടോ?',
 cap_en='When planning an Alappuzha trip, pay attention to these three main things. Ask details and get them in writing on WhatsApp. Are such tips helpful?',
 cap_mg='Alappuzha yathra plan cheyyumbol ee moonnu karyangal pradhanamayi shraddhikkuka. Vivarangal chodicharinju WhatsAppil ezhuthi vanguka. Ithupole tipukal upakarappedarundo?')
