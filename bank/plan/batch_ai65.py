# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld331', 'multi_day_kerala', 'A', 'balcony', 'ബോട്ട് യാത്രയ്ക്ക് മുൻപ്\nഒരു സ്റ്റേ വേണോ?', [('A', 'wide', 'വിവേക്, ദൂര സ്ഥലങ്ങളിൽ നിന്ന് വരുമ്പോൾ നേരെ ബോട്ടിലേക്ക് പോകുന്നത് ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'അമ്മൂ, യാത്ര കഴിഞ്ഞു വരുമ്പോൾ ക്ഷീണം ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതുകൊണ്ട് ഒരു റൂം എടുക്കുന്നത് നല്ലതാണ്.'), ('A', 'A', 'ബോട്ടിന് മുൻപോ ശേഷമോ റൂം എടുക്കേണ്ടത്?'), ('V', 'wide', 'അത് നിങ്ങളുടെ സൗകര്യം പോലെ തീരുമാനിക്കാം. കുട്ടികളോ മുതിർന്നവരോ ഉണ്ടെങ്കിൽ ഒരു സ്റ്റേ നന്നായിരിക്കും.'), ('V', 'V', 'ബോട്ട് ചെക്ക് ഇൻ സമയത്തിന് മുൻപ് ഫ്രഷ് ആകാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'അത് ശരിയാണ്, എന്നാൽ പിന്നെ ഒരു ദിവസം മുൻപേ എത്താൻ പ്ലാൻ ചെയ്യാം.')],
 'ദൂരയാത്ര കഴിഞ്ഞു വരുമ്പോൾ\nക്ഷീണം ഒഴിവാക്കാൻ ശ്രദ്ധിക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ദൂര സ്ഥലങ്ങളിൽ നിന്ന് വരുന്നവർ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപോ ശേഷമോ ഒരു ദിവസം റൂം എടുക്കുന്നത് ക്ഷീണം ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ ആലപ്പുഴ യാത്ര എങ്ങനെയാണ് പ്ലാൻ ചെയ്തിരിക്കുന്നത്?',
 cap_en="Taking a room before or after your houseboat trip can help avoid exhaustion if you're traveling from far away. How have you planned your Alleppey visit?",
 cap_mg='Doora sthalangalil ninnu varunnavar houseboat yathrakku munpo sheshamo oru divasam room edukunnath ksheenam ozhivakkan sahayikkum. Ningalude Alleppey yatra enganeya plan cheythirikkunnath?')

duo('pld332', 'nri_family', 'B', 'office', 'നാട്ടിൽ വരുമ്പോൾ ബോട്ട് പ്ലാൻ\nചെയ്യുന്ന പ്രവാസികൾ ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ ഒരു ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്. എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ആലപ്പുഴയിൽ ഹൗസ്ബോട്ടും ഷിക്കാരയും ഉണ്ടെന്ന് ആദ്യം മനസ്സിലാക്കണം.'), ('A', 'A', 'കുടുംബത്തോടൊപ്പം ആയതുകൊണ്ട് ഏതാണ് നല്ലത്?'), ('V', 'wide', 'കൂടുതൽ സമയം കായലിൽ ചിലവഴിക്കണമെങ്കിൽ ഹൗസ്ബോട്ട് ആണ് നല്ലത്. റൂട്ട് ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'ബോട്ടിന്റെ സൗകര്യങ്ങളും ബെഡ്\u200cറൂമുകളുടെ എണ്ണവും മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'വിവരങ്ങൾ എല്ലാം എഴുതി വാങ്ങുന്നത് അബദ്ധങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.')],
 'ഗൾഫിലുള്ള നിങ്ങളുടെ\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിൽ ലീവിന് വരുമ്പോൾ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ബോട്ട് സൗകര്യങ്ങളെ കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഗൾഫിലുള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='NRIs planning an Alleppey trip during vacation should clarify boat facilities in advance. Send this helpful tip to a friend working in the Gulf.',
 cap_mg='Nattil leave-inu varumpol Alleppey yatra plan cheyyunna pravasikal ee karyangal sradhikkoo. Boat soukaryangale kurichu munkootti chodichu manassilakkuka. Gulf-ilulla suhruthinu ith ayachu kodukkoo.')

duo('pld333', 'airport_arrival', 'B', 'beach', 'ലഗ്ഗേജ് കയ്യിലുണ്ടോ?\nബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'നിഖിലേ, ഒരുപാട് ലഗ്ഗേജ് ഉണ്ടെങ്കിൽ അത് ബോട്ടിൽ കൊണ്ടുപോകാൻ പറ്റുമോ?'), ('V', 'V', 'ദിവ്യേ, ബോട്ടിലെ സൗകര്യം അനുസരിച്ച് ലഗ്ഗേജ് വെക്കാൻ സാധിക്കും. പക്ഷേ മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'ചെക്ക് ഔട്ട് കഴിഞ്ഞാൽ ലഗ്ഗേജ് എവിടെ വെക്കും?'), ('V', 'wide', 'ചില ബോട്ടുകളിൽ അതിനുള്ള സൗകര്യം ഉണ്ടാകാറില്ല. അതുകൊണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ഇത് ചോദിക്കണം.'), ('V', 'V', 'വാട്സാപ്പിൽ ഇങ്ങനെയുള്ള കാര്യങ്ങൾ എഴുതി വാങ്ങുന്നത് പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'അപ്പോൾ ലഗ്ഗേജ് കാര്യം കൂടി ചോദിച്ചു പ്ലാൻ ചെയ്യാം.')],
 'ലഗ്ഗേജ് ഉണ്ടെങ്കിൽ\nമുൻകൂട്ടി ചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='കൂടുതൽ ലഗ്ഗേജ് ഉള്ളവർ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അത് സൂക്ഷിക്കാനുള്ള സൗകര്യം ഉണ്ടോ എന്ന് ചോദിച്ചു ഉറപ്പാക്കണം. നിങ്ങളുടെ ലഗ്ഗേജ് പ്ലാൻ എങ്ങനെയാണ്?',
 cap_en='If you have a lot of luggage, confirm storage options with the boat operator before booking. What is your luggage plan for the trip?',
 cap_mg='Kooduthal luggage ullavar houseboat book cheyyumpol athu sookshikkanulla soukaryam undo ennu chodichu urappakkanam. Ningalude luggage plan enganeya?')

