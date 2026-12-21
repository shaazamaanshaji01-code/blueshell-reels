# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd383', 'first_kerala_meal', 'A', 'houseboat', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ ഭക്ഷണം കിട്ടും?\nഅറിയേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ട് യാത്രയിൽ സാധാരണ എന്തൊക്കെ ഭക്ഷണമാണ് വിളമ്പാറുള്ളത്?'), ('V', 'V', 'ലക്ഷ്മീ, പൊതുവെ കേരള ഊണാണ് ലഭിക്കുക. ചോറ്, മീൻ കറി, തോരൻ എന്നിവ ഉണ്ടാകും.'), ('A', 'A', 'ഇത് എല്ലാ ബോട്ടിലും ഒരുപോലെയാണോ വരുന്നത്?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും. അത് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'ഏതൊക്കെ നേരത്തെ ഭക്ഷണം കിട്ടുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ശരിയാണ്, മെനു നേരത്തെ ചോദിക്കുന്നത് ആശയക്കുഴപ്പം ഒഴിവാക്കും.')],
 'ഭക്ഷണ മെനു മുൻകൂട്ടി ചോദിക്കുക\nവാട്സാപ്പിൽ എഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ആദ്യമായി ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ പോകുന്നവർക്ക് അവിടുത്തെ ഭക്ഷണത്തെക്കുറിച്ച് സംശയമുണ്ടാകും. ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് മെനു ചോദിക്കാൻ മറക്കരുത്. നിങ്ങൾക്ക് എന്തെങ്കിലും പ്രത്യേക താല്പര്യമുണ്ടോ?',
 cap_en='Planning your first Alleppey houseboat trip? Menus vary by boat and often feature traditional Kerala meals. Always ask for the specific menu details in writing before booking. What is your favorite Kerala dish?',
 cap_mg='Houseboat-il food enthokke kittum ennu chodikkanam. Oro boat-ilum menu vyathyasam aayirikkum. Booking-nu munpu menu WhatsApp-il chodichu urappu varuthuka. Ningalkku Kerala meals ishtamaano?')

duo('fdd384', 'seafood_lover', 'A', 'jetty', 'ഹൗസ്ബോട്ടിൽ കരിമീൻ കിട്ടുമോ?\nഇതൊന്ന് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ ഫ്രൈ കഴിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, പല ബോട്ടുകളിലും കരിമീൻ വിളമ്പാറുണ്ട്, പക്ഷേ എല്ലായിടത്തും ഉണ്ടാകണമെന്നില്ല.'), ('A', 'A', 'അത് ഉറപ്പിക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്ത് കരിമീൻ മെനുവിൽ ഉണ്ടോ എന്ന് പ്രത്യേകം ചോദിക്കണം.'), ('V', 'V', 'ലഭ്യത അനുസരിച്ചേ ഇത് നൽകാൻ കഴിയൂ എന്ന് ഓപ്പറേറ്റർമാർ പറയാറുണ്ട്.'), ('A', 'wide', 'അപ്പോൾ മെനു വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുന്നതാണ് ബുദ്ധി.')],
 'കരിമീൻ ഉണ്ടോ എന്ന്\nനേരത്തെ ചോദിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിലെ ഹൗസ്ബോട്ടിൽ കരിമീൻ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? എല്ലാ ബോട്ടിലും ഇത് നിർബന്ധമില്ല. അതുകൊണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ മെനുവിൽ കരിമീൻ ഉണ്ടോ എന്ന് ചോദിച്ചു ഉറപ്പാക്കുക. കരിമീൻ ഇഷ്ടമുള്ളവർ ഉണ്ടോ?',
 cap_en="Want to try Karimeen on your Alleppey houseboat trip? It's a local favorite but not guaranteed on every boat. Make sure to ask about the menu during booking. Do you like pearl spot fish?",
 cap_mg='Houseboat-il Karimeen kittumo ennu pala perum chodikkarundu. Ella boat-ilum ithu nirbandham illa. So, booking samayathu menu chodichu urappu varuthuka. Karimeen fry ishtamulla koottukaarkku share cheyyu.')

duo('fdd387', 'special_diet', 'B', 'office', 'ഭക്ഷണ അലർജി ഉണ്ടോ?\nഹൗസ്ബോട്ടിൽ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'രാഹുലേ, എനിക്ക് ചില ഭക്ഷണങ്ങളോട് അലർജി ഉണ്ട്, ബോട്ടിൽ ഇത് പ്രശ്നമാകുമോ?'), ('V', 'V', 'നേഹേ, അലർജിയുള്ള കാര്യങ്ങൾ ബുക്കിംഗ് സമയത്ത് കൃത്യമായി അറിയിക്കണം.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് പറയേണ്ടത്?'), ('V', 'wide', 'ഏതൊക്കെ സാധനങ്ങൾ ഒഴിവാക്കണമെന്ന് വാട്സാപ്പിൽ വ്യക്തമായി നൽകുക.'), ('V', 'V', 'നിങ്ങളുടെ പ്രത്യേക ഡയറ്റ് ആവശ്യങ്ങൾ അവർക്ക് മുൻകൂട്ടി പ്ലാൻ ചെയ്യാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷിതമായ യാത്രയ്ക്ക് ഇത് നേരത്തെ പറയുന്നതാണ് നല്ലത്.')],
 'അലർജി വിവരങ്ങൾ\nലിഖിതമായി നൽകുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജിയുള്ളവർ ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രത്യേക ശ്രദ്ധ നൽകണം. നിങ്ങളുടെ ഡയറ്റ് ആവശ്യങ്ങൾ ബുക്കിംഗ് സമയത്ത് തന്നെ അറിയിക്കുക. സുരക്ഷിതമായ ഭക്ഷണത്തിനായി ഇത് അത്യാവശ്യമാണ്. നിങ്ങൾക്കും അലർജി ഉണ്ടോ?',
 cap_en='Have food allergies? Inform your houseboat operator during booking. Clearly state what ingredients to avoid to ensure a safe and enjoyable meal. Do you have any specific dietary needs?',
 cap_mg='Food allergy ullavar booking samayathu athu vyakthamayi parayanam. Allergy ulla sadhanangal ozhivakkan parayunnathaanu nallathu. Safe aayi food kazhikkan ithu shradhikku.')
