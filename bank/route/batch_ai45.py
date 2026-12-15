# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd184', 'lake_vs_canal', 'A', 'houseboat', 'വെമ്പനാട് കായൽ വേണോ അതോ\nനാട്ടിൻപുറത്തെ തോടുകൾ വേണോ?', [('A', 'wide', 'ബൈജൂ, ആലപ്പുഴയിൽ വലിയ കായലിലൂടെ പോകാനാണോ അതോ ചെറിയ തോടിലൂടെ പോകാനാണോ നല്ലത്?'), ('V', 'V', 'ലക്ഷ്മീ, രണ്ടിനും അതിന്റേതായ ഭംഗിയുണ്ട്, പക്ഷെ ബോട്ടുകൾക്ക് എല്ലായിടത്തും പോകാൻ കഴിയില്ല.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? എല്ലാ ബോട്ടും എല്ലായിടത്തും പോകില്ലേ?'), ('V', 'wide', 'വലിയ ഹൗസ് ബോട്ടുകൾക്ക് ചെറിയ തോടുകളിലേക്ക് കയറാൻ പ്രായോഗികമായി ബുദ്ധിമുട്ടുണ്ട്.'), ('V', 'V', 'ഏതൊക്കെ ഏരിയ കവർ ചെയ്യുമെന്ന് ബുക്കിംഗിന് മുൻപ് ലിസ്റ്റായി ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അപ്പോൾ റൂട്ട് അനുസരിച്ച് വേണം ബോട്ട് തിരഞ്ഞെടുക്കാൻ അല്ലേ?')],
 'റൂട്ട് നോക്കി മാത്രം\nബോട്ട് ബുക്ക് ചെയ്യുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='ഹൗസ് ബോട്ട് യാത്രയിൽ വലിയ കായലാണോ ചെറിയ തോടുകളാണോ നിങ്ങൾക്ക് ഇഷ്ടം? റൂട്ട് ഓരോ ബോട്ടിനും വ്യത്യസ്തമായിരിക്കും. യാത്രയ്ക്ക് മുൻപ് റൂട്ട് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Vembanad lake or narrow canals? Every houseboat has its own route limitations. Always ask for the coverage area in writing before you finalize your booking.',
 cap_mg='House boat yathrayil valiya kayal aano cheriya thodukal aano ningalkku ishtam? Route oro boat-num vyathyasthamayirikkum. Yathraykk munpu route chodichu manassilakkoo.')
