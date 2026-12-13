# shikara: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd167', 'two_hours_only', 'A', 'canal', 'വലിയ ബോട്ട് പോകാത്ത സ്ഥലങ്ങളിൽ\nഷിക്കാര പോകുമോ?', [('A', 'wide', 'സുനിലേ, വലിയ ഹൗസ്ബോട്ട് കയറാൻ പറ്റാത്ത ചെറിയ തോടുകൾ ഷിക്കാരയിൽ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും, ചെറിയ തോടുകളിലെ കാഴ്ചകൾ കാണാനാണ് പലരും ഷിക്കാര തിരഞ്ഞെടുക്കുന്നത്.'), ('A', 'A', 'ഏതൊക്കെ റൂട്ടിലൂടെയാണ് യാത്രയെന്ന് മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പുവരുത്തണം.'), ('V', 'wide', 'ചെറിയ വഴികളിലെ ഭംഗി കാണാൻ ഷിക്കാര തന്നെയാണ് നല്ലത്.')],
 'റൂട്ടുകൾ ചോദിക്കാൻ\nമറക്കരുത്', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='അലപ്പുഴയിലെ ചെറിയ തോടുകളിലൂടെ യാത്ര ചെയ്യാൻ ഷിക്കാരയാണ് ഏറ്റവും അനുയോജ്യം. യാത്രയ്ക്ക് മുൻപ് ഏതൊക്കെ റൂട്ടിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിക്കണം. ഇത് വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുന്നത് നല്ലതാണ്. നിങ്ങൾ എപ്പോഴാണ് ഷിക്കാര യാത്ര പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='Shikara boats are perfect for exploring narrow canals in Alleppey. Always ask about the specific route before booking. Get the details in writing via WhatsApp. When are you planning your trip?',
 cap_mg='Alleppey-ile cheriya thodukaliloode yathra cheyyan Shikara-yaanu nallath. Yathrakku munpu routes chodhichu manassilaakkanam. WhatsApp-il message aayi vaangi vekkunnath nallathaanu. Ningal eppozhaanu trip plan cheyyunnath?')

duo('skd169', 'budget_visitor', 'B', 'office', 'ഷിക്കാര ബുക്ക് ചെയ്യുമ്പോൾ\nഎന്തൊക്കെ ചോദിക്കണം?', [('A', 'wide', 'രാഹുലേ, അലപ്പുഴയിൽ ഷിക്കാര ബുക്ക് ചെയ്യുമ്പോൾ നമ്മൾ എന്തൊക്കെ കാര്യങ്ങളാണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, യാത്രയുടെ സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് സൗകര്യം എന്നിവ കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ മെസ്സേജ് ആയി അയക്കാൻ പറയുന്നതാണ് ബുദ്ധി.'), ('V', 'wide', 'പറഞ്ഞ കാര്യങ്ങൾ കൃത്യമാണെന്ന് ഉറപ്പുവരുത്തി മാത്രം യാത്ര തുടങ്ങുക.')],
 'വിവരങ്ങൾ വാട്സാപ്പിൽ\nവാങ്ങി വെക്കൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='അലപ്പുഴയിൽ ഷിക്കാര യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ടും സമയവും കൃത്യമായി ചോദിക്കണം. സുരക്ഷയ്ക്കായി ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പുവരുത്തുക. ഈ വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങി വെക്കുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='When planning a Shikara ride in Alleppey, confirm the route and duration. Ensure life jackets are available for everyone. Keeping these details on WhatsApp helps avoid confusion. Do you have any questions?',
 cap_mg='Alleppey-il shikara yathra plan cheyyumpol route-um samayavum chodhikkuka. Life jackets undennu urappu varuthuka. Ee vivarangal WhatsApp-il vaangi vekkunnath nallathaanu. Ningalkku enthengilum samshayam undo?')

duo('skd170', 'sunset_seeker', 'B', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ\nഏത് സമയത്ത് ഷിക്കാര കയറണം?', [('A', 'wide', 'ലിജോ, കായലിലെ സൂര്യാസ്തമയം കാണാൻ ഷിക്കാരയിൽ എപ്പോളാണ് കയറേണ്ടത്?'), ('V', 'V', 'രശ്മീ, സൂര്യാസ്തമയ സമയത്തിന് അനുസരിച്ച് യാത്ര തുടങ്ങുന്നതാണ് എപ്പോഴും നല്ലത്.'), ('A', 'A', 'സീസൺ അനുസരിച്ച് സമയം മാറുമെന്നതിനാൽ ബോട്ട് ഉടമയോട് കൃത്യസമയം ചോദിക്കണം.'), ('V', 'wide', 'നേരത്തെ എത്തിയാൽ കായലിലെ നല്ല കാഴ്ചകൾ കാണാം.')],
 'സീസൺ അനുസരിച്ച്\nസമയം ചോദിക്കൂ', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='അലപ്പുഴ കായലിലെ സൂര്യാസ്തമയം കാണാൻ ഷിക്കാര യാത്ര മികച്ചതാണ്. ഓരോ മാസവും സൂര്യാസ്തമയ സമയം മാറുന്നതിനാൽ കൃത്യമായ സമയം ചോദിച്ചു മനസ്സിലാക്കുക. ബോർഡിങ് പോയിന്റിൽ നേരത്തെ എത്താൻ ശ്രദ്ധിക്കുക. നിങ്ങളുടെ പ്രിയപ്പെട്ടവരോടൊപ്പം ഇത് പ്ലാൻ ചെയ്യൂ.',
 cap_en='A Shikara ride is perfect for watching the sunset in Alleppey. Since sunset times change seasonally, ask for the best boarding time. Arrive early at the jetty. Plan this with your loved ones.',
 cap_mg='Alleppey kayalile sunset kaanan shikara yathra mikachathaanu. Oro maasavum sunset samayam maarunnathinaal krithyamayi chodhikkanam. Boarding point-il neraththe ethuka. Ningalude friends-inu ithu ayachu kodukkoo.')

duo('skd172', 'budget_visitor', 'B', 'railway', 'ബുക്കിംഗ് കൺഫേം ചെയ്യുമ്പോൾ\nവാട്സാപ്പിൽ മെസ്സേജ് വേണോ?', [('A', 'wide', 'ദിനേശേ, ഫോണിലൂടെ പറഞ്ഞ കാര്യങ്ങൾ മാത്രം വിശ്വസിച്ച് യാത്ര പോകാമോ?'), ('V', 'V', 'ഷീബേ, അത് പോരാ, പറഞ്ഞ കാര്യങ്ങൾ എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'സമയം, റൂട്ട്, ആളുകളുടെ എണ്ണം എന്നിവ കൃത്യമായി എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'യാത്ര തുടങ്ങുമ്പോൾ തർക്കങ്ങൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'എല്ലാം എഴുതി\nവാങ്ങാൻ മറക്കല്ലേ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='അലപ്പുഴയിലെ ബോട്ട് യാത്രകൾ ബുക്ക് ചെയ്യുമ്പോൾ എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങാൻ ശ്രദ്ധിക്കുക. സമയം, റൂട്ട് തുടങ്ങിയ കാര്യങ്ങളിൽ വ്യക്തത വേണം. ഇത് പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always get your booking details in writing via WhatsApp. Confirm the duration and route to avoid issues later. Send this to a friend who is planning a trip.',
 cap_mg='Alleppey-ile boat yathrakal book cheyyumpol ellam WhatsApp-il vaangi vekkuka. Samayavum route-um krithyamayi chodhikkanam. Ithu plan cheyyunna koottukaaranu ayachu kodukkoo.')
