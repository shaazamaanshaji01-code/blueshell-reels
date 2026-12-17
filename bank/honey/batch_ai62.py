# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd287', 'nri_couple', 'A', 'balcony', 'സൂര്യാസ്തമയ സമയത്ത് ബോട്ട് എവിടെയാകും?', [('A', 'wide', 'വിവേക്, വൈകുന്നേരം സൂര്യാസ്തമയം കാണുമ്പോൾ ബോട്ട് എവിടെയായിരിക്കും?'), ('V', 'V', 'അമ്മൂ, അത് അന്ന് സഞ്ചരിക്കുന്ന റൂട്ടിനെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'എല്ലാ ദിവസവും ഒരേ സ്ഥലത്താണോ ബോട്ട് നിർത്തുന്നത്?'), ('V', 'wide', 'അല്ല, കാലാവസ്ഥയും റൂട്ടും അനുസരിച്ച് സ്ഥലം മാറാം.'), ('V', 'V', 'യാത്ര പുറപ്പെടുന്നതിന് മുൻപ് റൂട്ട് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കാം.')],
 'സൂര്യാസ്തമയ കാഴ്ച\nറൂട്ട് നോക്കി അറിയാം', topics.CTAS['honey'][0], theme='crm',
 cap_ml='സൂര്യാസ്തമയ സമയത്ത് ബോട്ട് എവിടെയായിരിക്കും എന്ന് പലരും ചോദിക്കാറുണ്ട്. റൂട്ടും സമയവും ഓരോ ദിവസവും മാറാൻ സാധ്യതയുണ്ട്. യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചു മനസ്സിലാക്കുക. ബാക്ക്വാട്ടർ യാത്രയിൽ നിങ്ങൾക്ക് ഏറ്റവും ഇഷ്ടപ്പെട്ട കാഴ്ച ഏതാണ്?',
 cap_en='People often wonder where the boat will be during sunset. The route and stopping points vary by day and conditions. Always check the route details in advance. What is your favorite backwater view?',
 cap_mg='Sunset time-il boat evide aayirikkum ennu alukal chodikkarund. Route evide aanennu munpute chodhichu manassilakkuka.')
