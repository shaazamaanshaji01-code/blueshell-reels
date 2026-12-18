# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd245', 'short_time', 'A', 'office', 'ആലപ്പുഴ റൂട്ട്: ഗൾഫിലുള്ള\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴയിൽ ഒരു ബോട്ട് ട്രിപ്പ് പോകാൻ സുഹൃത്ത് ചോദിക്കുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, അവനോട് ആദ്യം ഏത് റൂട്ടാണ് വേണ്ടതെന്ന് ചോദിക്കാൻ പറയൂ.'), ('A', 'A', 'റൂട്ടിൽ അത്ര വലിയ വ്യത്യാസം ഉണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, ഓരോ ബോട്ടും പോകുന്ന ദൂരവും സമയവും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'മഴയോ വള്ളംകളിയോ ഉണ്ടെങ്കിൽ ചിലപ്പോൾ റൂട്ടുകൾ മാറാനും സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ഇക്കാര്യങ്ങളെല്ലാം അവൻ ശ്രദ്ധിക്കാൻ ഞാൻ ഇപ്പോൾ തന്നെ ഇത് അയക്കാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾക്കായി ഈ റൂട്ട് ടിപ്സ്. കൃത്യമായ റൂട്ട് ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. ഗൾഫിലുള്ള നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential route tips for NRIs planning an Alleppey trip. Always confirm the route details in writing to avoid confusion. Send this to a friend in the Gulf.',
 cap_mg='Nattil varumbozhekk Alleppey trip plan cheyyunna koottukarkkayi ee tips. Gulf-il ulla ninnude koottukaaranu ithu ayachu kodukkoo.')

duo('rtd246', 'first_timer_route', 'B', 'veranda', 'രാത്രി ബോട്ട് എവിടെ നിർത്തും?\nബുക്കിംഗിന് മുൻപ് ചോദിക്കൂ', [('A', 'wide', 'ബാലാ, ഹൗസ് ബോട്ടിൽ രാത്രി താമസം ഉണ്ടെങ്കിൽ ബോട്ട് എവിടെയാണ് പാർക്ക് ചെയ്യുന്നത്?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടുകൾക്കും നിശ്ചിത പാർക്കിംഗ് സ്ഥലങ്ങൾ ഉണ്ടാകും.'), ('A', 'A', 'കായലിന് നടുവിൽ നിർത്തിയിടുമെന്നാണല്ലോ ഞാൻ കരുതിയത്!'), ('V', 'wide', 'അല്ല, സുരക്ഷാ കാരണങ്ങളാൽ കരയോട് ചേർന്ന് വൈദ്യുതി സൗകര്യമുള്ള ഇടത്താണ് നിർത്തുക.'), ('V', 'V', 'അത് ഗ്രാമമാണോ അതോ ആളൊഴിഞ്ഞ സ്ഥലമാണോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'രാത്രിയിലെ കാഴ്ചകൾ എങ്ങനെയായിരിക്കും എന്ന് കൂടി ഇപ്പോൾ ചോദിക്കാം.')],
 'പാർക്കിംഗ് സ്ഥലം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ് ബോട്ടിലെ രാത്രി താമസം എവിടെയായിരിക്കും എന്ന് പലരും ചോദിക്കാറില്ല. സുരക്ഷിതമായ പാർക്കിംഗ് സ്ഥലങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en="Ever wondered where houseboats park at night? It's usually near the shore for safety and power. Ask about the location before booking. Comment for info.",
 cap_mg='Raathri houseboat evideyanu nirthuka? Parking sthalam munkootti chodikkanam. Kooduthal ariyan comment cheyyu.')
