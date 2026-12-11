# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld013', 'out_of_state', 'A', 'balcony', 'ആലപ്പുഴ ട്രെയിൻ ഇറങ്ങി\nനേരെ ബോട്ടിലേക്ക് പോകാമോ?', [('A', 'wide', 'വിവേക്, ട്രെയിൻ ഇറങ്ങി നേരെ ബോട്ട് ജെട്ടിയിലേക്ക് പോവുകയാണോ?'), ('V', 'V', 'അമ്മൂ, അതെന്താ അവിടെ ചെന്നാൽ പ്രശ്നമുണ്ടോ?'), ('A', 'A', 'സമയവും ബോട്ടിംഗ് സമയവും ലഗ്ഗേജും മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം.'), ('V', 'wide', 'വാട്ട്സ്ആപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്.')],
 'യാത്രയ്ക്ക് മുൻപ്\nകൃത്യമായി ചോദിച്ചറിയൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ മാർഗ്ഗം ആലപ്പുഴയിൽ എത്തുമ്പോൾ ചെക്ക് ഇൻ സമയം കൃത്യമായി പ്ലാൻ ചെയ്യണം. ലഗ്ഗേജ് സൂക്ഷിക്കുന്നതിനും മുൻകൂട്ടി പ്ലാൻ വേണം. നിങ്ങൾ ട്രെയിനിലാണോ വരുന്നത്?',
 cap_en='Plan your houseboat check-in time properly when arriving by train in Alappuzha. Coordinate your luggage and stay beforehand. Are you coming by train?',
 cap_mg='Train maarggam Alappuzhayil ethumpol check in samayam krithyamayi plan cheyyanam. Luggage kaaryavum munkootti plan cheyyoo. Ningal trainilaano varunnathu?')

duo('pld014', 'airport_arrival', 'B', 'hotellobby', 'എയർപോർട്ടിൽ നിന്നും\nനേരെ ബോട്ടിലേക്ക് എത്തുമോ?', [('A', 'wide', 'ജെയ്സൺ, എയർപോർട്ടിൽ നിന്നിറങ്ങി സമയം കണക്കാക്കാതെ പോകരുത്.'), ('V', 'V', 'നീതൂ, റോഡിലെ ഗതാഗതം അനുസരിച്ച് സമയം മാറും അല്ലേ?'), ('A', 'A', 'അതെ, ബോട്ട് പുറപ്പെടുന്ന സമയം മുൻകൂട്ടി ഉറപ്പാക്കണം.'), ('V', 'wide', 'സഞ്ചരിക്കുന്ന റൂട്ടും സമയവും വാട്ട്സ്ആപ്പിൽ ചോദിക്കുക.')],
 'കൃത്യമായി പ്ലാൻ ചെയ്ത്\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='എയർപോർട്ടിൽ നിന്ന് ബോട്ട് ജെട്ടിയിലേക്ക് പോകുമ്പോൾ ട്രാഫിക് സമയം കണക്കാക്കണം. ചെക്ക് ഇൻ സമയം താമസിക്കാതിരിക്കാൻ ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Consider road traffic when traveling from Cochin Airport to Alappuzha. Make sure you don't miss your boat check-in time. Comment PLAN for details.",
 cap_mg='Airportil ninnum boat jettyayilekku pokumpol traffic samayam kanakkaakkanam. Check in samayam thamasikkathirikkaan sradhikkoo. Kooduthal vivarangalrkku PLAN ennu comment cheyyoo.')

duo('plt015', 'multi_day_kerala', 'B', 'homestay', '3 കാര്യം:\nആലപ്പുഴ പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ജോമോനേ, ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ടീനേ, എസി സമയവും ഭക്ഷണക്രമവും കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'ഇവ ഓരോ ബോട്ടിലും ദിവസത്തിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'എല്ലാം വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'വ്യവസ്ഥകൾ മുൻകൂട്ടി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['plan'][0], theme='tip',
 cap_ml='എസി പ്രവർത്തിക്കുന്ന സമയവും ഭക്ഷണ ക്രമങ്ങളും ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടാം. എല്ലാം മുൻകൂട്ടി വാട്ട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. സംശയങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='AC timings and menus vary by boat and day. Always get all details confirmed over WhatsApp in writing before booking. Comment PLAN for details.',
 cap_mg='AC samayavum food menuvum oro boatilum vyathyasappedum. Ellam munkootti WhatsAppil chodichu urappaakku. Samsayangalrkku PLAN ennu comment cheyyoo.')

duo('pld016', 'out_of_state', 'A', 'veranda', 'എസി എപ്പോഴാണ്\nലഭിക്കുന്നത് എന്ന് അറിയാമോ?', [('A', 'wide', 'ബാലാ, എല്ലാ ബോട്ടിലും മുഴുവൻ സമയവും എസി ഉണ്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, ഇല്ല, എസി സമയവും ക്രൂയിസിംഗ് സമയവും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ഓരോ ബോട്ടിലെയും വ്യവസ്ഥകൾ നേരിട്ട് ചോദിക്കണം.'), ('V', 'wide', 'വാട്ട്സ്ആപ്പിൽ വിവരങ്ങൾ മെസ്സേജായി വാങ്ങുക.')],
 'എസി സമയം\nചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഹൗസ് ബോട്ടുകളിൽ എസി സമയവും ഓടിക്കുന്ന സമയവും വ്യത്യസ്തമായിരിക്കും. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇത് വാട്ട്സ്ആപ്പിൽ ചോദിച്ച് വ്യക്തമാക്കുക. വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='AC operating hours and cruising hours vary between different houseboats. Confirm these details in writing via WhatsApp. Comment PLAN to know more.',
 cap_mg='Houseboatukalil AC samayavum cruising samayavum vyathyasappedum. Book cheyyunnathinu munpu ithu WhatsAppil chodichu urappaakkoo. Vivarangalkku PLAN ennu comment cheyyoo.')

duo('pld017', 'multi_day_kerala', 'A', 'jetty', 'ബോട്ട് യാത്രയിൽ\nമുറികൾ എങ്ങനെ തിഞ്ഞെടുക്കും?', [('A', 'wide', 'അജ്മലേ, കുടുംബത്തോടൊപ്പം പോകുമ്പോൾ എത്ര മുറികൾ വേണം?'), ('V', 'V', 'ഫാത്തിമാ, ആളുകളുടെ എണ്ണത്തിനും ബോട്ടുകൾക്കും അനുസരിച്ച് മാറും.'), ('A', 'A', 'ഗസ്റ്റ് ലിമിറ്റും സൗകര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വാട്ട്സ്ആപ്പിൽ അയച്ചു വാങ്ങുന്നത് സുരക്ഷിതമാണ്.')],
 'മുറികളുടെ എണ്ണം\nമുൻകൂട്ടി ഉറപ്പാക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഓരോ ബോട്ടിലെയും മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും വ്യത്യസ്തമാണ്. യാത്രയ്ക്ക് മുൻപ് ആവശ്യമായ വിവരങ്ങൾ ചോദിച്ചറിയുക. സംശയങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Guest limits and bedroom availability vary depending on the houseboat. Make sure to confirm all details over WhatsApp. Comment PLAN to know more.',
 cap_mg='Oro boatilum murikalute ennam vyathyasappedum. Yaathraykku munpe aavashyamaya vivarangal chodichariyo. Samsayangalrkku PLAN ennu comment cheyyoo.')

