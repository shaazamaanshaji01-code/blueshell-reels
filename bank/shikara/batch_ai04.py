# shikara: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd016', 'two_hours_only', 'B', 'jetty', 'ഷിക്കാരയിൽ പോകുമ്പോൾ\nഇത് ചോദിച്ചോ?', [('A', 'wide', 'അജ്മലേ, കുറഞ്ഞ സമയമേ ഉള്ളൂ, ഷിക്കാര എവിടെ വരെ പോകും?'), ('V', 'V', 'ഫാത്തിമാ, റൂട്ടും സമയവും ബോട്ട് അനുസരിച്ച് മാറുമല്ലോ.'), ('A', 'A', 'കൃത്യമായി ഏത് വഴിയാണെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കണം.'), ('V', 'wide', 'നേരത്തെ ചോദിച്ചാൽ സമയം ലാഭിക്കാം.')],
 'റൂട്ട് ചോദിച്ച്\nഎഴുതി വാങ്ങൂ', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ഷിക്കാര യാത്രയ്ക്ക് പോകും മുൻപ് റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. ഓരോ ബോട്ടിലും ഇവ വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ അടുത്ത യാത്രയ്ക്ക് ഇത് ഉപകരിക്കുമോ?',
 cap_en='Before booking a shikara ride, confirm the route and duration on WhatsApp. These vary by boat. Will this help your next trip?',
 cap_mg='Shikara yathrakku pogum munpe route um samayam um WhatsApp il chodichu urappakkuka. Oro boat ilum iva vyathyasappadam. Ninkalude adutha yathrakku ithu upakarikkumo?')

duo('skd017', 'sunset_seeker', 'A', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ\nഏത് സമയമാണ് നല്ലത്?', [('A', 'wide', 'ലിജോ, വൈകുന്നേരം ഷിക്കാരയിൽ എപ്പോ കേറുന്നതാണ് നല്ലത്?'), ('V', 'V', 'രശ്മീ, സമയവും കാലാവസ്ഥയും അനുസരിച്ച് വ്യത്യാസം വരും.'), ('A', 'A', 'ഏറ്റവും നല്ല സമയം ഏതാണെന്ന് ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യ സമയത്ത് പോയാൽ നല്ല കാഴ്ച കാണാം.')],
 'നല്ല സമയം\nചോദിച്ച് മനസ്സിലാക്കൂ', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ഷിക്കാരയിൽ സൂര്യാസ്തമയം കാണാൻ അനുയോജ്യമായ സമയം ഓപ്പറേറ്ററോട് ചോദിച്ച് മനസ്സിലാക്കുക. ദിവസവും സീസണും അനുസരിച്ച് സമയം മാറാം. കായലിലെ സൂര്യാസ്തമയം കാണാൻ നിങ്ങൾക്ക് ഇഷ്ടമാണോ?',
 cap_en='Ask the operator for the best time to catch the sunset on a shikara. Times vary by day and season. Do you love backwater sunsets?',
 cap_mg='Shikara yil sunset kaanan anuyojyamaya samayam operator od chodichu manassilakkuka. Divasavum season um anusarichu samayam maaram. Kayalile sunset kaanan ninkalkku ishtamano?')

duo('skd018', 'budget_visitor', 'B', 'canal', 'ഷിക്കാര കയറും മുൻപ്\nഇത് മറക്കല്ലേ', [('A', 'wide', 'സുനിലേ, ചെറിയ കനാലുകളിലേക്ക് ഈ ഷിക്കാര പോകുമോ?'), ('V', 'V', 'പ്രിയേ, എല്ലാ ഷിക്കാരയും എല്ലാ കനാലിലും പോകില്ല.'), ('A', 'A', 'പോകുന്ന സ്ഥലങ്ങളും യാത്രാ സമയവും വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കിയാൽ പേടി വേണ്ട.')],
 'സ്ഥലങ്ങൾ മുൻകൂട്ടി\nചോദിച്ച് അറിയൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ഷിക്കാര പോകുന്ന വഴികളും കനാലുകളും മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കുക. വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് വിവരങ്ങൾ വാങ്ങാം. ചെറിയ കനാലുകളിലൂടെ പോകാൻ നിങ്ങൾക്ക് ഇഷ്ടമാണോ?',
 cap_en='Always confirm the specific canals and route of the shikara in advance on WhatsApp. Do you enjoy small canal rides?',
 cap_mg='Shikara pogunna vazhikalum canal kalum munkootti chodichu urappakkuka. WhatsApp il message ayachu vivarangal vaangam. Cheriya canal kaliloode pogan ninkalkku ishtamano?')

duo('skd019', 'elders_short', 'A', 'veranda', 'മുതിർന്നവരുമായി ഷിക്കാരയിൽ\nപോകുമ്പോൾ അറിയേണ്ടത്', [('A', 'wide', 'ബാലാ, വയസ്സായവർക്ക് ഷിക്കാരയിൽ കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, കയറുന്ന ബോർഡിങ് പോയിന്റ് അനുസരിച്ച് വ്യത്യാസമുണ്ടാകും.'), ('A', 'A', 'എളുപ്പത്തിൽ കയറാൻ പറ്റുന്ന പോയിന്റ് ഏതാണെന്ന് ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റും ഉറപ്പാക്കുക.')],
 'സുരക്ഷിതമായ ബോർഡിങ്\nചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവരുമായി പോകുമ്പോൾ എളുപ്പത്തിൽ കയറാൻ പറ്റുന്ന ബോർഡിങ് പോയിന്റ് ചോദിച്ച് മനസ്സിലാക്കുക. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം. കുടുംബത്തോടൊപ്പം യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='When traveling with elders, ask for an easily accessible boarding point. Ensure life jackets for everyone. Are you planning a family trip?',
 cap_mg='Muthirnavarumayi pogumbol eluppathil kayaran pattunna boarding point chodichu manassilakkuka. Ellavarkkum life jacket undennu urappakkanam. Kudumbathodoppam yathra plan cheyyundo?')

duo('skd020', 'day_trip', 'B', 'balcony', 'കായൽ യാത്ര പ്ലാൻ\nചെയ്യുന്ന സുഹൃത്തിന്', [('A', 'wide', 'വിവേക്, ഷിക്കാര ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'അമ്മൂ, സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് എന്നിവ ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങുന്നതാണ് നല്ലത്.'), ('V', 'wide', 'അപ്പോൾ ഒരു ആശയക്കുഴപ്പവും ഉണ്ടാകില്ല.')],
 'ആലപ്പുഴയിൽ പോകുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ഷിക്കാര യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് ലഭ്യത എന്നിവ വാട്സാപ്പിൽ ചോദിച്ച് വാങ്ങുക. ആലപ്പുഴ യാത്രയ്ക്ക് ഒരുങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning a shikara ride, get details on duration, route, and life jackets in writing on WhatsApp. Send this to a friend planning a trip to Alleppey.',
 cap_mg='Shikara yathra plan cheyyumbol samayam, route, life jacket labhyatha enniva WhatsApp il chodichu vaanguka. Alappuzha yathrakku orunkunna ninkalude koottukaranu ithu ayachu kodukkoo.')

duo('skd021', 'budget_visitor', 'B', 'home', 'ഷിക്കാരയിലെ സുരക്ഷ\nഎങ്ങനെ ഉറപ്പാക്കാം?', [('A', 'wide', 'അരുണേ, ഷിക്കാര യാത്രയിൽ പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'സ്നേഹേ, എല്ലാവർക്കും അനുയോജ്യമായ ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് നോക്കണം.'), ('A', 'A', 'കുട്ടികളുടെ സൈസ് ജാക്കറ്റും വെള്ളത്തിൽ ഇറങ്ങാത്തവരും സൂക്ഷിക്കണം.'), ('V', 'wide', 'സുരക്ഷയാണ് എപ്പോഴും പ്രധാനം.')],
 'ലൈഫ് ജാക്കറ്റ്\nഉറപ്പാക്കി യാത്ര ചെയ്യൂ', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ഷിക്കാര യാത്രയിൽ എല്ലാവർക്കും അനുയോജ്യമായ ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക. കുട്ടികളെ വശങ്ങളിൽ ശ്രദ്ധിക്കുക. സുരക്ഷിതമായ ഒരു യാത്രയാണോ നിങ്ങൾ ആഗ്രഹിക്കുന്നത്?',
 cap_en='Ensure proper-fitting life jackets for everyone on a shikara ride. Supervise children closely near edges. Do you prioritize safety on trips?',
 cap_mg='Shikara yathrayil ellavarkkum anuyojyamaya life jacket undennu urappakkuka. Kuttikale vashangalil shraddhikkuka. Surakshithamaya oru yathrayano ninkal aagrahikkunnathu?')

duo('skt022', 'two_hours_only', 'B', 'hotellobby', '3 കാര്യം:\nഷിക്കാര എടുക്കും മുൻപ്', [('A', 'wide', 'ജെയ്സൺ, ഷിക്കാരയിൽ കയറും മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നീതൂ, യാത്രാ സമയവും പോകുന്ന വഴിയും ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പ് വരുത്തണം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.')],
 'ചോദിച്ചു ഉറപ്പാക്കി\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ഷിക്കാര യാത്രയ്ക്ക് മുൻപ് സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് എന്നിവ ചോദിച്ച് ഉറപ്പാക്കുക. വിവരങ്ങൾ വാട്സാപ്പിൽ മെസ്സേജ് ആയി സൂക്ഷിക്കുക. നിങ്ങളുടെ യാത്ര എപ്പോഴാണ്?',
 cap_en='Before taking a shikara, confirm the duration, route, and life jackets. Keep details in writing on WhatsApp. When is your upcoming trip?',
 cap_mg='Shikara yathrakku munpu samayam, route, life jacket enniva chodichu urappakkuka. Vivarangal WhatsApp il message ayi sookshikkuka. Ninkalude yathra eppozhanu?')

