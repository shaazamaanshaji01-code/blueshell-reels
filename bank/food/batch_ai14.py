# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd060', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ എല്ലാ ബോട്ടിലും\nഉണ്ടാകുമോ', [('A', 'wide', 'അജ്മലേ, കരിമീൻ ഫ്രൈ എല്ലാ ദിവസവും കിട്ടുമോ'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ടിലെയും മെനു വ്യത്യസ്തമല്ലേ'), ('A', 'A', 'ഇഷ്ടമുള്ള വിഭവം മുൻകൂട്ടി ചോദിക്കണം'), ('V', 'wide', 'തീരുമാനങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ')],
 'മെനു മാറ്റങ്ങൾ\nമുൻകൂട്ടി അറിയുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='കരിമീൻ പോലുള്ള പ്രത്യേക വിഭവങ്ങൾ എല്ലാ ബോട്ടിലും ഒരേപോലെ ആകണമെന്നില്ല. നിങ്ങളുടെ ബോട്ടിലെ മെനു എന്താണെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.',
 cap_en='Special seafood dishes like pearl spot may not be available on every boat. Always ask for the menu in advance and get it in writing on WhatsApp.',
 cap_mg='കരിമീൻ പോലുള്ള പ്രത്യേക വിഭവങ്ങൾ എല്ലാ ബോട്ടിലും ഒരേപോലെ ആകണമെന്നില്ല. നിങ്ങളുടെ ബോട്ടിലെ മെനു എന്താണെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.')

duo('fdd062', 'special_diet', 'B', 'sunset', 'ഭക്ഷണ അലർജിയുണ്ടോ\nശ്രദ്ധിക്കൂ', [('A', 'wide', 'ലിജോ, ചില വിഭവങ്ങൾ അലർജി ഉണ്ടാക്കാം'), ('V', 'V', 'രശ്മീ, ബോട്ടിൽ ഇത് മാറ്റാൻ പറ്റുമോ'), ('A', 'A', 'ആവശ്യങ്ങൾ യാത്രയ്ക്ക് മുൻപ് പറയണം'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക')],
 'അലർജി കാര്യങ്ങൾ\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണത്തോടുള്ള അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉണ്ടെങ്കിൽ അത് ബോട്ട് അധികൃതരെ മുൻകൂട്ടി അറിയിക്കുക. ഓരോ ബോട്ടിലെയും സൗകര്യങ്ങൾ വ്യത്യസ്തമാണ്. വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='If you have any food allergies or diet needs, inform the operator well in advance. Always get the confirmation in writing on WhatsApp.',
 cap_mg='ഭക്ഷണത്തോടുള്ള അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉണ്ടെങ്കിൽ അത് ബോട്ട് അധികൃതരെ മുൻകൂട്ടി അറിയിക്കുക. ഓരോ ബോട്ടിലെയും സൗകര്യങ്ങൾ വ്യത്യസ്തമാണ്. വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')

duo('fdd064', 'veg_family', 'A', 'home', 'കുടുംബവുമായി വെജ്\nയാത്ര പോകുന്നുണ്ടോ', [('A', 'wide', 'അരുണേ, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രം മതിയോ'), ('V', 'V', 'സ്നേഹേ, മെനുവറിച്ച് ആശയക്കുഴപ്പം ഉണ്ടാകാം'), ('A', 'A', 'ആവശ്യങ്ങൾ വ്യക്തമായി ചോദിക്കണം'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്')],
 'വ്യക്തത വരുത്തുക\nസുഖമായി യാത്ര ചെയ്യുക', topics.CTAS['food'][0], theme='new',
 cap_ml='കുടുംബത്തോടൊപ്പം വെജിറ്റേറിയൻ യാത്ര പോകുമ്പോൾ ഭക്ഷണം വളരെ പ്രധാനമാണ്. ബോട്ടിലെ മെനുവിനെക്കുറിച്ച് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.',
 cap_en='When traveling with family for a vegetarian trip, food details matter. Ask clearly about the menu and get everything in writing on WhatsApp.',
 cap_mg='കുടുംബത്തോടൊപ്പം വെജിറ്റേറിയൻ യാത്ര പോകുമ്പോൾ ഭക്ഷണം വളരെ പ്രധാനമാണ്. ബോട്ടിലെ മെനുവിനെക്കുറിച്ച് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.')

