# honey: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd067', 'newly_married', 'B', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ\nഅബദ്ധം പറ്റാതിരിക്കാൻ', [('A', 'wide', 'ബൈജൂ, പ്രത്യേക കേക്ക് ഒരുക്കാൻ നമ്മൾ ആരോടാണ് പറയേണ്ടത്?'), ('V', 'V', 'ലക്ഷ്മീ, അത് ബോട്ട് നടത്തുന്നവരോട് ചോദിച്ചു ഉറപ്പിക്കേണ്ടേ?'), ('A', 'A', 'അതെ, കിട്ടുന്ന സൗകര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കി മാത്രം യാത്ര പ്ലാൻ ചെയ്യൂ.')],
 'വ്യക്തമായി ചോദിക്കൂ\nയാത്ര സന്തോഷമാക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്രകളിൽ സർപ്രൈസ് കേക്ക് വേണമെങ്കിൽ ബോട്ട് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം. നൽകുന്ന സൗകര്യങ്ങൾ വാട്സാപ്പിൽ ഉറപ്പുവരുത്തുക. നിങ്ങൾ കേക്ക് പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Ask the boat operator in advance if you want a surprise cake. Confirm all details on WhatsApp. Are you planning a surprise?',
 cap_mg='Honeymoon yathrayil surprise cake venamenkil boat operatorod choikkanam. WhatsAppil ellaam urappavukkuka. Ningal cake plan cheythitto?')

duo('hnd068', 'surprise_planner', 'A', 'jetty', 'ബോട്ടിൽ പൂക്കൾ\nഅലങ്കരിക്കാൻ പറ്റുമോ?', [('A', 'wide', 'അജ്മലേ, മുറിയിൽ പ്രത്യേക അലങ്കാരം കിട്ടുമോ എന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, അത് ഓരോ ബോട്ടിലും നൽകുന്ന രീതി വ്യത്യസ്തമല്ലേ?'), ('A', 'A', 'അതെ, ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിച്ച് മെസ്സേജിൽ വാങ്ങണം.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കൂ.')],
 'സംശയങ്ങൾ ചോദിക്കൂ\nലിഖിതമായി വാങ്ങൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='പ്രത്യേക അലങ്കാരങ്ങൾ ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. യാത്രക്ക് മുൻപ് കാര്യങ്ങൾ ചോദിച്ചു വാട്സാപ്പിൽ ഉറപ്പാക്കുക. അലങ്കാരങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en='Special decorations vary by boat. Confirm details via WhatsApp before booking. Do you ask for extras in advance?',
 cap_mg='Special decorations oronnilum maari varum. Yathraykke munp WhatsAppil urappavukkuka. Ningal ithu choikkarundo?')

duo('hnd069', 'nri_couple', 'B', 'sunset', 'സ്പെഷ്യൽ യാത്രകൾ\nപ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ലിജോ, സ്വകാര്യ ബോട്ട് വേണോ അതോ ഷെയറിംഗ് വേണോ?'), ('V', 'V', 'രശ്മീ, നമ്മുടെ ആവശ്യത്തിന് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കണമല്ലോ.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും ബോട്ട് ഉടമയോട് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'നാട്ടിൽ എത്തുന്ന പങ്കാളിക്ക് ഇത് അയച്ചുകൊടുക്കൂ.')],
 'ഗൾഫിലുള്ള പ്രിയപ്പെട്ടവന്\nഇത് അയച്ചു നൽകൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='സ്വകാര്യത ആഗ്രഹിക്കുന്നവർ പ്രൈവറ്റ് ബോട്ടുകൾ തിരഞ്ഞെടുക്കാൻ ശ്രദ്ധിക്കുക. വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങാം. ഗൾഫിലുള്ള നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Choose private boats if you prefer privacy. Confirm all details on WhatsApp. Send this to your partner in the Gulf.',
 cap_mg='Privacy aagrahekkunnavar private boat thiranjedukkuka. WhatsAppil urappavukkuka. Gulfil ullavarkku ithu ayachu kodukku.')

duo('hnd070', 'budget_couple', 'A', 'canal', 'നിശ്ശബ്ദമായ വഴികൾ\nബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'സുനിലേ, ശാന്തമായ സ്ഥലങ്ങളിലൂടെ ബോട്ട് പോകുമോ എന്ന് അറിയണം.'), ('V', 'V', 'പ്രിയേ, പോകുന്ന റൂട്ടും സമയവും മാറ്റമില്ലാത്തതാണോ?'), ('A', 'A', 'ഇവ ഓരോ ദിവസവും മാറാം, മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'സംശയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തമാക്കൂ.')],
 'റൂട്ടുകൾ ചോദിക്കൂ\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ശാന്തമായ കായൽ വഴികളും യാത്ര സമയവും ഓരോ ദിവസവും മാറാം. വിവരങ്ങൾ ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിക്കുക. നിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Cruising routes and quiet spots vary daily. Check details with the operator on WhatsApp. Do you check routes beforehand?',
 cap_mg='Shaanthamaaya vazhiyum samayavum maaraam. Details WhatsAppil choikku. Ningal ithu dhyanikkaarundo?')

duo('hnd071', 'anniversary_couple', 'B', 'veranda', 'രാത്രിയിൽ റൂം\nതണുപ്പുള്ളതായിരിക്കുമോ?', [('A', 'wide', 'ബാലാ, എസി പ്രവർത്തിക്കുന്ന സമയം കൃത്യമായി എപ്പോഴാണ്?'), ('V', 'V', 'ശാന്തേ, അത് എല്ലാ ബോട്ടിലും ഒരുപോലെ ആയിരിക്കുമോ?'), ('A', 'A', 'ഇല്ല, പ്രവർത്തിക്കുന്ന സമയം ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ സമയം എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'കൃത്യമായി ചോദിക്കൂ\nഎസി സമയം അറിയൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='മുറികളിലെ എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്. വാട്സാപ്പിൽ സമയം ഉറപ്പുവരുത്തുക. നിങ്ങൾ സമയം ചോദിക്കാറുണ്ടോ?',
 cap_en='AC timings vary from boat to boat. Always confirm timings on WhatsApp before your trip. Do you verify AC hours?',
 cap_mg='Roomil AC samayam oronnilum maaraam. WhatsAppil samayam urappaakkuka. Ningal samayam choikkarundo?')

duo('hnd072', 'newly_married', 'B', 'balcony', 'ബോട്ടിലെ റൂമുകൾ\nഎല്ലാം ഒന്നുപോലെയാണോ?', [('A', 'wide', 'വിവേക്, ഹണിമൂൺ യാത്രയ്ക്ക് അനുയോജ്യമായ മുറികൾ ഉണ്ടോ?'), ('V', 'V', 'അമ്മൂ, കിടപ്പുമുറിയുടെ വിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കാമല്ലോ.'), ('A', 'A', 'അതെ, ചിത്രങ്ങളും വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'wide', 'ചോദിച്ചു അറിഞ്ഞ ശേഷം മാത്രം തീരുമാനം എടുക്കൂ.')],
 'മുറികൾ മനസ്സിലാക്കൂ\nതിരഞ്ഞെടുപ്പ് നടത്തൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടുകളിലെ കിടപ്പുമുറികളുടെ സൗകര്യങ്ങൾ വ്യത്യസ്തമാണ്. കൃത്യമായ ചിത്രങ്ങളും വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. മുറികൾ നേരത്തെ പരിശോധിക്കാറുണ്ടോ?',
 cap_en='Bedroom layouts vary by boat. Ask for details and photos on WhatsApp before planning. Do you check room details first?',
 cap_mg='Bedrooms oronnilum maaraam. Detailsum photosum WhatsAppil choikku. Ningal room details nokkarundo?')
