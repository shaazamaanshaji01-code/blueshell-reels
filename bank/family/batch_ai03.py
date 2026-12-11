# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd012', 'kids_small', 'B', 'houseboat', 'കുട്ടികൾക്ക് എസി കിട്ടാൻ സമയം നോക്കണം', [('A', 'wide', 'ബൈജൂ, കുട്ടികളുമായി പോകുമ്പോൾ എസി സമയം ശ്രദ്ധിക്കാറില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും ഒരേ സമയം എസി കിട്ടുമോ?'), ('A', 'A', 'ബോട്ടുകൾ അനുസരിച്ച് എസി സമയങ്ങൾ മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങുക.')],
 'കൃത്യമായ സമയം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ എസി സമയങ്ങളെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്. അതിനാൽ യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചറിയൂ.',
 cap_en='Many people have doubts about AC timings when traveling with kids. Each boat has different rules. So always check before your trip.',
 cap_mg='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ എസി സമയങ്ങളെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കാൻ ഷെയർ ചെയ്യൂ.')

duo('fmd015', 'first_family_trip', 'A', 'homestay', 'ആദ്യ യാത്രയിൽ റൂട്ട് മാറാറുണ്ടോ?', [('A', 'wide', 'ജോമോനേ, ആദ്യമായി കുടുംബത്തോടൊപ്പം പോകുമ്പോൾ വഴികൾ അറിയാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ടീനേ, ഏത് റൂട്ടിലൂടെയാണ് ബോട്ട് പോവുക?'), ('A', 'A', 'റൂട്ടുകളും ക്രൂയിസിംഗ് സമയവും ഓരോ ദിവസവും മാറാം.'), ('V', 'wide', 'ആദ്യം തന്നെ റൂട്ട് ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'റൂട്ട് വിവരങ്ങൾ\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുന്നവർ റൂട്ടിനെക്കുറിച്ചും സമയത്തെക്കുറിച്ചും കൃത്യമായ ധാരണ ഉണ്ടാക്കണം.',
 cap_en='First-time family houseboat travelers should have a clear idea about routes and timings.',
 cap_mg='ആദ്യമായി കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുന്നവർ റൂട്ടിനെക്കുറിച്ചും സമയത്തെക്കുറിച്ചും കൃത്യമായ ധാരണ ഉണ്ടാക്കണം.')

duo('fmd017', 'first_family_trip', 'A', 'home', 'കുടുംബ യാത്രയ്ക്ക് ഈ വീഡിയോ അയക്കൂ', [('A', 'wide', 'അരുണേ, ആദ്യമായി കുടുംബവുമായി യാത്ര ചെയ്യാൻ ആലോചിക്കുന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, എല്ലാ വിവരങ്ങളും മുൻകൂട്ടി അറിയാൻ ആർക്കാണ് താൽപ്പര്യമുള്ളത്?'), ('A', 'A', 'ചെക്ക് ഇൻ സമയവും റൂട്ടും ഓരോ ദിവസവും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് രേഖയായി വാങ്ങുക.')],
 'കുടുംബ യാത്ര 계획 ചെയ്യുന്ന\nകൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='കുടുംബത്തോടൊപ്പം ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this video with friends who are planning a first-time houseboat trip with their family.',
 cap_mg='കുടുംബത്തോടൊപ്പം ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.')

