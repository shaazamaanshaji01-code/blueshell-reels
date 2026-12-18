# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd264', 'village_life', 'B', 'canal', 'കടലിനേക്കാൾ താഴെയുള്ള\nപാടങ്ങൾ കുട്ടനാട്ടിൽ കാണണോ?', [('A', 'wide', 'സുനിലേ, കുട്ടനാട്ടിൽ കടൽ നിരപ്പിനേക്കാൾ താഴെ കൃഷി ചെയ്യുന്ന പാടങ്ങൾ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും, പക്ഷെ എല്ലാ ബോട്ടുകളും ആ റൂട്ടിലേക്ക് പോകണമെന്നില്ല.'), ('A', 'A', 'അതെന്താ അങ്ങനെ, എല്ലാം ഒരേ റൂട്ട് അല്ലെ?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിനും പോകാൻ പറ്റുന്ന വഴിയിലും സമയത്തിലും വ്യത്യാസം വരാം.'), ('V', 'V', 'കുട്ടനാടൻ പാടശേഖരങ്ങൾ കാണണമെങ്കിൽ ആ റൂട്ട് കവർ ചെയ്യുമോ എന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ആ റൂട്ട് ഉള്ള ബോട്ട് തന്നെ നോക്കാം, അത് കാണാൻ നല്ല ഭംഗിയായിരിക്കും.')],
 'കുട്ടനാടൻ പാടങ്ങൾ കാണാൻ\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml="ആലപ്പുഴയിലെ ഏറ്റവും വലിയ പ്രത്യേകതയാണ് കടലിനേക്കാൾ താഴെയുള്ള പാടങ്ങൾ. ഈ റൂട്ട് നിങ്ങളുടെ യാത്രയിൽ ഉണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക. കൂടുതൽ വിവരങ്ങൾക്ക് 'ROUTE' എന്ന് കമന്റ് ചെയ്യൂ.",
 cap_en="Want to see the paddy fields below sea level in Kuttanad? Make sure your boat route covers it. Comment 'ROUTE' for more info.",
 cap_mg="Kuttanadile padangal kaanan route munbe chodikkanam. Ellaa boat-um ee vazhi pokilla. Kooduthal ariyan 'ROUTE' ennu comment cheyyoo.")

duo('rtd266', 'photo_route', 'A', 'sunset', 'നല്ല ഫോട്ടോസ് കിട്ടാൻ\nഏത് റൂട്ടാണ് നല്ലത്?', [('A', 'wide', 'ലിജോ, ഇൻസ്റ്റഗ്രാമിൽ ഇടാൻ നല്ല ഫോട്ടോസ് കിട്ടുന്ന റൂട്ട് ഏതാണ്?'), ('V', 'V', 'രശ്മീ, അസ്തമയം കാണാൻ പറ്റുന്ന വെമ്പനാട് കായൽ റൂട്ടാണ് അതിന് ഏറ്റവും നല്ലത്.'), ('A', 'A', 'തോടുകൾ വഴിയുള്ള യാത്രയിൽ നല്ല പടങ്ങൾ കിട്ടില്ലേ?'), ('V', 'wide', 'കിട്ടും, പക്ഷെ ആകാശത്തിന്റെ ഭംഗി നന്നായി കിട്ടുക തുറസ്സായ കായലിൽ നിന്നാണ്.'), ('V', 'V', 'നിങ്ങൾ പോകുന്ന സമയത്ത് സൂര്യൻ മറയുന്നത് കാണാൻ പറ്റുമോ എന്ന് ചോദിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ഗോൾഡൻ അവർ മിസ്സ് ആവാത്ത ഒരു റൂട്ട് തന്നെ ചോദിക്കാം.')],
 'ഫോട്ടോ എടുക്കാൻ പറ്റിയ\nസമയം ചോദിക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml="ആലപ്പുഴയിൽ നല്ല ഫോട്ടോകൾ എടുക്കാൻ ആഗ്രഹമുണ്ടോ? വെമ്പനാട് കായലിലെ അസ്തമയം അതിന് മികച്ചതാണ്. റൂട്ട് അറിയാൻ 'ROUTE' എന്ന് കമന്റ് ചെയ്യൂ.",
 cap_en="Looking for the best photo spots in Alleppey? A sunset cruise on Vembanad lake is perfect. Comment 'ROUTE' for more details.",
 cap_mg="Nalla photos edukkan Vembanad lake sunset route aanu nallath. Route ariyan 'ROUTE' ennu comment cheyyoo.")
