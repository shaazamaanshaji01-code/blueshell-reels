# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd177', 'avoid_surprises', 'A', 'houseboat', 'രാത്രി ഹൗസ്ബോട്ട് ഓടുമോ?\nഇല്ല: ഇതാണ് സത്യം', [('A', 'wide', 'ബൈജൂ, അല്ലേപ്പിയിൽ രാത്രി ഫുൾ കായലിലൂടെ കപ്പൽ പോലെ ബോട്ട് ഓടുമെന്നാണല്ലോ കേട്ടത്.'), ('V', 'V', 'ലക്ഷ്മീ, അല്ല, വൈകുന്നേരം ആകുമ്പോൾ കായൽ തീരത്ത് ബോട്ട് ഒതുക്കി നിർത്തുകയാണ് പതിവ്.'), ('A', 'A', 'അതെന്താ രാത്രി ഓടിക്കാത്തത്? കായൽ കാണാൻ പറ്റില്ലേ?'), ('V', 'wide', 'രാത്രി മീൻപിടുത്തക്കാർ വല വിരിക്കുന്നത് കൊണ്ട് ബോട്ട് ഓടിക്കാൻ പാടില്ല എന്നാണ് നിയമം.'), ('V', 'V', 'ബോട്ട് എവിടെയാണ് നിർത്തുന്നതെന്നും യാത്ര തീരുന്ന സമയവും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, നേരത്തെ അറിഞ്ഞാൽ വൈകുന്നേരം മറ്റ് പരിപാടികൾ പ്ലാൻ ചെയ്യാമല്ലോ.')],
 'യാത്ര സമയം മുൻപേ\nചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='അല്ലേപ്പി ഹൗസ്ബോട്ട് യാത്രയിൽ രാത്രി മുഴുവൻ ബോട്ട് ഓടുമെന്ന് വിചാരിക്കരുത്. വൈകുന്നേരം ബോട്ട് എവിടെയാണ് പാർക്ക് ചെയ്യുന്നത് എന്ന് ബുക്കിംഗിന് മുൻപ് ചോദിക്കണം. നിങ്ങളുടെ പ്ലാനുകൾ അതനുസരിച്ച് മാറ്റാൻ ഇത് സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവർക്കും ഷെയർ ചെയ്യൂ.',
 cap_en='Common doubt: do houseboats cruise all night in Alleppey? No, they anchor in the evening as per rules. Ask about the parking location and cruise timings before booking. Share this with your travel partners.',
 cap_mg='Alleppey houseboat rathri odumo? Illa, vykunneram park cheyum. Booking-nu munpu timing chodichu manassilakkuka. Share this with your friends.')

duo('ckd179', 'far_away_booker', 'A', 'office', 'ബോട്ട് കാണാതെ അഡ്വാൻസ് നൽകല്ലേ!\nഈ വീഡിയോ ചോദിക്കൂ', [('A', 'wide', 'രാഹുലേ, ഫോട്ടോ കണ്ട് ഒരു ബോട്ട് ഇഷ്ടപ്പെട്ടു, അഡ്വാൻസ് അയക്കാൻ പോവുകയാണ്.'), ('V', 'V', 'നേഹേ, പഴയ ഫോട്ടോകൾ കണ്ട് മാത്രം അഡ്വാൻസ് നൽകുന്നത് അബദ്ധമാണ്.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ബോട്ടിന്റെ ഇപ്പോഴത്തെ അവസ്ഥ അറിയുന്നത്?'), ('V', 'wide', 'ബോട്ടിന്റെ പേരും ഇപ്പോഴത്തെ അവസ്ഥയും കാണിക്കുന്ന റീസന്റ് വീഡിയോ ചോദിക്കണം.'), ('V', 'V', 'ബാത്റൂമും ബെഡ്റൂമും വൃത്തിയുള്ളതാണോ എന്ന് ആ വീഡിയോയിൽ നോക്കി ഉറപ്പിക്കുക.'), ('A', 'wide', 'ശരിയാണ്, ഇപ്പോൾ എടുത്ത വീഡിയോ കണ്ടിട്ട് ബാക്കി കാര്യം തീരുമാനിക്കാം.')],
 'പുതിയ വീഡിയോ കണ്ട് മാത്രം\nതീരുമാനമെടുക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='അല്ലേപ്പിയിൽ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ വെറും ഫോട്ടോ മാത്രം വിശ്വസിക്കരുത്. ബോട്ടിന്റെ ഇപ്പോഴത്തെ അവസ്ഥ കാണിക്കുന്ന ഒരു വീഡിയോ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. വൃത്തിയും സൗകര്യങ്ങളും ഉറപ്പാക്കിയ ശേഷം മാത്രം അഡ്വാൻസ് നൽകുക.',
 cap_en="Don't book an Alleppey houseboat just by looking at old photos. Always ask for a recent video of the boat, including bedrooms and bathrooms. Verify the condition before paying any advance.",
 cap_mg='Boat photo mathram kandu advance kodukkaruthu. Recent video chodichu vangi vrithi urappu varuthuka. Share this tip with your friends planning a trip.')

duo('ckd180', 'big_group_booking', 'A', 'veranda', 'പ്രൈവറ്റ് ബോട്ട് വേണോ?\nഇത് എഴുതി വാങ്ങണം', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ ഒരു വലിയ ഗ്രൂപ്പാണ്, വേറെ ആരെങ്കിലും ബോട്ടിൽ ഉണ്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമായിട്ടുള്ള പ്രൈവറ്റ് ബോട്ടാണോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'ചിലപ്പോൾ ഷെയറിങ് ബോട്ടുകൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, അതുകൊണ്ട് മുഴുവൻ ബോട്ടും നിങ്ങൾക്ക് മാത്രമാണെന്ന് ഉറപ്പുവരുത്തുക.'), ('V', 'V', 'എത്ര ബെഡ്റൂം ഉണ്ടെന്നും എത്ര പേർക്ക് താമസിക്കാമെന്നും എഴുതി വാങ്ങണം.'), ('A', 'wide', 'അത് നിർബന്ധമാണ്, അല്ലെങ്കിൽ ഗ്രൂപ്പിന് പ്രൈവസിയും സൗകര്യവും കുറയും.')],
 'പ്രൈവറ്റ് ബോട്ടാണോ എന്ന്\nഉറപ്പിക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമായി ഒരു പ്രൈവറ്റ് ബോട്ട് വേണമെങ്കിൽ അത് നേരത്തെ തന്നെ ഉറപ്പാക്കണം. ബെഡ്റൂമുകളുടെ എണ്ണവും മാക്സിമം ആളുകളുടെ പരിധിയും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. യാത്ര സുഖകരമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Planning a group trip to Alleppey? Confirm in writing whether the houseboat is private for your group. Ask about the number of bedrooms and guest limits to avoid confusion later.',
 cap_mg='Group trip pokumbol private boat aano ennu urappikkanam. Bedrooms ethra undennu munbe chodikkuka. Share this with your travel group.')

duo('ckd181', 'burned_before', 'B', 'jetty', 'അഡ്വാൻസ് കൊടുത്താൽ\nറിസീറ്റ് ചോദിക്കണം', [('A', 'wide', 'അജ്മലേ, ഞാൻ ഓൺലൈനിൽ ഒരാൾക്ക് അഡ്വാൻസ് അയച്ചു, ഇനി എന്ത് ചെയ്യണം?'), ('V', 'V', 'ഫാത്തിമാ, അയച്ച തുകയുടെ പേയ്മെന്റ് റിസീറ്റ് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങിയോ?'), ('A', 'A', 'ഇല്ല, സ്ക്രീൻഷോട്ട് മാത്രം മതിയല്ലോ എന്നാണ് കരുതിയത്.'), ('V', 'wide', 'അത പോരാ, ആർക്കാണ് പണം നൽകിയതെന്നും ബാക്കി തുക എത്രയാണെന്നും റിസീറ്റിൽ വേണം.'), ('V', 'V', 'ബോർഡിംഗ് പോയിന്റും കോൺടാക്ട് പേഴ്സണെയും ഇതിനൊപ്പം ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, തെളിവായി ഒരു റിസീറ്റ് കയ്യിൽ ഉണ്ടെങ്കിൽ പേടി വേണ്ടല്ലോ.')],
 'പേയ്മെന്റ് റിസീറ്റ്\nവാങ്ങാൻ മറക്കരുത്', topics.CTAS['check'][0], theme='crm',
 cap_ml='അല്ലേപ്പി ഹൗസ്ബോട്ട് ബുക്കിംഗിന് അഡ്വാൻസ് നൽകുമ്പോൾ ഔദ്യോഗികമായ ഒരു റിസീറ്റ് ചോദിച്ചു വാങ്ങുക. ബാക്കി നൽകാനുള്ള തുകയും ബോർഡിംഗ് വിവരങ്ങളും അതിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. സുരക്ഷിതമായ യാത്രയ്ക്ക് ഇത് അത്യാവശ്യമാണ്.',
 cap_en='Always ask for a payment receipt after paying the advance for your houseboat. Ensure it mentions the balance amount and boarding details. Keep a record of your transaction on WhatsApp.',
 cap_mg='Advance koduthal receipt chodichu vanguka. Balance amount athil undennu urappu varuthuka. Share this with someone planning a trip.')

duo('ckd182', 'night_halt_first_timer', 'B', 'balcony', 'മഴ വന്നാൽ യാത്ര നടക്കുമോ?\nക്യാൻസലേഷൻ റൂൾ നോക്കൂ', [('A', 'wide', 'വിവേക്, യാത്ര ദിവസം നല്ല മഴ വന്നാൽ ബുക്കിംഗ് ക്യാൻസൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, അത് ഓരോ ബോട്ടിന്റെയും ക്യാൻസലേഷൻ പോളിസി അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'പണം തിരികെ കിട്ടുമോ അതോ മറ്റൊരു ദിവസം യാത്ര ചെയ്യാമോ?'), ('V', 'wide', 'മഴയോ മറ്റ് കാരണങ്ങളോ വന്നാൽ റീഫണ്ട് ഉണ്ടോ എന്ന് മുൻപേ ചോദിക്കണം.'), ('V', 'V', 'ഇക്കാര്യങ്ങളെല്ലാം ബുക്കിംഗ് സമയത്ത് തന്നെ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'അത് നല്ലതാണ്, വെറുതെ പണം നഷ്ടപ്പെടുന്നത് ഒഴിവാക്കാമല്ലോ.')],
 'റീഫണ്ട് നിയമങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='അല്ലേപ്പി യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ മഴയോ മറ്റ് തടസ്സങ്ങളോ വന്നാൽ എന്ത് ചെയ്യുമെന്ന് നേരത്തെ അറിയണം. ക്യാൻസലേഷൻ റൂളുകൾ ചോദിച്ചു മനസ്സിലാക്കിയ ശേഷം മാത്രം ബുക്ക് ചെയ്യുക. മുൻകരുതൽ എടുക്കുന്നത് എപ്പോഴും നല്ലതാണ്.',
 cap_en='Check the cancellation and refund rules before booking your Alleppey trip. Ask what happens in case of heavy rain or unexpected issues. Get these terms in writing on WhatsApp.',
 cap_mg='Mazha vannal refund undo? Cancellation rules booking-nu munpu chodichu manassilakkuka. WhatsApp-il message ayi vangi vekkuka.')
