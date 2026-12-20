# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld264', 'out_of_state', 'A', 'railway', 'തമിഴ്നാട് കർണാടകയിൽ നിന്ന്\nവരുന്നവർ പ്ലാൻ ചെയ്യേണ്ടത് എങ്ങനെ?', [('A', 'wide', 'ദിനേശേ, തമിഴ്നാട്ടിൽ നിന്ന് ട്രെയിനിൽ വരുന്നവർക്ക് എങ്ങനെയാണ് ആലപ്പുഴ പ്ലാൻ ചെയ്യേണ്ടത്?'), ('V', 'V', 'ഷീബേ, ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷൻ ഉണ്ട്, അവിടുന്ന് ജെട്ടിയിലേക്ക് അധികം ദൂരമില്ല.'), ('A', 'A', 'ട്രെയിൻ സമയം മാറിയാൽ ബോട്ട് കിട്ടാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'wide', 'അതുകൊണ്ട് ചെക്ക് ഇൻ സമയം വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു വാങ്ങി യാത്ര പ്ലാൻ ചെയ്യണം.'), ('V', 'V', 'ഭക്ഷണത്തിന്റെ മെനുവും ബെഡ്റൂം സൗകര്യവും ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'അതൊക്കെ വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുന്നത് തന്നെയാവും നല്ലത്.')],
 'യാത്ര ഉറപ്പിക്കുന്നതിന് മുൻപ്\nവിവരങ്ങൾ വാട്ട്സ്ആപ്പിൽ ചോദിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='തമിഴ്നാട് കർണാടക ഭാഗങ്ങളിൽ നിന്ന് വരുന്നവർക്ക് ട്രെയിൻ മാർഗ്ഗം ആലപ്പുഴയിൽ എത്താം. സമയം മുൻകൂട്ടി ഉറപ്പാക്കുക. കൂടുതൽ വിവരങ്ങൾക്കായി മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Travelers from TN and KA can easily reach Alleppey by train. Confirm timings in writing before you arrive. Message for info.',
 cap_mg='Tamil Nadu, Karnataka ninnu varunnavarku train vazhi Alleppey ethlam. Timings nerathe urappikkaam. Kooduthal ariyan message cheyyu.')

duo('pld265', 'train_arrival', 'B', 'jetty', 'ട്രെയിൻ വൈകിയാൽ ബോട്ട് യാത്ര\nമുടങ്ങുമോ? ഇത് അറിഞ്ഞിരിക്കണം', [('A', 'wide', 'അജ്മലേ, ട്രെയിൻ ലേറ്റ് ആയാൽ ആലപ്പുഴയിലെ ബോട്ട് യാത്ര പ്ലാൻ തെറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ട് പുറപ്പെടാൻ നിശ്ചിത സമയമുണ്ട്, അത് കഴിഞ്ഞാൽ ക്രൂയിസിംഗ് സമയം കുറയും.'), ('A', 'A', 'അപ്പോൾ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ടിക്കറ്റ് എടുക്കുന്നതിന് മുൻപ് തന്നെ ചെക്ക് ഔട്ട് സമയം വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'ലഗേജ് വെക്കാൻ സൗകര്യമുണ്ടോ എന്നും നേരത്തെ ചോദിക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, സമയം എഴുതി ചോദിച്ചു വാങ്ങുന്നത് പ്ലാൻ ചെയ്യാൻ സഹായിക്കും.')],
 'ചെക്ക് ഔട്ട് സമയം\nനേരത്തെ ചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ട്രെയിൻ വൈകിയാൽ ബോട്ട് യാത്രയെ ബാധിക്കാം. സമയക്രമം കൃത്യമായി ചോദിച്ചു ഉറപ്പിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Train delays can affect your houseboat trip. Always confirm the check-out times beforehand. Comment PLAN for details.',
 cap_mg='Train vaikiyal boat yathraye baadhikkum. Timings correct aayi chodikkanam. Kooduthal ariyan PLAN ennu comment cheyyu.')

duo('pld266', 'nri_family', 'B', 'balcony', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nബോട്ട് പ്ലാൻ ചെയ്യേണ്ടത് എങ്ങനെ?', [('A', 'wide', 'വിവേക്, നാട്ടിൽ എത്തുമ്പോൾ കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ടിൽ പോകണം, എവിടെ തുടങ്ങണം?'), ('V', 'V', 'അമ്മൂ, ആദ്യം എത്ര പേർ ഉണ്ടെന്ന് നോക്കി ബെഡ്റൂമുകളുടെ എണ്ണം ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും ഒരേ സൗകര്യങ്ങൾ ആയിരിക്കില്ലേ?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിലും ഗസ്റ്റ് ലിമിറ്റും ഭക്ഷണ രീതിയും മാറും.'), ('V', 'V', 'എസി വർക്ക് ചെയ്യുന്ന സമയം വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കാൻ മറക്കരുത്.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഗൾഫിൽ ഇരുന്നു തന്നെ വാട്ട്സ്ആപ്പ് വഴി ചോദിച്ചു പ്ലാൻ ചെയ്യാം.')],
 'ഗൾഫിലുള്ള പ്രിയപ്പെട്ടവർക്ക്\nഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുന്നവർ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. നാട്ടിലേക്ക് വരുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an Alleppey trip during your vacation? Keep these points in mind. Send this to a friend coming home from the Gulf.',
 cap_mg='Gulf-il ninnu varunnavar Alleppey plan cheyyumpol ithu sradhikkuka. Naattilekk varunna koottukaaranu ithu ayachu kodukku.')

duo('pld267', 'multi_day_kerala', 'B', 'beach', 'ആലപ്പുഴയിൽ എത്തിയ ശേഷം\nറൂട്ട് ചോദിക്കുന്നത് എന്തിനാണ്?', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ കയറിയാൽ എല്ലാ ബോട്ടും ഒരേ സ്ഥലത്തുകൂടിയാണോ പോകുന്നത്?'), ('V', 'V', 'ദിവ്യേ, അല്ല, ഓരോ ബോട്ടിനും സഞ്ചരിക്കുന്ന റൂട്ട് വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'അത് നേരത്തെ അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് തന്നെ ഏത് റൂട്ടിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിക്കണം.'), ('V', 'V', 'ക്രൂയിസിംഗ് സമയം എത്ര മണിക്കൂർ ഉണ്ടെന്നും വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'റൂട്ട് നേരത്തെ അറിഞ്ഞാൽ കാണാൻ പറ്റുന്ന സ്ഥലങ്ങളെക്കുറിച്ച് ധാരണ കിട്ടും.')],
 'സഞ്ചരിക്കുന്ന റൂട്ട്\nനേരത്തെ ചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയുടെ റൂട്ട് ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടും. ബുക്കിംഗിന് മുൻപ് റൂട്ട് ചോദിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Houseboat routes vary from boat to boat. Always ask about the route before booking. Comment PLAN for more details.',
 cap_mg='Houseboat route oro boat-inum different aayirikkum. Booking-nu munpu route chodikkanam. Kooduthal ariyan PLAN ennu comment cheyyu.')

