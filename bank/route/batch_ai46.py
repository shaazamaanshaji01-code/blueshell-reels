# route: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd186', 'lake_vs_canal', 'A', 'canal', 'വെമ്പനാട് കായലാണോ ചെറിയ തോടാണോ?', [('A', 'wide', 'സുനിലേ, വെമ്പനാട് കായലും ചെറിയ തോടും ഒരുപോലെ കാണാമോ?'), ('V', 'V', 'പ്രിയേ, അല്ല, വലിയ വ്യത്യാസമുണ്ട്. വെമ്പനാട് വലിയ കായലാണ്.'), ('A', 'A', 'എന്ന്പോയാൽ ഏതാണ് നല്ലത്?'), ('V', 'wide', 'നിങ്ങൾക്ക് വലിയ വെള്ളം വേണോ, നാട്ടിൻപുറം കാഴ്ചകൾ വേണോ എന്ന് തീരുമാനിക്കണം.'), ('V', 'V', 'ഈ പ്രശ്നം ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിച്ചാൽ മതി.'), ('A', 'wide', 'ശരി, ഞാൻ എന്റെ സുഹൃത്തിനും ഇത് അയച്ചു കൊടുക്കാം.')],
 'നിങ്ങളുടെ താൽപര്യം മാത്രം\nറൂട്ട് തീരുമാനിക്കും.', topics.CTAS['route'][0], theme='faq',
 cap_ml='വെമ്പനാട് കായലും ചെറിയ തോടും വ്യത്യസ്തമാണ്. നിങ്ങൾക്ക് ഏതാണ് ഇഷ്ടമെന്ന് ചോദിക്കുക. നിങ്ങളുടെ സുഹൃത്തിനും ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Vembanad lake and small canals are different. Ask which one you prefer. Send this to your friend too.',
 cap_mg='Vembanad kayalum cherya thodum vyatyastamaanaa. Ningeekka ethaanu ishtamennon chodikku. Ningeekka suhruhtinnum ithu aayachu kodukku.')

duo('rtd187', 'village_life', 'B', 'houseboat', 'കുട്ടനാട് പാടങ്ങൾ കാണാൻ റൂട്ട് ഉണ്ടോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടനാട് പാടങ്ങൾ കാണാൻ റൂട്ട് ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഉണ്ട്, പക്ഷേ ഓരോ ദിവസവും മാറ്റമുണ്ടാകാം.'), ('A', 'A', 'എന്തുകൊണ്ട് മാറും?'), ('V', 'wide', 'വെള്ളത്തിന്റെ നിലയും സീസണും അനുസരിച്ച് റൂട്ട് മാറാം.'), ('V', 'V', 'അന്ന് ഏത് പ്രദേശം കവർ ചെയ്യും എന്ന് എഴുതി ചോദിക്കുക.'), ('A', 'wide', 'അറിഞ്ഞു. ഞാൻ വിശദമായി ചോദിക്കാം.')],
 'മഴക്കാലത്ത് റൂട്ട്\nപൂർണ്ണമായി മാറാം.', topics.CTAS['route'][0], theme='new',
 cap_ml='കുട്ടനാട് പാടങ്ങൾ കാണാൻ റൂട്ട് ശ്രദ്ധിക്കണം. സീസൺ അനുസരിച്ച് മാറ്റമുണ്ടാകാം. നിങ്ങൾക്ക് ഏത് കാഴ്ചയാണ് കൂടുതൽ ഇഷ്ടം?',
 cap_en='Pay attention to the route to see Kuttanad fields. It may change according to the season. Which view do you prefer more?',
 cap_mg='Kuttanad paadungal kaanaanaa route shraddhikkunaam. Season anusariyil maatamundaakam. Ningeekka etha kaaazhchaan koooduthil ishtam?')
