# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd242', 'bachelor_trip', 'B', 'beach', 'ബാച്ചിലർ ഗ്രൂപ്പിന്\nഹൗസ്ബോട്ട് കിട്ടാൻ\nബുദ്ധിമുട്ടുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, ബാച്ചിലർ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ പലരും ബോട്ട് തരില്ലെന്ന് പേടിക്കാറുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, ശരിയാണോ? അവർക്ക് എന്തെങ്കിലും പ്രത്യേക നിബന്ധനകൾ ഉണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ടുകാർക്കും ഓരോ നിയമമാണ്. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിച്ചു ഉറപ്പാക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെസ്സേജ് അയച്ചു നിബന്ധനകൾ എഴുതി വാങ്ങുന്നതാണ് നല്ലത്.')],
 'നിബന്ധനകൾ മുൻകൂട്ടി\nചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ബാച്ചിലർ ഗ്രൂപ്പുകൾക്ക് പ്രത്യേക നിബന്ധനകൾ ഉണ്ടോ? ഓരോ ബോട്ട് ഓപ്പറേറ്റർക്കും വ്യത്യസ്തമായ രീതികളാണ് ഉള്ളത്. യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Are there special rules for bachelor groups in Alleppey houseboats? Every boat operator has different policies. Make sure to clarify these before booking. What are your doubts about group trips?',
 cap_mg='Alleppey houseboat yathrayil bachelor groupsinu prathyeka nibhandhanakal undo? Oro boat operatorum different aanu. Bookinginu munpu ithu chodhichu manassilaakkuka. Ningalkku enthenkilum doubts undo?')

duo('grd243', 'big_gang', 'A', 'jetty', 'ഒരു ബോട്ടിൽ എത്ര പേർക്ക്\nയാത്ര ചെയ്യാം?\nഇതാണ് സത്യം', [('A', 'wide', 'അജ്മലേ, മുപ്പത് പേരുള്ള ഗ്രൂപ്പിന് ഒരൊറ്റ ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിന്റെ വലിപ്പവും ബെഡ്റൂമുകളുടെ എണ്ണവും അനുസരിച്ചാണ് ആളെണ്ണം തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'ഓരോ ബോട്ടിനും അനുവദിച്ചിട്ടുള്ള ആളെണ്ണം വ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ആളെണ്ണം പറഞ്ഞു എത്ര റൂമുകൾ വേണമെന്ന് ചോദിച്ചു ഉറപ്പിക്കുക.')],
 'ആളെണ്ണം പറഞ്ഞു റൂം\nകൗണ്ട് ഉറപ്പിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്ന് അറിയാമോ? ഓരോ ബോട്ടിന്റെയും കപ്പാസിറ്റി വ്യത്യസ്തമായിരിക്കും. നിങ്ങളുടെ ഗ്രൂപ്പ് സൈസ് അനുസരിച്ച് എത്ര റൂമുകൾ വേണമെന്ന് മുൻകൂട്ടി ചോദിക്കുക. നിങ്ങൾ എത്ര പേരാണ് വരുന്നത്?',
 cap_en='How many people can fit in one Alleppey houseboat? The capacity varies for each boat based on its size and rooms. Always confirm the room count for your group size in writing. How many people are in your group?',
 cap_mg='Alleppey houseboat yathrayil oru boatil ethra perku kayaram? Oro boatintem capacity different aayirikkum. Group size anusarichu ethra rooms venamenna karyam clarify cheyyuka. Ningal ethra perundu?')

duo('grd244', 'college_friends', 'A', 'classroom', 'ബുക്കിംഗിന് ശേഷം\nആളെണ്ണം മാറിയാൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'ആദർശേ, ഞങ്ങൾ പത്തുപേർക്ക് ബുക്ക് ചെയ്തു, ഇപ്പോൾ രണ്ടുപേർ കൂടി വരുന്നുണ്ട്.'), ('V', 'V', 'നിമ്മീ, അത് കുഴപ്പമാണോ? ബോട്ട് മാറ്റേണ്ടി വരുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും നിശ്ചിത ആളെണ്ണമേ കയറ്റാൻ പറ്റൂ, അതിനാൽ ഉടനെ അറിയിക്കണം.'), ('V', 'wide', 'കൂടുതൽ ആളുകൾ വന്നാൽ റൂമും സൗകര്യങ്ങളും തികയുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കൂ.')],
 'മാറ്റങ്ങൾ ഉടനെ\nലിഖിതമായി അറിയിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗിന് ശേഷം നിങ്ങളുടെ ഗ്രൂപ്പിലെ ആളെണ്ണം മാറുകയാണോ? ഓരോ ബോട്ടിനും പരമാവധി കയറ്റാവുന്ന ആളുകളുടെ എണ്ണമുണ്ട്. മാറ്റങ്ങൾ ഉണ്ടെങ്കിൽ ഉടനെ തന്നെ അത് മെസ്സേജ് അയച്ചു ഉറപ്പാക്കുക. പ്ലാൻ മാറിയാൽ നിങ്ങൾ എന്ത് ചെയ്യും?',
 cap_en='What if your group size changes after booking an Alleppey houseboat? Each boat has a maximum guest limit. If there are changes, inform and confirm via message immediately. What would you do if your plan changes?',
 cap_mg='Houseboat bookinginu shesham group size mariyal enthu cheyyum? Oro boatinum guest limit undu. Maattangal undenkil udane message ayachu urappikkuka. Ningalude plan mariyittundo?')

duo('grd245', 'big_gang', 'B', 'ferry', 'അൻപത് പേരുണ്ടോ?\nരണ്ട് ബോട്ട് വേണോ എന്ന്\nഇങ്ങനെ അറിയാം', [('A', 'wide', 'ടോണീ, വലിയൊരു ഗ്രൂപ്പ് വരുമ്പോൾ എല്ലാവർക്കും കൂടി ഒരൊറ്റ ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'മീരേ, അത്രയും വലിയ ബോട്ടുകൾ കുറവാണ്, ചിലപ്പോൾ രണ്ട് ബോട്ട് വേണ്ടിവരും.'), ('A', 'A', 'ഒരേ സ്ഥലത്ത് തന്നെ രണ്ട് ബോട്ടുകളും നിർത്താൻ പറ്റുമോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'ഭക്ഷണവും റൂട്ടും രണ്ട് ബോട്ടിലും ഒരുപോലെയാണെന്ന് വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'രണ്ട് ബോട്ടെങ്കിൽ\nകോർഡിനേഷൻ ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘമായി ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ വരുമ്പോൾ ഒരു വലിയ ബോട്ട് വേണോ അതോ രണ്ട് ചെറിയ ബോട്ടുകൾ വേണോ? രണ്ട് ബോട്ടുകൾ ആണെങ്കിൽ അവ ഒരുമിച്ച് നിർത്താൻ സാധിക്കുമോ എന്ന് ചോദിക്കുക. ഗ്രൂപ്പ് യാത്രകൾ ഇഷ്ടമാണോ?',
 cap_en='Coming as a big group to Alleppey? Should you take one large houseboat or two smaller ones? If taking two, ask if they can be anchored together. Do you like group trips?',
 cap_mg='Valiya sanghamayi Alleppey varumbol oru valiya boat veno rantu cheriya boat veno? Rantu boat aanenkil orumichu nirthan pattumo ennu chodhikkuka. Group yathrakal ishtamaano?')

duo('grd246', 'girls_trip', 'B', 'veranda', 'പെൺകുട്ടികൾ മാത്രമുള്ള\nയാത്രയ്ക്ക് ഹൗസ്ബോട്ട്\nസുരക്ഷിതമാണോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ അഞ്ചു പെൺകുട്ടികൾ മാത്രമാണ് വരുന്നത്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, സുരക്ഷയുടെ കാര്യത്തിൽ ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('A', 'A', 'ബോട്ടിന്റെ വശങ്ങളിലും മുകളിലും നിൽക്കുമ്പോൾ അതീവ ശ്രദ്ധ വേണം.'), ('V', 'wide', 'കയറുന്ന സമയത്ത് മുതിർന്നവരുടെ സഹായം തേടാൻ മടിക്കരുത്.')],
 'സുരക്ഷയ്ക്കായി ലൈഫ്\nജാക്കറ്റുകൾ ഉപയോഗിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='പെൺകുട്ടികൾ മാത്രമുള്ള ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട സുരക്ഷാ കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ലൈഫ് ജാക്കറ്റുകളുടെ ലഭ്യതയും ബോട്ടിന് മുകളിലെ സുരക്ഷയും ഉറപ്പാക്കുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാരിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Safety tips for an all-girls houseboat trip in Alleppey. Ensure life jackets are available and be careful on the decks. Send this information to your friend.',
 cap_mg='Girls matramulla Alleppey houseboat yathrayil dhradhikkenda karyangal. Life jacket urappakkuka, boatil dhardhayode nadakkuka. Ee vivaram koottukaarikku ayachu kodukkoo.')

