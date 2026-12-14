# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd162', 'online_booker', 'A', 'office', 'എന്തെല്ലാം ഉൾപ്പെടുന്നു എന്ന് അറിയാമോ?\nവാട്സാപ്പിൽ ചോദിക്കണം', [('A', 'wide', 'രാഹുലേ, ഭക്ഷണം, എസി സമയം, ക്രൂയിസിംഗ് സമയം എന്നിവ കൃത്യമായി ചോദിച്ചോ?'), ('V', 'V', 'നേഹേ, അതൊക്കെ ബുക്ക് ചെയ്യുമ്പോൾ പറയുന്നതല്ലേ?'), ('A', 'A', 'ഓരോരുത്തർക്കും ഓരോ രീതിയാണ്, എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'ചെക്ക് ഇൻ മുതൽ ചെക്ക് ഔട്ട് വരെ വ്യക്തത വേണം.')],
 'എല്ലാം വാട്സാപ്പിൽ എഴുതി\nഉറപ്പിക്കണം', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഭക്ഷണവും എസി സമയവും ക്രൂയിസിംഗ് സമയവും ഓരോ ബോട്ടിലും മാറും. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇവയെല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങുക. പ്ലാനിംഗ് തുടങ്ങുന്നവർക്ക് ഇത് ഉപകാരപ്പെടും.',
 cap_en='Meals, AC hours, and cruising time vary by boat. Get all these details in writing on WhatsApp before you pay. Helpful for those planning a trip.',
 cap_mg='Houseboat-ile bhakshanavum AC samayavum cruise samayavum oro boatilum maarum. Ith ellam WhatsApp-il chodichu vaanguka. Planning thudangunnavarkku upakaarapradamaakum.')

duo('ckd164', 'big_group_booking', 'A', 'weddinghall', 'മഴ വന്നാൽ ക്യാൻസലേഷൻ റൂൾ എന്താണ്?\nബുക്കിംഗിന് മുൻപ് അറിയണം', [('A', 'wide', 'ശരത്, യാത്ര ദിവസം മഴ വന്നാൽ പണം തിരികെ കിട്ടുമോ?'), ('V', 'V', 'കാവ്യേ, അത് ആരും നേരത്തെ പറയാറില്ലല്ലോ.'), ('A', 'A', 'കാലാവസ്ഥ കാരണം യാത്ര മുടങ്ങിയാൽ എന്ത് ചെയ്യുമെന്ന് ചോദിക്കണം.'), ('V', 'wide', 'റീഫണ്ട് നിയമങ്ങൾ ബുക്കിംഗിന് മുൻപേ ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'റീഫണ്ട് നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='മഴയോ മറ്റ് കാലാവസ്ഥാ മാറ്റങ്ങളോ കാരണം യാത്ര മുടങ്ങിയാൽ എന്ത് ചെയ്യണമെന്ന് മുൻകൂട്ടി ചോദിക്കണം. റീഫണ്ട് നിയമങ്ങൾ വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക. മഴക്കാലത്തെ യാത്രകൾക്ക് ഇത് പ്രധാനമാണ്.',
 cap_en='Ask about the cancellation and refund rules in case of bad weather before booking. Get these details in writing on WhatsApp. Important for monsoon trips.',
 cap_mg='Mazha kaaranam yaathra mudangiyaal enthu cheyyanam ennu munkootti chodikkanam. Refund rules WhatsApp-il chodichu vaanguka. Mazhakkaalathu ithu pradhaanam aanu.')

duo('ckd165', 'first_booking', 'A', 'jetty', 'ബോർഡിംഗ് എവിടെ? ആരെ വിളിക്കും?\nസ്ഥലം കൃത്യമായി ചോദിക്കൂ', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴയിൽ എത്തിയ ശേഷം ബോട്ട് എവിടെയാണെന്ന് തിരയേണ്ടി വരുമോ?'), ('V', 'V', 'ഫാത്തിമാ, അവിടെ എത്തിയാൽ ആരെങ്കിലും വിളിക്കില്ലേ?'), ('A', 'A', 'കൃത്യമായ ബോർഡിംഗ് പോയിന്റും ഒരു കോൺടാക്റ്റ് പേഴ്സണെയും ചോദിക്കണം.'), ('V', 'wide', 'യാത്ര ദിവസം കൺഫ്യൂഷൻ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'ഈ വീഡിയോ\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='യാത്ര ദിവസം ബോർഡിംഗ് പോയിന്റ് തിരഞ്ഞ് സമയം കളയരുത്. കൃത്യമായ സ്ഥലവും വിളിക്കേണ്ട ആളുടെ നമ്പറും മുൻപേ വാങ്ങി വെക്കുക. ആലപ്പുഴയിലേക്ക് വരാൻ പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't waste time searching for the boarding point on the day of your trip. Get the exact location and a contact person beforehand. Send this to a friend planning an Alleppey trip.",
 cap_mg='Yaathra divasam boarding point thiranju samayam kalayaruthe. Location-um contact person-um munpe chodichu vaanguka. Alleppey-ilekku varaan plan cheyyunna koottukaaranu ithu ayachu kodukkuka.')
