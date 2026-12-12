# season: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd115', 'monsoon_lover', 'A', 'veranda', 'മഴ പെയ്യുമോ?\nയാത്രയ്ക്ക് മുൻപ് അറിയാം', [('A', 'wide', 'ബാലാ, മഴക്കാലത്ത് വഞ്ചിയാത്ര പോകുമ്പോൾ മഴ പെയ്യുമോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'ശാന്തേ, അതിന് എന്തെങ്കിലും ഔദ്യോഗിക സംവിധാനം ഉണ്ടോ?'), ('A', 'A', 'ഐഎംഡി വെബ്സൈറ്റ് വഴി കൃത്യമായ കാലാവസ്ഥ വിവരം മുൻകൂട്ടി നോക്കാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് മഴയുടെ വിവരം പരിശോധിക്കുന്നത് നന്നായിരിക്കും.')],
 'ഐഎംഡി വെബ്സൈറ്റ് നോക്കൂ\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ കാലാവസ്ഥ മുൻകൂട്ടി അറിയാൻ ഐഎംഡി വെബ്സൈറ്റ് സഹായിക്കും. യാത്രയ്ക്ക് മുൻപ് മുന്നറിയിപ്പുകൾ പരിശോധിക്കുന്നത് സുരക്ഷിതമായ യാത്രയ്ക്ക് നല്ലതാണ്. മഴക്കാല യാത്രകൾ നിങ്ങൾക്ക് ഇഷ്ടമാണോ?',
 cap_en='Check the official IMD website for weather updates before planning your monsoon trip to Alleppey. Planning ahead ensures a smooth experience. Do you love monsoon trips?',
 cap_mg='Monsoon yathrakku munpu IMD website vazhi kaalavastha ariyaam. Ith safer yathrakku sahaayikkum. Ningalkku monsoon yathra ishtamaano?')

duo('snd117', 'winter_visitor', 'A', 'hotellobby', 'തിരക്കുള്ള സീസണിൽ\nറൂട്ട് മാറുമോ?', [('A', 'wide', 'ജെയ്സൺ, തിരക്കുള്ള ദിവസങ്ങളിൽ ബോട്ട് പോകുന്ന വഴികളിൽ മാറ്റം വരാറുണ്ടോ?'), ('V', 'V', 'നീതൂ, മുൻകൂട്ടി ബുക്ക് ചെയ്യുമ്പോൾ ഇത് ചോദിക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'അതെ, സീസൺ സമയത്ത് ബോട്ടിന്റെ റൂട്ടിൽ വ്യത്യാസങ്ങൾ വരാം.'), ('V', 'wide', 'റൂട്ടും സമയവും വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഉറപ്പുവരുത്തുക.')],
 'റൂട്ടും സമയവും\nവാട്സാപ്പിൽ ഉറപ്പാക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='സീസൺ സമയങ്ങളിൽ കായൽ യാത്രയുടെ റൂട്ടിലും സമയത്തിലും വ്യത്യാസം വരാൻ സാധ്യതയുണ്ട്. കൃത്യമായ വിവരങ്ങൾ ബുക്കിംഗിന് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചറിയുക. ഈ വിവരങ്ങൾ അറിഞ്ഞിരുന്നോ?',
 cap_en='Routes and timings may change during peak seasons. Always clarify and confirm details via WhatsApp before booking. Did you know this tip?',
 cap_mg='Season samayathu route maaraam. Booking munpu WhatsAppil chodichu urappaakkuka. Ee karyam ariyamaayirunno?')

