# group: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd029', 'college_friends', 'B', 'canal', 'ഏറ്റവും കൂടുതൽ കിട്ടുന്ന ആവശ്യം\nപാട്ട് വെക്കാനാണ്.\nഎന്നാൽ നിയമം എന്ത്?', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാനുള്ള നിയമം എന്താണ്?'), ('V', 'V', 'പ്രിയേ, അത് ബോട്ടിന്റെയും ഓപ്പറേറ്ററിന്റെയും നിയമം അനുസരിച്ച് മാറും.'), ('A', 'A', 'സംഗീതത്തിനുള്ള നിയമം മുൻകൂട്ടി ചോദിച്ചറിഞ്ഞാൽ നല്ലതാണ്.'), ('V', 'wide', 'ലിഖിതമായി എടുത്താൽ പ്രശ്നങ്ങൾ ഒഴിയാം.')],
 'നിയമം അറിഞ്ഞാൽ\nയത്രി സുഖകരം', topics.CTAS['group'][0], theme='crm',
 cap_ml='കോളേജ് ബാഡ്ഡിസുമായുള്ള യാത്രയിൽ പാട്ട് ആസ്വദിക്കാൻ ആഗ്രഹിക്കുന്നവർ ഇത് ശ്രദ്ധിക്കൂ. ബോട്ടിനുള്ളിൽ പാട്ടിനുള്ള നിയമം മുൻകൂട്ടി അറിഞ്ഞിരിക്കണം. നിങ്ങൾക്കും പാട്ട് വേണ്ടിയോ?',
 cap_en='College buddies traveling together often want to play music. Know the music rules on the boat in advance. Do you want to play music too?',
 cap_mg='College buddies travelil patth aaswadikkaan aagradikkuvarkku enthu niammu mundu kurikunnam. Boatil patthin niammu munduki kurikkam. Ningeikum patth vendiyo?')

duo('grd030', 'bachelor_trip', 'A', 'veranda', 'ആളെണ്ണം മാറുമ്പോൾ\nഎന്ത് ചെയ്യണം?\nഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബാലാ, യാത്രയ്ക്കിടയിൽ ആളെണ്ണം കൂടിയാലോ കുറഞ്ഞാലോ?'), ('V', 'V', 'ശാന്തേ, അത് ബുക്കിംഗ് ഉറപ്പ് കഴിഞ്ഞാൽ മാറ്റം വരുത്താനാകില്ല.'), ('A', 'A', 'ആളെണ്ണം മാറുമ്പോൾ എന്ത് ചെയ്യണമെന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'ലിഖിതമായി ഉത്തരം എടുക്കുക.')],
 'മാറ്റങ്ങൾ മുൻകൂട്ടി\nഅറിഞ്ഞിരിക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് യാത്രകളിൽ ആളെണ്ണം മാറാൻ സാധ്യതയുണ്ട്. അത്തരം സന്ദർഭങ്ങളിൽ എന്ത് ചെയ്യണമെന്ന് ഓപ്പറേറ്ററിൽ നിന്ന് ചോദിക്കണം. നിങ്ങൾക്ക് ഇത് ശ്രദ്ധിക്കേണ്ടതുണ്ടോ?',
 cap_en='Group sizes might change. Ask the operator what happens if the number of guests changes. Do you need to know this?',
 cap_mg='Group travelil aaleknam maaran sadhyatha undu. Atharam sandarbhalil enthu cheryanm operatoril ninnu chodikunam. Ningeikku enthu shradhikkenda undo?')

duo('grd031', 'big_gang', 'A', 'home', 'രണ്ട് ബോട്ട് വേണ്ടിയാൽ\nഎങ്ങനെ കോർഡിനേറ്റ്\nചെയ്യാം?', [('A', 'wide', 'അരുണേ, വലിയ ഗ്രൂപ്പിന് രണ്ട് ബോട്ട് വേണ്ടിയാലോ?'), ('V', 'V', 'സ്നേഹേ, അത് ബുക്കിംഗ് ചെയ്യുമ്പോൾ തന്നെ അറിയിക്കണം.'), ('A', 'A', 'രണ്ട് ബോട്ടിനും ഒരേ സമയം ലഭ്യമാകുമോ എന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'ലിഖിതമായി ഉറപ്പാക്കുക.')],
 'കോർഡിനേഷൻ\nമുൻകൂട്ടി ചെയ്യൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് രണ്ട് ബോട്ട് വേണ്ടി വരാം. അത്തരം സന്ദർഭങ്ങളിൽ കോർഡിനേഷൻ മുൻകൂട്ടി ചെയ്യണം. നിങ്ങൾക്ക് ഇത് ഉപയോഗിക്കേണ്ടതുണ്ടോ?',
 cap_en='Large groups might need two boats. Coordinate in advance for such cases. Do you need to use this?',
 cap_mg='Bali groupkku randu boat vendi vaaram. Atharam sandarbhalil coordination mundu cheyyan. Ningeikku enthu upayogikkenda undo?')

duo('grt032', 'college_friends', 'A', 'park', '3 കാര്യം: ഗ്രൂപ്പ് യാത്ര\nപ്ലാൻ ചെയ്യുമ്പോൾ\nഇത് ചെയ്യൂ', [('A', 'wide', 'അനന്തു, ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ചെയ്യണം.'), ('V', 'V', 'ഗായത്രീ, ആളെണ്ണം, ബ്രേക്ക് റൂം, നിയമം എന്നിവ ചോദിക്കണം.'), ('A', 'A', 'ഓപ്പറേറ്ററിൽ നിന്ന് ലിഖിതമായി ഉത്തരം എടുക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'ലിഖിതം\nസുരക്ഷിതം', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ചെയ്യണം. ആളെണ്ണം, ബ്രേക്ക് റൂം, നിയമം എന്നിവ ചോദിക്കണം. നിങ്ങൾക്ക് ഇത് പ്ലാൻ ചെയ്യാൻ സഹായിക്കും.',
 cap_en='Do 3 things when planning group travel. Ask about guests, bedrooms, and rules. This will help you plan.',
 cap_mg='Group travel plan cheyumpan 3 karyam cheyyanam. Aaleknam, bedroom, niammu ennu chodikunam. Ningeikku enthu plan cheyan sahayikkum.')

