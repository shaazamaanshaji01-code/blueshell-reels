# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd003', 'budget_visitor', 'B', 'houseboat', 'ലൈഫ് ജാക്കറ്റ് ഇല്ലെങ്കിൽ സൂക്ഷിക്കുക', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾ ഒപ്പം ഉണ്ടെങ്കിൽ ശ്രദ്ധ വേണം.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെയാണ് കരുതേണ്ടത്?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് നോക്കണം.'), ('V', 'wide', 'സുരക്ഷയാണ് യാത്രയിൽ ഏറ്റവും പ്രധാനം.')],
 'സുരക്ഷ ഉറപ്പാക്കി\nമാത്രം യാത്ര ചെയ്യുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ സുരക്ഷയ്ക്ക് മുൻഗണന നൽകുക. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Prioritize safety when traveling with kids. Ensure everyone wears life jackets. Send this to a friend who needs it.',
 cap_mg='Kuttikalumayi yatra cheyyumbol safety mukhyamanu. Ellawarkum life jacket undennu urappakkuka. Ithu koottukarkku ayachu kodukku.')

duo('skd004', 'sunset_seeker', 'A', 'sunset', 'ഏത് സമയത്താണ് ബോർഡിങ് പോയിന്റ്?', [('A', 'wide', 'ലിജോ, ബോർഡിങ് പോയിന്റ് എവിടെയെന്ന് സംശയമുണ്ടോ?'), ('V', 'V', 'രശ്മീ, എങ്ങനെ ഇത് അറിയാൻ പറ്റും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'സ്ഥലം മാറാതിരിക്കാൻ മുൻകൂട്ടി വിളിക്കുക.')],
 'ബോർഡിങ് പോയിന്റ്\nകൃത്യമായി അറിയുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ബോർഡിങ് പോയിന്റ് എവിടെയാണെന്ന് യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക. അതെങ്ങനെയാണ് നിങ്ങൾ പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='Always confirm the boarding point before your trip starts. How do you usually plan your trips?',
 cap_mg='Boarding point evideyanennu munpu thanne chothichu manassilakkuka. Ningal enganeyaanu trip plan cheyyarullathu?')

duo('skd005', 'elders_short', 'A', 'jetty', 'മുതിർന്നവർക്ക് ഒപ്പം യാത്ര ചെയ്യുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, ബോട്ട് കയറുമ്പോൾ പ്രയാസം ഉണ്ടാകാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെ എളുപ്പമാക്കാം?'), ('A', 'A', 'കയറുന്ന സ്ഥലം സൗകര്യപ്രദമാണെന്ന് നോക്കുക.'), ('V', 'wide', 'സഹായത്തിന് ആളുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക.')],
 'മുതിർന്നവരുടെ സുരക്ഷ\nഏറ്റവും പ്രധാനമാണ്', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='മുതിർന്നവരുമായി യാത്ര ചെയ്യുമ്പോൾ ബോർഡിങ് പോയിന്റ് സൗകര്യപ്രദമാണെന്ന് നോക്കുക. ഈ വീഡിയോ കുടുംബത്തിലെ മുതിർന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make sure the boarding point is convenient when traveling with elders. Send this to your family members.',
 cap_mg='Muthirandavarumayi yatra cheyyumbol boarding point comfortable aanennu urappakkuka. Ithu kuttubathile elders-nu ayachu kodukku.')

duo('skt006', 'day_trip', 'A', 'jetty', '3 കാര്യം: ഷിക്കാര യാത്ര ചെയ്യുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, ആളുകൾ പലതും ശ്രദ്ധിക്കാൻ മറക്കാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, എന്തൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('A', 'A', 'സമയം, ലൈഫ് ജാക്കറ്റ്, ബോർഡിങ് പോയിന്റ്.'), ('V', 'wide', 'ഇവയെല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'കൃത്യമായ വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ഷിക്കാര യാത്ര പോകുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക. നിങ്ങളുടെ അടുത്ത ട്രിപ്പ് ആരുമായാണ്?',
 cap_en='Confirm these three things on WhatsApp before your Shikara trip. Who are you planning your next trip with?',
 cap_mg='Shikara trip pokumbol ee moonu karyangal WhatsApp-il chothichu manassilakkuka. Ningalude adutha trip aarumayi aanu?')

