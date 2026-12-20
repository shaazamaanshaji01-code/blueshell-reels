# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld271', 'multi_day_kerala', 'B', 'balcony', 'യാത്രയ്ക്ക് മുൻപോ ശേഷമോ\nഒരു രാത്രി സ്റ്റേ വേണോ?', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് കഴിഞ്ഞ ഉടനെ അടുത്ത സ്ഥലത്തേക്ക് പോകുന്നത് ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'അമ്മൂ, ചെക്ക് ഔട്ട് കഴിഞ്ഞ് ദൂരയാത്ര ഉണ്ടെങ്കിൽ ആലപ്പുഴയിൽ ഒരു രാത്രി സ്റ്റേ നല്ലതാണ്.'), ('A', 'A', 'അത് എന്തിനാണ്?'), ('V', 'wide', 'യാത്രയുടെ ക്ഷീണം മാറാനും ലഗ്ഗേജ് മാറ്റാനും ഇത് സഹായിക്കും.'), ('V', 'V', 'ബോട്ടിന്റെ ചെക്ക് ഔട്ട് സമയം ചോദിച്ചു മനസ്സിലാക്കി ബാക്കി പ്ലാൻ ചെയ്യുക.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ ഒരു ഹോംസ്റ്റേ കൂടി നോക്കാം.')],
 'ചെക്ക് ഔട്ട് സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപോ ശേഷമോ ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് നിങ്ങളുടെ യാത്ര കൂടുതൽ സുഖകരമാക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a stay before or after your houseboat trip can make your journey more relaxing. Check the timings first. Comment PLAN for more.',
 cap_mg='Houseboat yatraykku sheshamo munpo oru stay plan cheyyunnath nallathaanu. Timing check cheyyu. Comment PLAN for more info.')

duo('pld272', 'nri_family', 'B', 'home', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യാം', [('A', 'wide', 'അരുണേ, നാട്ടിൽ എത്തുമ്പോൾ കുടുംബത്തോടൊപ്പം ഒരു ഹൗസ്ബോട്ട് യാത്ര പോകണം.'), ('V', 'V', 'സ്നേഹേ, കുട്ടികളും മുതിർന്നവരും ഉണ്ടെങ്കിൽ അതിനനുസരിച്ചുള്ള ബോട്ട് തിരഞ്ഞെടുക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് പ്രത്യേകം ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'എത്ര ബെഡ്റൂം വേണം, കുട്ടികൾക്കുള്ള സുരക്ഷാ സൗകര്യങ്ങൾ ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പുവരുത്താൻ മറക്കരുത്.'), ('A', 'wide', 'ശരിയാണ്, സുരക്ഷയ്ക്കാണ് മുൻഗണന നൽകേണ്ടത്.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. കുടുംബത്തിന്റെ സുരക്ഷ പ്രധാനം. നാട്ടിലേക്ക് വരാനിരിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an Alleppey trip during your vacation from the Gulf? Prioritize safety and comfort for your family. Send this video to a friend coming home soon.',
 cap_mg='Gulf-il ninnu varunnavar Alleppey yatra plan cheyyumpol safety sradhikkanam. Ee video nattilekku varunna koottukaranu ayachu kodukku.')

duo('pld273', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ വൈകിയാൽ\nഹൗസ്ബോട്ട് യാത്ര എന്ത് ചെയ്യും?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ ലേറ്റ് ആയാൽ ബോട്ട് നമുക്കായി കാത്തുനിൽക്കുമോ?'), ('V', 'V', 'ഷീബേ, ഹൗസ്ബോട്ടുകൾക്ക് നിശ്ചിത സമയമുണ്ട്, ഒരുപാട് വൈകിയാൽ ക്രൂയിസിങ് സമയം നഷ്ടപ്പെടും.'), ('A', 'A', 'അപ്പോൾ യാത്ര പാഴാകുമോ?'), ('V', 'wide', 'ഇല്ല, പക്ഷേ ലേറ്റ് റിപ്പോർട്ടിംഗ് യാത്രയുടെ ദൈർഘ്യം കുറയ്ക്കും.'), ('V', 'V', 'അതുകൊണ്ട് ട്രെയിൻ എത്തുന്ന സമയം നോക്കി കുറച്ചു സമയം അധികം കരുതി വേണം ബുക്ക് ചെയ്യാൻ.'), ('A', 'wide', 'ഇനി മുതൽ ട്രെയിൻ സമയം കൃത്യമായി നോക്കി പ്ലാൻ ചെയ്യാം.')],
 'യാത്രാ സമയം കൃത്യമായി\nപ്ലാൻ ചെയ്യുക', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ ഇറങ്ങി ഹൗസ്ബോട്ടിലേക്ക് പോകുന്നവർ ട്രെയിൻ വൈകാൻ സാധ്യതയുള്ള കാര്യം കൂടി ഓർക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='If you are coming by train, consider possible delays to avoid losing your cruising time. Comment PLAN for more details.',
 cap_mg='Train-il varunnavar delays koodi karuthannam. Houseboat timing thettathe nokkanam. Comment PLAN for details.')

