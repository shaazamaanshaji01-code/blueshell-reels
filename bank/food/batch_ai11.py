# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd048', 'seafood_lover', 'B', 'canal', 'കരിമീൻ ഫ്രൈ ഉറപ്പ് വരുത്താൻ പറ്റില്ല.\nഎല്ലാ ദിവസവും ഒരേ മെനു വരുന്നില്ല.', [('A', 'wide', 'സുനിലേ, കരിമീൻ ഫ്രൈ കഴിക്കാൻ വന്നു. പക്ഷേ ഞാൻ മെനു ചോദിച്ചില്ല.'), ('V', 'V', 'പ്രിയേ, അത് തെറ്റ്. മത്സ്യം ലഭ്യത പ്രകാരം മാറാം.'), ('A', 'A', 'ഒരു മത്സ്യവുമില്ലെന്ന് വന്നാൽ വിഷമം. മെനു എഴുത്ത് വാങ്ങൂ.'), ('V', 'wide', 'ഇഷ്ടമുള്ള മത്സ്യം ഉണ്ടോ എന്ന് ആദ്യം ചോദിക്കൂ.')],
 'മത്സ്യം ഉണ്ടോ\nആദ്യം ചോദിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='കരിമീൻ ഫ്രൈ എല്ലാ ദിവസവും ഉണ്ടാകില്ല. മത്സ്യ ലഭ്യത പ്രകാരം മെനു മാറാറുണ്ട്. വാട്സ്ആപ്പിൽ മെനു ചോദിച്ച് എഴുത്ത് വാങ്ങുക. നിങ്ങൾക്കിഷ്ടമുള്ള മത്സ്യം ഉണ്ടോ എന്ന് ചോദിച്ചോ?',
 cap_en='Karimeen fry is not available every day. Menus change based on fish availability. Ask for the menu on WhatsApp and get it in writing. Did you ask if your favourite fish is available?',
 cap_mg='Karimeen fry ella divasamum undaakil. Mathsa labhyatha prakaaram menu maaranunnu. WhatsApp-il menu chodi ezhuth vaangakku. Ngingklishthamulla mathsam unda ennum chodichho?')

duo('fdd049', 'first_kerala_meal', 'B', 'ferry', 'കേരള ഊണ് ആദ്യം.\nഎന്ത് കഴിക്കണം എന്ന് അറിയില്ല.', [('A', 'wide', 'ടോണീ, നാട്ടിന്പിറപ്പുകാർക്ക് ഇഷ്ടപ്പെടുന്ന ഭക്ഷണം എന്താണ്?'), ('V', 'V', 'മീരേ, അത് ബോട്ടുകളെപ്പോലെ മാറും. ഒരു നിശ്ചിത മെനു ഇല്ല.'), ('A', 'A', 'സാധാരണ മെനു ചോദിച്ച് എഴുത്ത് വാങ്ങുക.'), ('V', 'wide', 'ഇഷ്ടമുള്ള വിഭവം ഉണ്ടോ എന്ന് ചോദിക്കൂ.')],
 'ഇഷ്ടം ചോദിക്കൂ\nഎഴുത്ത് വാങ്ങൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='കേരള ഭക്ഷണം മൂല്യമായ അനുഭവമാണ്. പക്ഷേ മെനു എല്ലാ ബോട്ടിലും ഒരേപോലെ അല്ല. വാട്സ്ആപ്പിൽ മെനു ചോദിക്കുക. നിങ്ങൾക്ക് ഇഷ്ടമുള്ള വിഭവം ഏതാണ്?',
 cap_en='Kerala food is a valuable experience. But menus are not the same on every boat. Ask for the menu on WhatsApp. Which dish do you like?',
 cap_mg='Kerala bhakshanam mulyamaayam anubhavam. Pakshe menu ella bottilum orepole alla. WhatsApp-il menu chodikukku. Ngingkku ishtamulla vibhavam ethan?')

