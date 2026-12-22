# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld312', 'nri_family', 'A', 'jetty', 'നാട്ടിൽ എത്തുമ്പോൾ ബോട്ട് യാത്ര?\nഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അജ്മലേ, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ ഫാമിലി ആയി ഒരു ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, അത് നല്ല കാര്യമാണ്, പക്ഷേ ബോട്ടിന്റെ എസി സമയം പ്രത്യേകം ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും മുഴുവൻ സമയവും എസി ഉണ്ടാവില്ലേ?'), ('V', 'wide', 'ഇല്ല, ചില ബോട്ടുകളിൽ രാത്രി മാത്രമായിരിക്കും എസി പ്രവർത്തിക്കുക.'), ('V', 'V', 'എസി സമയം എത്രയാണെന്ന് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'എന്നാൽ ഇത് ഗൾഫിലുള്ള എന്റെ സുഹൃത്തിന് കൂടെ പറഞ്ഞു കൊടുക്കാം.')],
 'ഗൾഫിലുള്ള പ്രിയപ്പെട്ടവർക്കായി\nഈ വിവരം കൈമാറൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിൽ വരുമ്പോൾ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾക്കായി. എസി സമയം മുൻകൂട്ടി ചോദിക്കാൻ മറക്കരുത്. ഈ വിവരം പ്രവാസിയായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Planning a houseboat trip during your vacation? Don't forget to ask about AC timings. Send this to your friend in the Gulf.",
 cap_mg='Naattil varumpol houseboat plan cheyyunna pravasikalkkayi. AC time mumbukootty chodikkanam. Ithu Gulf-il ulla suhruthinu ayachu kodukkoo.')

duo('pld313', 'airport_arrival', 'B', 'office', 'എയർപോർട്ട് ടാക്സി വിളിച്ച്\nനേരെ ബോട്ടിലേക്ക് പോകാമോ?', [('A', 'wide', 'രാഹുലേ, എയർപോർട്ടിൽ ഇറങ്ങി ടാക്സി വിളിച്ച് ഉടനെ ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പറ്റും, പക്ഷേ ലഗ്ഗേജ് ഒരുപാട് ഉണ്ടെങ്കിൽ അത് ബോട്ടിന് ഉള്ളിൽ സൂക്ഷിക്കണം.'), ('A', 'A', 'ബോട്ടിൽ ലഗ്ഗേജ് വെക്കാൻ സൗകര്യം ഉണ്ടാവുമോ?'), ('V', 'wide', 'റൂമുകളുടെ വലിപ്പവും ബെഡ്റൂം എണ്ണവും അനുസരിച്ച് ഇതിൽ വ്യത്യാസം വരും.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയത്തിന് മുൻപേ എത്താൻ പറ്റുമോ എന്നും ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ടാക്സി വിളിക്കുന്നതിന് മുൻപ് ബോട്ട് ഓപ്പറേറ്ററെ വിളിക്കാം.')],
 'ലഗ്ഗേജ് വിവരം\nനേരത്തെ അറിയിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='എയർപോർട്ടിൽ നിന്ന് നേരിട്ട് ആലപ്പുഴ ഹൗസ്ബോട്ടിലേക്ക് വരുന്നവർ ശ്രദ്ധിക്കാൻ. ലഗ്ഗേജിന്റെ കാര്യം നേരത്തെ പറയണം. നിങ്ങളുടെ പ്ലാൻ എങ്ങനെയാണ്?',
 cap_en='Coming directly from the airport to the houseboat? Inform about your luggage in advance. What is your plan?',
 cap_mg='Airport-il ninnu nere boat-ilekku varunnavar luggage karyam mumbukootty parayanam. Ningal enganeya plan cheyyunnathu?')

