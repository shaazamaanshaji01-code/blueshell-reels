# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd001', 'seafood_lover', 'B', 'houseboat', 'കരിമീൻ ഫ്രൈ എല്ലാ\nബോട്ടിലും കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, വീട്ടിൽ വച്ച് കരിമീൻ കിട്ടുമെന്ന് വിചാരിച്ചു.'), ('V', 'V', 'ലക്ഷ്മീ, മെനുവിൽ കരിമീൻ ഉണ്ടോ എന്ന് ചോദിച്ചില്ലേ?'), ('A', 'A', 'ഓരോ ബോട്ടിലെയും മെനു വരിയായിരിക്കും.'), ('V', 'wide', 'വരുന്നതിന് മുൻപ് വാട്ട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കണം.')],
 'മെനു മുൻകൂട്ടി ചോദിച്ച്\nഎഴുതി വാങ്ങൂ.', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്\u200cബോട്ട് യാത്രകളിൽ ഭക്ഷണം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. കരിമീൻ അല്ലെങ്കിൽ പ്രത്യേക വിഭവങ്ങൾ വേണമെങ്കിൽ മുൻകൂട്ടി ചോദിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Food menus vary on each houseboat trip. If you prefer specific items like Karimeen, always confirm before booking. Comment below for details.',
 cap_mg='Houseboat yatrakalil bhakshanam oro boatilum vyathyasthamayirikkum. Karimeen venamenkil munkootti chodikkanam. Samsayangalkku comment cheyyoo.')

duo('fdd003', 'kids_food', 'A', 'canal', 'കുട്ടികൾക്കുള്ള ഭക്ഷണം\nബോട്ടിൽ ലഭിക്കുമോ?', [('A', 'wide', 'സുനിലേ, കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'പ്രിയേ, ബോട്ടിലെ മെനുവിൽ കുട്ടികൾക്ക് മാറ്റം വരുത്താമോ?'), ('A', 'A', 'ചില ബോട്ടുകളിൽ കുട്ടികൾക്കുള്ള ഭക്ഷണം നൽകും.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഇത് ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nമുൻകൂട്ടി ചോദിക്കൂ.', topics.CTAS['food'][0], theme='new',
 cap_ml='കുട്ടികൾക്ക് ആവശ്യമായ എരിവില്ലാത്ത ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം. യാത്ര സുഗമമാക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Ensure you check if kid-friendly, non-spicy meals are available on the boat beforehand. Getting details in writing helps. Comment for details.',
 cap_mg='Kuttikalkku aavashyamaya erivillatha bhakshanam boatil kittumo enn munkootti chodikkanam. Yatra sugamamakkan ithu sahayikkum. Kooduthal vivarangalkku comment cheyyoo.')

duo('fdd004', 'special_diet', 'B', 'balcony', 'അലർജിയുള്ളവർക്ക് ബോട്ടിൽ\nപ്രത്യേക ഭക്ഷണമുണ്ടോ?', [('A', 'wide', 'വിവേക്, എനിക്ക് ചില ഭക്ഷണങ്ങളോട് അലർജിയുണ്ട്.'), ('V', 'V', 'അമ്മൂ, അത് ബോട്ടുകാരോട് നേരത്തെ പറഞ്ഞോ?'), ('A', 'A', 'പ്രത്യേക ഡയറ്റ് ഉള്ളവർ അത് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'അവർക്ക് അനുയോജ്യമായ മെനു കിട്ടാൻ സഹായിക്കും.')],
 'പ്രത്യേക ഡയറ്റ്\nനേരത്തെ അറിയിക്കൂ.', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഭക്ഷണ അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉള്ളവർ യാത്രയ്ക്ക് മുൻപ് ബോട്ടിൽ അറിയിക്കുക. വാട്ട്സാപ്പിൽ മെനു സ്ഥിരീകരിക്കുന്നത് നല്ലതാണ്. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ ഷെയർ ചെയ്യൂ.',
 cap_en='If you have dietary restrictions or food allergies, inform the boat operator in advance. Always get written menu confirmation. Share your thoughts.',
 cap_mg='Bhakshana allergyo prathyeka diet-o ullavar yatraykku munp boatil ariyikkuka. WhatsAppil menu sthireekarakkunnathu nallathanu. Abhiprayangal share cheyyoo.')

duo('fdd005', 'first_kerala_meal', 'B', 'classroom', 'ഹൗസ്\u200cബോട്ടിലെ ഭക്ഷണം\nഎല്ലായിടത്തും ഒരേപോലെയാണോ?', [('A', 'wide', 'ആദർശേ, എല്ലാ ബോട്ടിലും ഒരേ കേരള ഊണ് ആണോ കിട്ടുക?'), ('V', 'V', 'നിമ്മീ, അല്ല, മെനു ബോട്ടുകൾ അനുസരിച്ച് മാറും.'), ('A', 'A', 'ചിലയിടത്ത് മീൻ കറിയും മറ്റ് വിഭവങ്ങളും ഉണ്ടാകും.'), ('V', 'wide', 'ഉൾപ്പെടുത്തിയ വിഭവങ്ങൾ വാട്ട്സാപ്പിൽ ചോദിക്കൂ.')],
 'മെനു വിഭവങ്ങൾ\nചോദിച്ച് അറിയൂ.', topics.CTAS['food'][0], theme='new',
 cap_ml='ഹൗസ്\u200cബോട്ടുകളിൽ നൽകുന്ന ഭക്ഷണം ഓരോ ബോട്ടിലും ദിവസത്തിലും വ്യത്യാസപ്പെടാം. ഏതൊക്കെ വിഭവങ്ങൾ ഉണ്ടെന്ന് നേരത്തെ ചോദിക്കുക. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Houseboat menus vary depending on the boat and day. Confirm the included dishes before your trip. Comment below if you need more tips.',
 cap_mg='Houseboatukalil nalkunna bhakshanam oro boatilum divasathilum vyathyasappadam. Eyathokke vibhavangal undennu nerathe chodikkuka. Samsayangalkku comment cheyyoo.')

duo('fdd006', 'seafood_lover', 'A', 'sunset', 'ഇഷ്ടമുള്ള വിഭവം\nബോട്ടിൽ ചോദിക്കാമോ?', [('A', 'wide', 'ലിജോ, നമുക്ക് ഇഷ്ടമുള്ള മീൻ വിഭവം കിട്ടുമോ?'), ('V', 'V', 'രശ്മീ, പ്രത്യേക വിഭവങ്ങൾ ചോദിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ചില ബോട്ടുകളിൽ ചോദിച്ചാൽ ഉണ്ടാക്കി നൽകും.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് വാട്ട്സാപ്പിൽ ചോദിക്കണം.')],
 'ഈ വിവിരം ഫാമിലിക്ക്\nഅയച്ചു കൊടുക്കൂ.', topics.CTAS['food'][0], theme='crm',
 cap_ml='നിങ്ങൾക്ക് പ്രത്യേക വിഭവങ്ങൾ വേണമെങ്കിൽ ബോട്ടിൽ നേരത്തെ ചോദിക്കാം. യാത്ര പ്ലാൻ ചെയ്യുന്ന കുടുംബാംഗങ്ങൾക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='You can request specific dishes in advance on some houseboats. Send this video to family planning a backwater trip.',
 cap_mg='Nigalkku prathyeka vibhavangal venamenkil boatil nerathe chodikkam. Yatra plan cheyyunna family-kku ee video ayachu kodukkoo.')

duo('fdt007', 'veg_family', 'B', 'homestay', '3 കാര്യം: ബോട്ടിലെ\nഭക്ഷണം ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ജോമോനേ, ബോട്ടിലെ ഭക്ഷണം പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ടീനേ, മെനുവും വെജ്/നോൺ-വെജ് ഓപ്ഷനും ചോദിക്കണം.'), ('A', 'A', 'അലർജിയോ കുട്ടികളുടെ உணവോ ഉണ്ടെങ്കിൽ പറയണം.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങണം.')],
 'ഭക്ഷണ കാര്യങ്ങൾ\nഎഴുതി വാങ്ങൂ.', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്\u200cബോട്ട് യാത്രയിലെ ഭക്ഷണത്തെക്കുറിച്ച് ഓർക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 crucial tips regarding food on your houseboat trip. Always get menu details in writing on WhatsApp. Comment FOOD for info.',
 cap_mg='Houseboat yatrayile bhakshanathekurichu orkkenda 3 pradhana karyangal. Samsayangal undenkil FOOD enn comment cheyyoo.')

