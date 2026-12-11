# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd069', 'village_life', 'B', 'canal', 'ഗ്രാമപ്രദേശങ്ങൾ കാണാൻ\nഏത് വഴി നോക്കണം?', [('A', 'wide', 'സുനിലേ, എല്ലാ വഴികളും ഒരേപോലെയല്ല.'), ('V', 'V', 'പ്രിയേ, പിന്നെ എങ്ങനെ അറിയും?'), ('A', 'A', 'സമയം അനുസരിച്ച് റൂട്ട് മാറും.'), ('V', 'wide', 'വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ഗ്രാമക്കാഴ്ചകൾ\nചോദിച്ചറിയുക', topics.CTAS['route'][0], theme='new',
 cap_ml='ഗ്രാമജീവിതം കാണാൻ ആഗ്രഹിക്കുന്നവർ റൂട്ട് എങ്ങനെയെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കേണ്ടതാണ്. ഓരോ ബോട്ടിന്റെയും സമയം അനുസരിച്ച് വഴികൾ മാറാറുണ്ട്. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Those wanting to see village life should ask about the route in advance. Routes can change based on the boat and timing. Send this information to your friends.',
 cap_mg='Gramajeevitham kanan agrahikkunnavar route enganeyennu munkootti chodichu manassilakkendatanu. Oro bottinteyum samayam anusarichu vazhikal mararundu. Ee vivaram ningalude kuttukarkku ayachu kodukku.')

duo('rtd070', 'photo_route', 'A', 'sunset', 'നല്ല കാഴ്ചകൾക്കായി\nറൂട്ട് പ്രധാനമാണ്.', [('A', 'wide', 'ലിജോ, ഏത് വഴിയാണ് പോകുന്നത്?'), ('V', 'V', 'രശ്മീ, അത് ഓരോ ദിവസവും മാറാറുണ്ട്.'), ('A', 'A', 'നിങ്ങൾ പോകുന്ന വഴി ചോദിക്കുക.'), ('V', 'wide', 'എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'കാഴ്ചകൾക്കായി\nറൂട്ട് നോക്കുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='നല്ല ഫോട്ടോകളും കാഴ്ചകളും കിട്ടാൻ ബോട്ട് പോകുന്ന വഴി പ്രധാനമാണ്. ജലനിരപ്പും സീസണും അനുസരിച്ച് റൂട്ടിൽ മാറ്റങ്ങൾ വരാം. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='The route is important for good photos and views. Changes can happen based on water levels and season. Send this information to your friends.',
 cap_mg='Nalla photokalum kazhchakalum kittan botu pokuna vazhi pradhanamanu. Jalanirappum seasonum anusarichu routil matangal varam. Ee vivaram ningalude kuttukarkku ayachu kodukku.')

duo('rtd071', 'short_time', 'B', 'balcony', 'സമയം കുറവാണെങ്കിൽ\nറൂട്ട് എങ്ങനെയെന്ന് അറിയാമോ?', [('A', 'wide', 'വിവേക്, എല്ലാം കാണാൻ പറ്റുമോ?'), ('V', 'V', 'അമ്മൂ, സമയം വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'ട്രെയിൻ സമയം പോലെയാണ്.'), ('V', 'wide', 'റൂട്ട് മുൻകൂട്ടി ചോദിക്കുക.')],
 'സമയം നോക്കി\nയാത്ര ചെയ്യുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='യാത്രയ്ക്ക് സമയം കുറവാണെങ്കിൽ റൂട്ട് എങ്ങനെയെന്ന് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. എല്ലാ സ്ഥലങ്ങളും ചുരുങ്ങിയ സമയത്ത് കാണാൻ കഴിഞ്ഞെന്ന് വരില്ല. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='If you have less time for the trip, ask clearly about the route. You might not cover everything in a short time. Send this information to your friends.',
 cap_mg='Yathraykku samayam kuravanengil route enganeyennu krithyamayi chodichu manassilakkanam. Ella sthalangalum churungiya samayathu kanan kazhinjennu varilla. Ee vivaram ningalude kuttukarkku ayachu kodukku.')
