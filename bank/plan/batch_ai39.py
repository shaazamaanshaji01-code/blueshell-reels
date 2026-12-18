# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld188', 'multi_day_kerala', 'B', 'beach', 'ബോട്ട് യാത്രയിൽ എസി\nസമയം ചോദിക്കണോ?', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ എസി എപ്പോഴാണ് പ്രവർത്തിക്കുന്നത് എന്ന് ചോദിക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, തീർച്ചയായും, ഓരോ ബോട്ടിലും എസി സമയം വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും രാത്രി മുഴുവൻ എസി കിട്ടില്ലേ?'), ('V', 'wide', 'ഇല്ല, ചിലതിൽ നിശ്ചിത സമയമേ ഉണ്ടാകൂ, അത് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'റൂട്ടിന്റെ കാര്യവും ഭക്ഷണത്തിന്റെ മെനുവും ഇതേപോലെ തന്നെ ചോദിക്കണം.'), ('A', 'wide', 'ഇതൊന്നും ചോദിക്കാതെ ബുക്ക് ചെയ്താൽ പണി കിട്ടുമല്ലോ, ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'എസി സമയം മുൻകൂട്ടി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിലെ എസി സമയം, ഭക്ഷണം, റൂട്ട് എന്നിവയെക്കുറിച്ച് നിങ്ങൾ ചോദിക്കാറുണ്ടോ? ഓരോ ബോട്ടിലും ഇത് വ്യത്യസ്തമായിരിക്കും. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Do you ask about AC timings, food, and route in an Alleppey houseboat? It varies for each boat. Ask your doubts now.',
 cap_mg='Alleppey houseboat-ile AC samayam, bhakshanam, route ennivaye patti ningal chodikkarundo? Oro boat-ilum ithu vyathyasamaayirikkum. Ningalude samshayam chodikkoo.')

duo('pld189', 'nri_family', 'A', 'balcony', 'നാട്ടിൽ വരുമ്പോൾ ബോട്ട് പ്ലാൻ\nതെറ്റാതിരിക്കാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'വിവേക്, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്, ശ്രദ്ധിക്കേണ്ട കാര്യം?'), ('V', 'V', 'അമ്മൂ, സീസൺ അനുസരിച്ച് തിരക്ക് മാറാൻ സാധ്യതയുണ്ട്, നേരത്തെ പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'കുട്ടികൾ കൂടെയുള്ളപ്പോൾ സുരക്ഷയുടെ കാര്യത്തിൽ എന്തൊക്കെ നോക്കണം?'), ('V', 'wide', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം, കുട്ടികളുടെ സൈസും ചോദിക്കണം.'), ('V', 'V', 'മുകൾ നിലയിലും ബോട്ടിന്റെ വശങ്ങളിലും കുട്ടികളെ തനിയെ വിടരുത്.'), ('A', 'wide', 'ശരിയാണ്, കുട്ടികളുടെ കാര്യം പ്രത്യേകം ശ്രദ്ധിക്കാം, ലൈഫ് ജാക്കറ്റും ഉറപ്പാക്കാം.')],
 'ഈ സുഹൃത്തിന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾക്കായി. ഈ വിവരങ്ങൾ നിങ്ങളുടെ യാത്ര സുരക്ഷിതമാക്കാൻ സഹായിക്കും. നാട്ടിൽ വരാനിരിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='For NRIs planning an Alleppey trip when coming home. These tips will make your trip safer. Send this to your friend who is coming home soon.',
 cap_mg='Naattil varumpol Alleppey yathra plan cheyyunna pravasikalkkayi. Ee vivarangal yathra safe aakkan sahayikkum. Naattil varanirikkunna koottukaaranu ithu ayachu kodukkoo.')

duo('pld190', 'train_arrival', 'A', 'railway', 'ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ\nഇറങ്ങിയാൽ ഉടൻ ബോട്ടിലേക്ക്?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ ഇറങ്ങി നേരെ ബോട്ടിലേക്ക് പോകാൻ പറ്റുമോ, അതോ താമസം വേണോ?'), ('V', 'V', 'ഷീബേ, ട്രെയിൻ എത്തുന്ന സമയം നോക്കണം, ലഗ്ഗേജ് ഉണ്ടെങ്കിൽ പ്ലാൻ മാറ്റേണ്ടി വരും.'), ('A', 'A', 'ലഗ്ഗേജ് വെക്കാൻ ബോട്ടിൽ സൗകര്യം ഉണ്ടാകുമോ?'), ('V', 'wide', 'ഉണ്ടാകും, പക്ഷെ ട്രെയിൻ വൈകിയാൽ ബോട്ട് സമയം നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് ദൂരസ്ഥലങ്ങളിൽ നിന്ന് വരുമ്പോൾ ഒരു രാത്രി സ്റ്റേ എടുക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'അത് ശരിയാണ്, ട്രെയിൻ വൈകിയാൽ ടെൻഷൻ അടിക്കണ്ടല്ലോ, അങ്ങനെ പ്ലാൻ ചെയ്യാം.')],
 'യാത്രയ്ക്ക് മുൻപ് ഒരു\nരാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യാം', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ വഴി ആലപ്പുഴയിൽ എത്തുന്നവർ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ലഗ്ഗേജ് പ്ലാനിംഗും സ്റ്റേയും എങ്ങനെ വേണമെന്ന് അറിയണ്ടേ? നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Things to note for those arriving in Alleppey by train. Want to know about luggage planning and stays? Tell us your thoughts.',
 cap_mg='Train vazhi Alleppey-il ethunnavar sradhikkan. Luggage planning-um stay-um engane venam ennariyande? Ningalude abhiprayam parayoo.')

