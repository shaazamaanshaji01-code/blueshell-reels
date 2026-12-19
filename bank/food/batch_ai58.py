# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd276', 'seafood_lover', 'A', 'jetty', 'ബോട്ടിൽ കരിമീൻ ഫ്രൈ കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, നല്ല കരിമീൻ ഫ്രൈ കഴിക്കണം എന്നുണ്ട്. ബോട്ടിൽ ഇത് ഉറപ്പായും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, കരിമീൻ ഉണ്ടോ എന്ന് ബുക്കിംഗിന് മുൻപ് തന്നെ പ്രത്യേകം ചോദിക്കണം.'), ('A', 'A', 'അതെന്താ, എല്ലാ ബോട്ടിലും മീൻ വിഭവങ്ങൾ ഉണ്ടാവില്ലേ?'), ('V', 'wide', 'മീൻ വിഭവങ്ങൾ ഉണ്ടാകും, പക്ഷെ കരിമീൻ തന്നെ വേണമെങ്കിൽ അത് നേരത്തെ പറയണം.'), ('V', 'V', 'ചിലർക്ക് കടൽ വിഭവങ്ങൾ വേറെ വേണമെന്നുണ്ടാകും. അതും എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'മനസ്സിലായി, എന്നാലേ അവിടെ ചെന്നിട്ട് നിരാശപ്പെടേണ്ടി വരില്ലല്ലോ.')],
 'ഇഷ്ടമുള്ള വിഭവങ്ങൾ\nനേരത്തെ അറിയിക്കാം', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ കരിമീൻ ഫ്രൈ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? എല്ലാ ബോട്ടിലും ഒരേ മീൻ ആയിരിക്കില്ല വിളമ്പുന്നത്. ബുക്ക് ചെയ്യുമ്പോൾ നിങ്ങളുടെ താല്പര്യം അവരെ അറിയിച്ച് എഴുതി വാങ്ങുക. നിങ്ങൾക്ക് മീൻ വിഭവങ്ങൾ ഇഷ്ടമാണോ?',
 cap_en='Want to try Pearl Spot fish on your houseboat? Not all boats serve the same menu. Make sure to specify your seafood preferences and get it in writing during booking. Do you love seafood?',
 cap_mg='Houseboat-il Karimeen fry veno? Ellathilum ore pole aakilla. Booking samayathu thanne ningalkku ishtamulla seafood-ne patti chodichu urappikkaam. Ningalkku seafood ishtamaano?')

duo('fdd277', 'veg_family', 'B', 'veranda', 'ഞങ്ങൾ വെജിറ്റേറിയൻ ഫാമിലിയാണ്.\nബോട്ടിൽ ഫുഡ്?', [('A', 'wide', 'ബാലാ, ഞങ്ങളുടെ ഫാമിലി വെജിറ്റേറിയൻ ആണ്. ബോട്ടിൽ അതിനുള്ള സൗകര്യം ഉണ്ടാവുമോ?'), ('V', 'V', 'ശാന്തേ, തീർച്ചയായും, പക്ഷെ വെജ് ഭക്ഷണം മാത്രമേ പാടുള്ളൂ എന്ന് നേരത്തെ പറയണം.'), ('A', 'A', 'ഓരോ ബോട്ടിലും വെജിറ്റേറിയൻ മെനുവിൽ വ്യത്യാസം ഉണ്ടാകുമോ?'), ('V', 'wide', 'ഉണ്ടാകും. ചോറ്, സാമ്പാർ, തോരൻ എന്നിവയ്ക്ക് പുറമെ സ്പെഷ്യൽ ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'വെജിറ്റേറിയൻ ഫാമിലി ആണെന്ന് ബുക്കിംഗ് സമയത്ത് മെസ്സേജ് ആയി നൽകാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ കൃത്യമായ പ്ലാനിംഗോടെ പോകാം.')],
 'വെജ് മെനു\nനേരത്തെ പറയാം', topics.CTAS['food'][0], theme='new',
 cap_ml='വെജിറ്റേറിയൻ ഫാമിലിക്ക് ഹൗസ്ബോട്ട് യാത്ര ആസ്വദിക്കാനാകുമോ? തീർച്ചയായും! പക്ഷെ നിങ്ങളുടെ ഭക്ഷണ രീതി ബുക്കിംഗ് സമയത്ത് തന്നെ വ്യക്തമായി പറയണം. നിങ്ങളുടെ ഫാമിലിക്ക് വെജ് ആണോ ഇഷ്ടം?',
 cap_en='Can vegetarian families enjoy a houseboat trip? Yes! Just make sure to communicate your dietary preferences clearly at the time of booking. Does your family prefer veg food?',
 cap_mg='Veg family-ku houseboat trip enjoy cheyyaan pattumo? Pinne entha! Booking samayathu ningalude food preference vyakthamayi parayanam. Ningalude family-ku veg aano ishtam?')

duo('fdd280', 'seafood_lover', 'A', 'canal', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്ന\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ടിൽ ഞങ്ങൾക്ക് ഇഷ്ടമുള്ള കടൽ വിഭവങ്ങൾ ഓർഡർ ചെയ്യാമോ?'), ('V', 'V', 'പ്രിയേ, ചില ബോട്ടുകളിൽ നമ്മൾ ആവശ്യപ്പെടുന്ന വിഭവങ്ങൾ വാങ്ങി തരാറുണ്ട്.'), ('A', 'A', 'അതിന് നമ്മൾ അധികമായി എന്തെങ്കിലും ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ നിങ്ങളുടെ ഇഷ്ടങ്ങൾ പറയുക. അവർക്ക് അത് എത്തിക്കാൻ പറ്റുമോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'മീൻ വിഭവങ്ങൾ ഓരോ ബോട്ടിലും ഓരോ ദിവസവും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ കൃത്യമായി ചോദിച്ചു തന്നെ ബുക്ക് ചെയ്യണം.')],
 'കടൽ വിഭവങ്ങൾ\nഇഷ്ടമുള്ളവർക്ക്', topics.CTAS['food'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ വ്യത്യസ്തമായ മീൻ വിഭവങ്ങൾ കഴിക്കാൻ ആഗ്രഹിക്കുന്നവർക്കായി ഈ ടിപ്സ്. ഓരോ ബോട്ടിലും മെനു വ്യത്യസ്തമായിരിക്കും. ഈ വീഡിയോ മീൻ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Love seafood? Houseboat menus vary, so always confirm your favorite fish dishes in advance. Send this video to a friend who loves seafood!',
 cap_mg='Houseboat-il variety seafood kazhikkan aagrahikkunnavarkkayi ee tips. Menu ellaidathum ore pole aavilla. Ee video seafood ishtappudunna koottukaaranu ayachu kodukku.')

