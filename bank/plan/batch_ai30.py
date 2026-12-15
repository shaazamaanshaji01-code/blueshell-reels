# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld147', 'out_of_state', 'B', 'railway', 'കർണാടകയിൽ നിന്നും വരുമ്പോൾ ഇതറിയാമോ?', [('A', 'wide', 'ദിനേശേ, തമിഴ്നാട്ടിൽ നിന്നോ കർണാടകയിൽ നിന്നോ വരുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഷീബേ, ആലപ്പുഴയിൽ സ്വന്തമായി റെയിൽവേ സ്റ്റേഷൻ ഉണ്ടെന്ന കാര്യം അറിയുക.'), ('A', 'A', 'ട്രെയിനിൽ എത്തിയാൽ ബോട്ട് ലഭിക്കാൻ താമസം വരുമോ?'), ('V', 'wide', 'ട്രെയിൻ സമയം അനുസരിച്ച് ബോട്ട് ചെക്ക് ഇൻ ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'ലഗ്ഗേജ് വെക്കാനും വിശ്രമിക്കാനും മുൻകൂട്ടി മുറി വേണമെങ്കിൽ അതും പ്ലാൻ ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ ബോട്ട് ഉടമയ്ക്ക് വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് സമയം ചോദിക്കാം.')],
 'തമിഴ്നാട് കർണാടക യാത്രക്കാർ\nഇത് ശ്രദ്ധിക്കൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='തമിഴ്നാട്, കർണാടക തുടങ്ങിയ സംസ്ഥാനങ്ങളിൽ നിന്നും വരുന്നവർ ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷൻ സൗകര്യം ഉപയോഗിക്കാം. ട്രെയിൻ സമയവും ബോട്ട് സമയവും ഒത്തുപോകുന്നു എന്ന് ഉറപ്പാക്കുക. അന്യസംസ്ഥാനത്തു നിന്നുള്ള യാത്രക്കാർക്ക് ഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ.',
 cap_en='Travelers coming from Tamil Nadu or Karnataka can make use of Alappuzha railway station. Make sure to coordinate train arrival with boat check-in timings via WhatsApp. Send this to someone visiting from outside Kerala.',
 cap_mg='Tamil Nadu / Karnataka-il ninnu varunnavar ariyendathu. Train samayam boat check-in maayi match aavumo ennu choodichu urappakku. Tamil Nadu Karnataka-il ullavarkku ithu ayachu kodukkoo.')

duo('pld148', 'train_arrival', 'B', 'veranda', 'ട്രെയിൻ വൈകിയാൽ ബോട്ട് സമയം മാറുമോ?', [('A', 'wide', 'ബാലാ, ട്രെയിൻ വൈകി എത്തിയാൽ ബോട്ട് യാത്രയെ അത് ബാധിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, അതെ, ബോട്ടിന്റെ ചെക്ക് ഇൻ സമയവും റൈഡിങ് സമയവും കൃത്യമാണ്.'), ('A', 'A', 'വൈകി എത്തിയാൽ എന്താണ് ചെയ്യാൻ സാധിക്കുക?'), ('V', 'wide', 'താമസം വരാൻ സാധ്യതയുണ്ടെങ്കിൽ ബോട്ട് ഓപ്പറേറ്ററെ നേരത്തെ അറിയിക്കണം.'), ('V', 'V', 'ഓരോ ബോട്ടിന്റെയും നയങ്ങൾ വ്യത്യസ്തമായതിനാൽ സന്ദേശം അയച്ച് ഉറപ്പാക്കുക.'), ('A', 'wide', 'എന്നാൽ യാത്ര പുറപ്പെടും മുൻപ് കൃത്യമായ സമയം വാട്സാപ്പിൽ വാങ്ങാം.')],
 'ട്രെയിൻ സമയം മുൻകൂട്ടി\nഓപ്പറേറ്ററെ അറിയിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ യാത്രയിൽ താമസം വന്നാൽ ബോട്ട് ചെക്ക് ഇൻ സമയത്തെ ബാധിച്ചേക്കാം. അതിനാൽ ട്രെയിൻ ഷെഡ്യൂൾ ബോട്ട് ഓപ്പറേറ്ററുമായി വാട്സാപ്പിൽ പങ്കുവെക്കുക. ട്രെയിൻ വഴി വരുമ്പോൾ നിങ്ങളുടെ അനുഭവം എന്തായിരുന്നു?',
 cap_en='Train delays can impact your houseboat check-in schedule. Keep your boat operator updated about your arrival time to avoid complications. Have you ever faced train delays during Kerala trips?',
 cap_mg='Train vaikiyaal boat time maarumo? Arrival samayam maariyaal boat operator-e udane ariyikku. Ningalude train travel expereince engane aayirunnu?')

duo('pld150', 'multi_day_kerala', 'A', 'ferry', 'കായൽ യാത്രയിൽ റൂട്ട് വ്യത്യാസം വരുമോ?', [('A', 'wide', 'ടോണീ, എല്ലാ ബോട്ടിന്റെയും സഞ്ചാര റൂട്ടുകൾ ഒരുപോലെയാണോ?'), ('V', 'V', 'മീരേ, അല്ല, ഓരോ ബോട്ടിന്റെയും റൂട്ടും കാണുന്ന സ്ഥലങ്ങളും വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'നമുക്ക് ഇഷ്ടമുള്ള റൂട്ട് അറിയാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ബോട്ട് ഓപ്പറേറ്ററോട് റൂട്ടിന്റെ വിവരങ്ങൾ ചോദിക്കണം.'), ('V', 'V', 'കൃത്യമായ റൂട്ടും സമയവും വാട്സാപ്പിൽ സന്ദേശമായി വാങ്ങി വെക്കുക.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ ബോട്ട് റൂട്ടിന്റെ വിവരങ്ങൾ മെസ്സേജിൽ ചോദിക്കാം.')],
 'റൂട്ടും സമയവും എഴുതി\nചോദിച്ചു വാങ്ങൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഓരോ ബോട്ടുകളുടെയും ക്രൂയിസിങ് റൂട്ടുകൾ വ്യത്യസ്തമാണ്. യാത്ര തുടങ്ങുന്നതിന് മുൻപ് പോകേണ്ട റൂട്ട് ബോട്ട് ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. നിങ്ങൾക്ക് ഏത് റൂട്ടിൽ പോകാനാണ് ഇഷ്ടം?',
 cap_en='Cruising routes vary between different houseboats in Alleppey. Always verify the exact route and details in writing on WhatsApp before finalizing. Which backwater route do you prefer?',
 cap_mg='Boat-ukalude route maaraam. Trip-inu munpe route details boat operator-odu WhatsApp-il choodichu urappakkoo. Ningalkku ethu route-il pokaan aanu ishtam?')

