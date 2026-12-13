# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skt122', 'two_hours_only', 'A', 'canal', '3 കാര്യം: ചെറിയ ബോട്ട് യാത്രയിൽ\nസമയം കുറവാണെങ്കിൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ടുകൾക്ക് പോകുവാൻ പറ്റാത്ത\nചെറിയ കനാലുകളിലൂടെയാണ് ഷിക്കാര.'), ('V', 'V', 'പ്രിയേ, സമയം വളരെ കുറവാണെങ്കിൽ\nഇത് ഉപകാരപ്പെടുമോ?'), ('A', 'A', 'തീർച്ചയായും, കുറഞ്ഞ സമയം കൊണ്ട്\nകായൽക്കാഴ്ചകൾ കാണാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് കൃത്യമായ സമയം\nവാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'സമയം കുറവാണെങ്കിൽ\nഷിക്കാര തിരഞ്ഞെടുക്കാം.', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='കായലിൽ സമയം കുറവാണെങ്കിൽ ഷിക്കാര യാത്ര മികച്ചൊരു വഴിയാണ്. വലിയ ബോട്ടുകൾ എത്താത്ത ഇടുങ്ങിയ കനാലുകളിലൂടെ ഇതിൽ പോകാം. നിങ്ങളുടെ അടുത്ത സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Short on time in Alleppey? Shikara boats are great for narrow canals where large boats cannot go. Send this to your travel partner.',
 cap_mg='Alappuzha kayalil samayam kuravaneelam shikara boat nallathaanu. Cheriya kanalukalil ithu pokum. Ningalude friend-inu ithu send cheyyoo.')

duo('skd124', 'budget_visitor', 'B', 'homestay', 'ഷിക്കാര എന്തിനാണ് ഉപയോഗിക്കുന്നത്?\nപലർക്കും സംശയമുണ്ട്.', [('A', 'wide', 'ജോമോനേ, ചെറിയ സമയത്ത് കായൽ കാണാൻ\nഏത് ബോട്ട് എടുക്കണം?'), ('V', 'V', 'ടീനേ, അതിന് വലിയ ബോട്ട് വേണോ?'), ('A', 'A', 'വലിയ ബോട്ടുകൾ അല്ലാത്ത\nചെറിയ ബോട്ടുകളാണ് ഷിക്കാര.'), ('V', 'wide', 'നിങ്ങളുടെ യാത്രയ്ക്ക് അനുയോജ്യമായത്\nതിരഞ്ഞെടുക്കുക.')],
 'ചെറിയ യാത്രകൾക്ക്\nഷിക്കാര ഉപകാരപ്പെടും.', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ഷിക്കാര എന്തിനാണ് ഉപയോഗിക്കുന്നത് എന്ന് പലർക്കും സംശയമുണ്ട്. കുറഞ്ഞ സമയം കൊണ്ട് കായൽ കാണാൻ ഇത് നല്ലതാണ്. നിങ്ങളുടെ അടുത്ത യാത്രയ്ക്ക് ഇത് ഉപകാരപ്പെടുമോ?',
 cap_en='Many wonder why shikara boats are used. They are ideal for short trips and exploring narrow waterways. Plan your trip accordingly.',
 cap_mg='Shikara enthinanupayogikkunnathu ennu palarkkum samshayamundu. Kuranja samayam kondu kayal kaanan ithu nallathaanu. Ningalude yathrakku ithu upayogappedumo?')

duo('skd125', 'elders_short', 'A', 'houseboat', 'മുതിർന്നവർ കൂടെ ഉണ്ടോ യാത്രയിൽ?\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.', [('A', 'wide', 'ബൈജൂ, പ്രായമായവർ ഒപ്പമുള്ളപ്പോൾ\nയാത്ര എങ്ങനെയായിരിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, എന്ത് മുൻകരുതലുകൾ എടുക്കണം?'), ('A', 'A', 'ബോട്ടിൽ കയറുമ്പോൾ അവർക്ക്\nസുരക്ഷിതമായ ഇരിപ്പിടം ഉറപ്പാക്കുക.'), ('V', 'wide', 'ആവശ്യമായ ലൈഫ് ജാക്കറ്റുകൾ\nകരുതാൻ മറക്കരുത്.')],
 'മുതിർന്നവരുടെ യാത്ര\nസുരക്ഷിതമായിരിക്കണം.', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവർ ഒപ്പം യാത്ര ചെയ്യുമ്പോൾ ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. സുരക്ഷിതമായ ബോർഡിങ്ങും ലൈഫ് ജാക്കറ്റുകളും ഉറപ്പാക്കുക. നിങ്ങളുടെ യാത്രാ അനുഭവങ്ങൾ പങ്കുവെയ്ക്കൂ.',
 cap_en='Traveling with elders? Make sure boarding is safe and life jackets are available for everyone. Share your thoughts in the comments.',
 cap_mg='Muthirandavar oppam yatra cheyyumbol chila karyangal shradhikkanam. Surakshithamaya boardingum life jacket-ukalum urappakkuka. Ningalude yatra anubhavangal pankuveeykku.')

duo('skd126', 'two_hours_only', 'A', 'ferry', 'ബോർഡിങ് പോയിന്റ് എവിടെയാണ്?\nകൃത്യമായി അറിയാമോ?', [('A', 'wide', 'ടോണീ, യാത്ര തുടങ്ങേണ്ട സ്ഥലം\nതെറ്റിപ്പോകാറുണ്ടോ?'), ('V', 'V', 'മീരേ, ഇത് എങ്ങനെ ഒഴിവാക്കാം?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന്\nവാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'കൃത്യസമയത്ത് അവിടെ എത്താൻ\nശ്രദ്ധിക്കുക.')],
 'ബോർഡിങ് പോയിന്റ്\nമുൻകൂട്ടി ചോദിക്കുക.', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് കൃത്യമായി അറിയാമോ? ഇത് പലർക്കും തെറ്റാറുണ്ട്. യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുക. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Do you know the exact boarding point? Many people get confused. Always confirm the location on WhatsApp before starting.',
 cap_mg='Boarding point aedanennu krithyamaaya ariyamoo? Ithu palarkkum therraarundu. Yatra妇女sathinu munpu WhatsApp-il chodichu urappuvaruthuka.')

duo('skt127', 'day_trip', 'A', 'canal', '3 കാര്യം: ഷിക്കാര യാത്രയിൽ\nഅറിഞ്ഞിരിക്കേണ്ടത്', [('A', 'wide', 'സുനിലേ, ചെറിയ ബോട്ട് യാത്രയ്ക്ക്\nതയ്യാറെടുക്കുമ്പോൾ.'), ('V', 'V', 'പ്രിയേ, എന്തൊക്കെ ചോദിക്കണം?'), ('A', 'A', 'സമയവും റൂട്ടും ലൈഫ് ജാക്കറ്റും\nകൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക.')],
 'എഴുതി ചോദിച്ചാൽ\nയാത്ര എളുപ്പമാകും.', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ചെറിയ ബോട്ട് യാത്രയ്ക്ക് പോകുമ്പോൾ സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് എന്നിവയെക്കുറിച്ച് ചോദിക്കുക. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.',
 cap_en='When planning a short boat ride, always ask about timings, routes, and life jackets. Get all details in writing on WhatsApp.',
 cap_mg='Cheriya boat yatrakku pokumbol samayam, route, life jacket ennivayeppatti chodhikkuka. Ella vivarangalum WhatsApp-il ezhuthi vangan shradhikkuka.')

