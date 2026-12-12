# season: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd091', 'festival_seeker', 'A', 'canal', 'ചുണ്ടൻ വള്ളത്തിന്റെ\nനീളം എത്രയാണെന്ന്\nഅറിയാമോ?', [('A', 'wide', 'സുനിലേ, വള്ളംകളി കാണുമ്പോൾ ചുണ്ടൻ വള്ളങ്ങൾ വലിയതാണെന്ന് തോന്നും.'), ('V', 'V', 'പ്രിയേ, നൂറ് അടിയിൽ കൂടുതൽ നീളം ഇവയ്ക്കുണ്ടെന്ന് അറിയാമോ?'), ('A', 'A', 'അത്രയും നീളമുള്ള വലിയ വള്ളങ്ങളാണ് മത്സരത്തിൽ വരുന്നത്.'), ('V', 'wide', 'നേരിൽ കാണുമ്പോൾ ഇതൊരു അടിപൊളി കാഴ്ചയാണ്.')],
 'നൂറടിയിലധികം നീളം\nഗംഭീര കാഴ്ച', topics.CTAS['season'][0], theme='new',
 cap_ml='ആലപ്പുഴയിലെ ചുണ്ടൻ വള്ളങ്ങൾക്ക് നൂറ് അടിയിൽ കൂടുതൽ നീളമുണ്ട്. വള്ളംകളി മത്സരത്തിൽ ഇവ കാണുന്നത് വേറൊരു അനുഭവം തന്നെയാണ്. വള്ളംകളി നേരിട്ട് കണ്ടിട്ടുണ്ടോ?',
 cap_en='Snake boats (Chundan Vallam) featured in Kerala boat races are over 100 feet long. Watching them race on the backwaters is a spectacular sight. Have you seen a snake boat race live?',
 cap_mg='Alappuzhayile chundan vallangalukku 100 adiyil kooduthal neelam undu. Vallamkali direct aayi kanda anubhavam undo?')

duo('snd093', 'winter_visitor', 'A', 'balcony', 'സീസൺ സമയത്ത്\nഎസി സമയം\nഎങ്ങനെ അറിയാം?', [('A', 'wide', 'വിവേക്, സീസൺ സമയത്ത് രാത്രി എസി സമയം എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('V', 'V', 'അമ്മൂ, എസി പ്രവർത്തിക്കുന്ന സമയം ബോട്ടുകൾക്ക് അനുസരിച്ച് മാറും.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് എസി സമയം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ പേടിയില്ലാതെ യാത്ര ചെയ്യാം.')],
 'എസി സമയം\nവാട്സാപ്പിൽ വാങ്ങി വെയ്ക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകളിൽ എസി പ്രവർത്തിക്കുന്ന സമയം ഒരേപോലെയല്ല. ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് ഇത് വ്യത്യാസപ്പെടാം. ബുക്ക് ചെയ്യുമ്പോൾ സമയം വ്യക്തമായി ചോദിക്കുക. എസി സമയം ചോദിച്ചു വാങ്ങാറുണ്ടോ?',
 cap_en='AC operating hours in houseboats vary by boat and day. Never assume fixed hours; get the AC timings written via WhatsApp from the operator. Do you ask for AC timings before booking?',
 cap_mg='Houseboatil AC timing ellaam boatilum ore pole alla. WhatsAppil msg aayi choodhichu urappu varuthoo. AC timings nannayi choodhikaarundo?')

duo('snd094', 'summer_holiday', 'B', 'office', 'യാത്ര പോകും\nമുൻപ് ഈ വിവരം\nവാട്സാപ്പിൽ വാങ്ങൂ', [('A', 'wide', 'രാഹുലേ, അവധി ദിവസങ്ങളിൽ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'നേഹേ, ചെക്ക് ഇൻ സമയവും ഭക്ഷണ ക്രമവും വാട്സാപ്പിൽ വാങ്ങി വെക്കണം.'), ('A', 'A', 'ഓരോ ദിവസവും ഇവ വ്യത്യാസപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ഗൾഫിലുള്ള ബ്രദർക്ക് ഇത് ഷെയർ ചെയ്തു കൊടുക്കൂ.')],
 'ഗൾഫിലുള്ള ബ്രദർക്ക്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ചെക്ക് ഇൻ സമയം, റൂട്ട്, എസി സമയം എന്നിവ വാട്സാപ്പിൽ വാങ്ങാൻ മറക്കരുത്. ഇത് ഗൾഫിലുള്ള ബ്രദർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always get check-in times, menu options, and routes in writing via WhatsApp before your trip as they vary. Send this to your brother in the Gulf.',
 cap_mg='Yaathra plan cheyyumpol check in time, route, menu ellam WhatsAppil choodhikkuka. Ithu Gulfil ulla brotherku ayachu kodukkoo.')

duo('snt095', 'long_weekend', 'B', 'jetty', '3 കാര്യം:\nതിരക്കുള്ള ദിവസത്തെ\nയാത്ര', [('A', 'wide', 'അജ്മലേ, അവധി ദിവസങ്ങളിൽ ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങി വെക്കുക എന്നതാണ് ആദ്യം ചെയ്യേണ്ടത്.'), ('A', 'A', 'എസി സമയവും ഭക്ഷണ ക്രമവും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങി കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'വിവരങ്ങൾ വാങ്ങൂ\nയാത്ര കളറാക്കൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='തിരക്കുള്ള അവധി ദിവസങ്ങളിൽ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ റൂട്ട്, എസി സമയം, ഭക്ഷണക്രമം എന്നിവ വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ സന്ദേശമായി വാങ്ങി വെക്കുന്നത് യാത്ര എളുപ്പമാക്കും. ഇവ ചോദിക്കാറുണ്ടോ?',
 cap_en='Planning a backwater trip on a long weekend? Always confirm the route, AC hours, and menu details in writing on WhatsApp. Do you double check these details before travel?',
 cap_mg='Rush ulla holidayil yaathra cheyyumpol route, AC timing, food menu ellam WhatsAppil msg aayi vaanguka. Ivathelaam choodhikaarundo?')

