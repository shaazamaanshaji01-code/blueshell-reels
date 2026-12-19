# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('plt229', 'nri_family', 'A', 'home', '3 കാര്യം:\nബോട്ട് യാത്രയ്ക്ക് മുൻപ്\nഎന്തൊക്കെ പാക്ക് ചെയ്യണം?', [('A', 'wide', 'അരുണേ, നാട്ടിൽ വരുമ്പോൾ ബോട്ട് യാത്രയ്ക്ക് എന്തൊക്കെ കരുതണം?'), ('V', 'V', 'സ്നേഹേ, പ്രധാനമായി തിരിച്ചറിയൽ രേഖയും സൺസ്ക്രീനും മറക്കരുത്.'), ('A', 'A', 'കൊതുകു ശല്യം ഉണ്ടാകുമോ? അത് പേടിയാണ്.'), ('V', 'wide', 'മരുന്നുകളും റിപ്പല്ലന്റും കയ്യിൽ വെക്കുന്നത് എപ്പോഴും നല്ലതാണ്.'), ('V', 'V', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർക്ക് ചേരുന്ന ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('A', 'wide', 'ഇതൊക്കെ നേരത്തെ കരുതിയാൽ യാത്ര സമാധാനമാകും.')],
 'ആവശ്യമായവ കരുതുക\nയാത്ര ആസ്വദിക്കുക', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ആലപ്പുഴ യാത്രയ്ക്ക് തയ്യാറെടുക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ പാക്ക് ചെയ്യാൻ മറക്കരുത്. ഐഡി കാർഡും സൺസ്ക്രീനും നിർബന്ധമാണ്. കൂടുതൽ അറിയാൻ പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't forget to pack these 3 essentials for your Alleppey boat trip. ID cards and sun protection are a must. Comment PLAN for more tips.",
 cap_mg='Alleppey yathraykk munpu ee 3 karyangal pack cheyyaan marakkalle. ID card-um repellent-um ellam karuthuka. Kooduthal ariyaan PLAN ennu comment cheyyoo.')

duo('pld230', 'multi_day_kerala', 'A', 'jetty', 'ബോട്ടിലെ എസി സമയം\nമുൻകൂട്ടി ചോദിക്കണോ?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ എസി എപ്പോഴൊക്കെയാണ് കിട്ടുന്നത്?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിലും സമയം മാറും, ചിലതിൽ രാത്രി മാത്രമായിരിക്കും.'), ('A', 'A', 'അത് ബുക്കിംഗിന് മുൻപ് ചോദിച്ചാൽ പറഞ്ഞു തരുമോ?'), ('V', 'wide', 'തീർച്ചയായും, കൃത്യമായ സമയം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'റൂമുകളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും കൂടെ ചോദിക്കണം.'), ('A', 'wide', 'എല്ലാം എഴുതി വാങ്ങിയാൽ പിന്നെ തർക്കം ഒഴിവാക്കാം.')],
 'എല്ലാം നേരത്തെ\nചോദിച്ചുറപ്പിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ എസി സമയം വളരെ പ്രധാനമാണ്. ബുക്കിംഗിന് മുൻപ് ഇത് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്കായി പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='AC timings vary from boat to boat. Always confirm the exact hours in writing before you book. Comment PLAN to know what to ask.',
 cap_mg='Houseboat-ile AC samayam ellaa idathum ore pole alla. Booking-nu munpu ithu chodhichu urappikkaam. Kooduthal ariyaan PLAN ennu comment cheyyoo.')

duo('pld231', 'nri_family', 'A', 'balcony', 'നാട്ടിൽ എത്തുമ്പോൾ\nബോട്ട് യാത്ര പ്ലാൻ ചെയ്യാൻ', [('A', 'wide', 'വിവേക്, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ കുടുംബത്തോടൊപ്പം ഒരു യാത്ര പ്ലാൻ ചെയ്യണം.'), ('V', 'V', 'അമ്മൂ, ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ ഇറങ്ങിയാൽ അവിടുന്ന് ബോട്ടിലേക്ക് എത്താം.'), ('A', 'A', 'കുട്ടികൾക്ക് സുരക്ഷിതമാണോ ഈ ബോട്ടിലെ താമസം?'), ('V', 'wide', 'കുട്ടികൾക്ക് ചേരുന്ന ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'മുകൾ നിലയിൽ കുട്ടികളെ തനിയെ വിടാതെ ശ്രദ്ധിക്കുകയും വേണം.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ സുരക്ഷിതമായി തന്നെ പ്ലാൻ ചെയ്യാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിൽ അവധിക്കെത്തുന്ന പ്രവാസികൾക്ക് ആലപ്പുഴ യാത്ര ഒരു മികച്ച അനുഭവമായിരിക്കും. സുരക്ഷിതമായ പ്ലാനിംഗിനായി ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഇത് നിന്റെ പ്രവാസി സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a family trip to Alleppey during your vacation? Safety should be your first priority. Send this reel to a friend in the Gulf.',
 cap_mg='Nattil vacation-u varumbol Alleppey yathra plan cheyyunnavar ithu sradhikkuka. Gulf-ilulla ninte suhruthinnu ithu ayachu kodukkoo.')
