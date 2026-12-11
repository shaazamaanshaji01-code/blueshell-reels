# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd026', 'veg_family', 'A', 'kitchen', 'വെജ് ചോദിച്ചില്ലേ\nമലയാളി മീൽ തന്നേ\nഎന്റെ കുടുംബം വിഷമിക്കും', [('A', 'wide', 'രാജേഷേ, ഞങ്ങൾ വെജ് ആണ്. ബോട്ടിൽ ഫുഡ് എങ്ങനെയിരിക്കും?'), ('V', 'V', 'ബിന്ദൂ, എല്ലാ ബോട്ടിലും ഒരേ മെനു ഇല്ല. ചോദിക്കണോ?'), ('A', 'A', 'വെജ് ഓപ്ഷൻ വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ. അതാണ് സുരക്ഷിതം.'), ('V', 'wide', 'വെജ് ആണെന്ന് എഴുതി വാങ്ങണം.')],
 'വെജ് ചോദ്യം\nമുന്നോട്ട് ചോദിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ കുടംബങ്ങൾക്ക് ബോട്ടിൽ ഭക്ഷണം അറിയണം. മെനു വേരേറേ ബോട്ടിൽ വെത്യസ്തം. വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.',
 cap_en='Vegetarian families need to know boat food. Menus vary by boat. Get it in writing on WhatsApp.',
 cap_mg='Veg families must ask about food. Menus change per boat. Confirm via WhatsApp.')

duo('fdd027', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ ഫ്രൈ\nഎല്ലാ ബോട്ടിലും\nഉണ്ടെന്ന് കരുതരുത്', [('A', 'wide', 'അജ്മലേ, കരിമീൻ ഫ്രൈ എല്ലാ ബോട്ടിലും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, അല്ല. മെനു ദിവസം മാറും. ചോദിക്കണോ?'), ('A', 'A', 'ഈ ദിവസം കരിമീൻ ഉണ്ടോ എന്ന് എഴുതി ചോദിക്കൂ.'), ('V', 'wide', 'മെനു ചോദിക്കാൻ മറക്കരുത്.')],
 'കരിമീൻ ഉടെ\nചോദിച്ചേ മതി', topics.CTAS['food'][0], theme='new',
 cap_ml='കരിമീൻ ഫ്രൈ എല്ലാ ബോട്ടിലും ഉണ്ടാകണമെന്നില്ല. മെനു ദിവസം മാറും. ഉണ്ടോ എന്ന് എഴുതി ചോദിക്കൂ.',
 cap_en='Karimeen fry is not on every boat. Menus change daily. Ask in writing if it is available.',
 cap_mg='Karimeen is not always available. Menus change daily. Ask via WhatsApp.')

duo('fdd028', 'kids_food', 'B', 'balcony', 'കുട്ടിക്ക് എരിവ്\nവേണ്ട. ബോട്ടിൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'വിവേക്, എന്റെ കുട്ടിക്ക് എരിവ് ഇഷ്ടമില്ല. ബോട്ടിൽ ഭക്ഷണം?'), ('V', 'V', 'അമ്മൂ, കുട്ടികൾക്കുള്ള പ്രത്യേക ഭക്ഷണം ഉണ്ടോ?'), ('A', 'A', 'കുട്ടികൾക്കുള്ള ഭക്ഷണം എഴുതി വാങ്ങൂ. അലർജിയുണ്ടെങ്കിൽ പറയൂ.'), ('V', 'wide', 'കുട്ടികൾക്കുള്ള ഭക്ഷണം എഴുതി വാങ്ങൂ.')],
 'കുട്ടിക്ക് മീൽ\nഎഴുതി വാങ്ങൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='കുട്ടികൾക്ക് എരിവ് ഇഷ്ടമില്ലെങ്കിൽ? പ്രത്യേക ഭക്ഷണം എഴുതി വാങ്ങൂ. അലർജിയുണ്ടെങ്കിൽ മുന്നോട്ട് പറയൂ.',
 cap_en='If kids dislike spicy food? Get special meals in writing. Mention allergies beforehand.',
 cap_mg='If kids hate spice? Get special meal in writing. Mention allergies first.')

duo('fdd029', 'special_diet', 'B', 'home', 'അലർജിയുള്ളവർക്ക്\nബോട്ടിൽ ഭക്ഷണം\nഎങ്ങനെ?', [('A', 'wide', 'അരുണേ, എനിക്ക് അലർജി ഉണ്ട്. ബോട്ടിൽ ഭക്ഷണം കഴിക്കാനാകില്ലേ?'), ('V', 'V', 'സ്നേഹേ, അലർജിയുള്ളവർക്ക് പ്രത്യേക ഭക്ഷണം തയാറാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'അലർജി എഴുതി പറയൂ. സുരക്ഷിതം വേണം.'), ('V', 'wide', 'അലർജി എഴുതി വാങ്ങൂ.')],
 'അലർജി എഴുതി\nസുരക്ഷിതം', topics.CTAS['food'][0], theme='faq',
 cap_ml='അലർജിയുള്ളവർക്ക് ബോട്ടിൽ ഭക്ഷണം എങ്ങനെ? അലർജി എഴുതി പറയൂ. സുരക്ഷിതം വേണം.',
 cap_en='How to eat on boat with allergies? Mention allergies in writing. Safety is important.',
 cap_mg='Eating with allergies? Write down allergies. Safety first.')

duo('fdd031', 'veg_family', 'B', 'veranda', 'വെജ് ആണെന്ന്\nഎഴുതി വാങ്ങി\nഇല്ലെങ്കിൽ വിഷമം', [('A', 'wide', 'ബാലാ, വെജ് ആണെന്ന് എഴുതി വാങ്ങിയില്ല. ഇപ്പോൾ മീൽ തന്നേ.'), ('V', 'V', 'ശാന്തേ, വെജ് ചോദിക്കാൻ മറന്നാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'വെജ് ചോദിക്കാൻ മറക്കരുത്. എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'വെജ് എഴുതി വാങ്ങൂ.')],
 'വെജ് എഴുതി\nവാങ്ങൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജ് ആണെന്ന് എഴുതി വാങ്ങിയോ? ഇല്ലെങ്കിൽ മീൽ തന്നേ. നിങ്ങളുടെ വെജ് സ്ട്രിക്റ്റ് സിസ്റ്ററിനോട് ഇത് അയയ്ക്കൂ.',
 cap_en='Did you get veg in writing? If not, you get non-veg. Send this to your strict veg sister.',
 cap_mg='Got veg in writing? If not, non-veg comes. Send this to your strict veg sister.')

