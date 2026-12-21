# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd346', 'seafood_lover', 'A', 'jetty', 'ഹൗസ്ബോട്ടിൽ കരിമീൻ ഉറപ്പായും\nകിട്ടുമെന്ന് കരുതുന്നുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ ഉച്ചയ്ക്ക് കരിമീൻ ഫ്രൈ ഉണ്ടാകുമെന്ന് കേട്ടു, അത് ഉറപ്പാണോ?'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ ബോട്ടിലും കരിമീൻ ഉണ്ടാകണമെന്നില്ല, മെനു ഓരോ ബോട്ടിലും മാറാറുണ്ട്.'), ('A', 'A', 'അയ്യോ, അപ്പോൾ കരിമീൻ വേണമെന്ന് എങ്ങനെയാ പറയുക?'), ('V', 'wide', 'ബുക്കിംഗിന് മുൻപ് തന്നെ കരിമീൻ മെനുവിൽ ഉണ്ടോ എന്ന് ചോദിച്ച് ഉറപ്പിക്കണം.'), ('V', 'V', 'വാട്സാപ്പിൽ മെനു ലിസ്റ്റ് അയച്ചു തരാൻ പറയുന്നതാണ് ഏറ്റവും നല്ലത്.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ കരിമീൻ ഉണ്ടെന്ന് എഴുതി തന്നെ വാങ്ങാം.')],
 'മെനു വാട്സാപ്പിൽ\nവാങ്ങി ഉറപ്പിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ ഒരു പ്രധാന വിഭവമാണ്. പക്ഷേ എല്ലാ ബോട്ടിലും ഇത് ഉണ്ടാകണമെന്നില്ല. ബുക്കിംഗിന് മുൻപ് മെനു ചോദിക്കാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Karimeen is a favorite in Alleppey houseboats, but menus vary. Always confirm the menu details on WhatsApp before booking your trip. Do you have a food preference?',
 cap_mg='Houseboat-il Karimeen fry veno? Enkil booking-nu munpu menu chodikkanam. WhatsApp-il menu chodichu urappikkaam. Food preferences comment cheyyoo.')

duo('fdd347', 'kids_food', 'B', 'kitchen', 'കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം\nബോട്ടിൽ കിട്ടാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'രാജേഷേ, ഞങ്ങളുടെ കൂടെ ചെറിയ കുട്ടികളുണ്ട്, അവർക്ക് എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, കുട്ടികൾക്കായി എരിവ് കുറഞ്ഞ വിഭവങ്ങൾ പ്രത്യേകം തയ്യാറാക്കി തരാൻ ആവശ്യപ്പെടാം.'), ('A', 'A', 'അവർക്ക് പ്രത്യേകമായി എന്തെങ്കിലും ഡിഷ് വേണമെങ്കിൽ അത് കിട്ടുമോ?'), ('V', 'wide', 'അക്കാര്യം നേരത്തെ പറയണം, ഓരോ ബോട്ടിലും കുട്ടികൾക്കുള്ള മെനു വ്യത്യാസപ്പെടും.'), ('V', 'V', 'എന്തൊക്കെ വിഭവങ്ങൾ കിട്ടും എന്നത് വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ചോദിക്കണം.'), ('A', 'wide', 'ശരി, എങ്കിൽ കുട്ടികൾക്ക് പറ്റിയ ഫുഡ് ഉണ്ടെന്ന് ഉറപ്പിച്ചിട്ട് ബുക്ക് ചെയ്യാം.')],
 'കുട്ടികളുടെ മെനു\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ ഭക്ഷണത്തിന്റെ കാര്യം പ്രത്യേകം ശ്രദ്ധിക്കണം. എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെന്ന് ബുക്കിംഗിന് മുൻപ് തന്നെ പറയുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en="Traveling with kids to Alleppey? You can request mild, non-spicy food on the houseboat. Always confirm the kids' menu via WhatsApp before booking. Any questions?",
 cap_mg='Kuttikalkku erivu kuranja food kittumo? Houseboat book cheyyumbol menu chodikkanam. WhatsApp-il ee karyam urappikkaam. Kuttikalude food-ine patti enthanu samshayam?')

duo('fdd348', 'special_diet', 'B', 'veranda', 'ഭക്ഷണ അലർജി ഉള്ളവർക്ക്\nബോട്ടിൽ സുരക്ഷിതമായി കഴിക്കാമോ?', [('A', 'wide', 'ബാലാ, എനിക്ക് ചില ഭക്ഷണങ്ങളോട് അലർജി ഉണ്ട്, ഹൗസ്ബോട്ടിൽ അത് പ്രശ്നമാകുമോ?'), ('V', 'V', 'ശാന്തേ, നിങ്ങളുടെ ഡയറ്റ് ആവശ്യങ്ങൾ നേരത്തെ പറഞ്ഞാൽ അതിനനുസരിച്ച് ഭക്ഷണം കിട്ടും.'), ('A', 'A', 'അപ്പോൾ എനിക്ക് ആവശ്യമുള്ള ഡിഷ് മാത്രം അവർ ഉണ്ടാക്കി തരുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ട് ഓപ്പറേറ്ററും നൽകുന്ന മെനു വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'അതുകൊണ്ട് നിങ്ങളുടെ അലർജി കാര്യങ്ങൾ വാട്സാപ്പിൽ പറഞ്ഞ് ഉറപ്പ് വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, എഴുതി വാങ്ങിയാൽ പേടിക്കാതെ ഭക്ഷണം കഴിക്കാമല്ലോ.')],
 'അലർജി ഉണ്ടെങ്കിൽ\nനേരത്തെ അറിയിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഭക്ഷണ അലർജി ഉള്ളവർ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അക്കാര്യം പ്രത്യേകം പറയണം. ഓരോ ബോട്ടിലെയും മെനു വ്യത്യസ്തമായിരിക്കും. നിങ്ങളുടെ ഡയറ്റ് ആവശ്യങ്ങൾ നേരത്തെ അറിയിക്കൂ.',
 cap_en='If you have food allergies, inform the houseboat operator in advance. Menus vary across boats, so get your requirements confirmed on WhatsApp. Do you have specific diet needs?',
 cap_mg='Food allergy ullavar houseboat-il enthu cheyyum? Booking samayathu thasne parayanam. WhatsApp-il kooduthal vivarangal chodikkoo. Ningalkku allergy undo?')

duo('fdd349', 'first_kerala_meal', 'B', 'homestay', 'ഹൗസ്ബോട്ടിൽ ഏതൊക്കെ നേരത്തെ\nഭക്ഷണമാണ് പാക്കേജിൽ ഉള്ളത്?', [('A', 'wide', 'ജോമോനേ, ഹൗസ്ബോട്ടിൽ ഉച്ചഭക്ഷണം മാത്രമാണോ അതോ രാത്രിയും കിട്ടുമോ?'), ('V', 'V', 'ടീനേ, നിങ്ങൾ ബുക്ക് ചെയ്യുന്ന ട്രിപ്പിന് അനുസരിച്ച് ഭക്ഷണത്തിന്റെ എണ്ണം മാറും.'), ('A', 'A', 'അപ്പോൾ ഏതൊക്കെ നേരത്തെ ഫുഡ് ഉണ്ടെന്ന് എങ്ങനെ അറിയാൻ പറ്റും?'), ('V', 'wide', 'ഡേ ക്രൂയിസ് ആണോ സ്റ്റേ ആണോ എന്നതിനനുസരിച്ച് മെനുവും സമയവും മാറും.'), ('V', 'V', 'അതുകൊണ്ട് ഭക്ഷണത്തിന്റെ ലിസ്റ്റും സമയവും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അത് നല്ലതാണ്, എങ്കിൽ ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ കൺഫ്യൂഷൻ ഉണ്ടാവില്ല.')],
 'ഭക്ഷണത്തിന്റെ സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഏതൊക്കെ നേരത്തെ ഭക്ഷണം കിട്ടുമെന്ന് മുൻകൂട്ടി അറിയണം. ഡേ ക്രൂയിസിനും സ്റ്റേയ്ക്കും മെനു വ്യത്യസ്തമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Check which meals are included in your houseboat trip before booking. Menus and timings change based on the cruise type. Get the details on WhatsApp. Ready for a trip?',
 cap_mg='Houseboat-il ethokke nerathe food kittum? Day cruise-num stay-kum vithyasamundakum. WhatsApp-il details chodichu urappikkaam. Food-ine patti enthanu samshayam?')

duo('fdd350', 'seafood_lover', 'B', 'beach', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടമുള്ളവർ\nഈ കാര്യം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ കൊഞ്ചും ഞണ്ടും ഒക്കെ മെനുവിൽ ഉണ്ടാകുമോ?'), ('V', 'V', 'ദിവ്യേ, സാധാരണ മെനുവിൽ ഇവ ഉണ്ടാകില്ല, പക്ഷേ പ്രത്യേകം ആവശ്യപ്പെടാൻ പറ്റും.'), ('A', 'A', 'അപ്പോൾ ഇതിനായി നമ്മൾ നേരത്തെ ആരോടെങ്കിലും പറയണോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും ഇത്തരം എക്സ്ട്രാ വിഭവങ്ങൾ കിട്ടുന്ന രീതി വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'എന്തൊക്കെ സ്പെഷ്യൽ ഡിഷ് കിട്ടും എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ശരി, എങ്കിൽ ഈ വീഡിയോ എന്റെ സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'കടൽ വിഭവങ്ങൾ വേണോ?\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ സ്പെഷ്യൽ സീഫുഡ് വേണമെന്നുണ്ടെങ്കിൽ അത് മുൻകൂട്ടി അറിയിക്കണം. മെനുവിൽ എന്തൊക്കെ ഉണ്ടെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. ഈ വീഡിയോ സീഫുഡ് ഇഷ്ടമുള്ള സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Love seafood? Special dishes like prawns or crabs might not be in the standard menu. Ask your boat operator via WhatsApp in advance. Send this to a seafood lover!',
 cap_mg='Seafood ishtamulla suhruthinu ithu ayachu kodukkoo. Houseboat-il prawns-um crab-um venamenkil nerathe parayanam. WhatsApp-il menu chodichu urappikkaam. Send this to a friend!')
