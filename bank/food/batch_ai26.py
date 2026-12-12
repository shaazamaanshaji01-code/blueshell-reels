# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd128', 'special_diet', 'B', 'kitchen', 'ഭക്ഷണ അലർജിയുള്ളവർ\nബോട്ടിൽ കഷ്ടപ്പെടാൻ\nസാധ്യതയുണ്ടോ?', [('A', 'wide', 'രാജേഷേ, ചിലർക്ക് പ്രത്യേക ഭക്ഷണക്രമവും അലർജിയുമൊക്കെ ഉണ്ടാകാം.'), ('V', 'V', 'ബിന്ദൂ, ഇത് ബോട്ടിൽ എങ്ങനെ പറയും?'), ('A', 'A', 'നിങ്ങളുടെ ഡയറ്റ് ആവശ്യങ്ങൾ യാത്രയ്ക്ക് മുൻപ് വ്യക്തമാക്കുക.'), ('V', 'wide', 'അത് നൽകാൻ കഴിയുമോ എന്ന് ചോദിച്ചറിയുക.')],
 'അലർജി വിവരം\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഭക്ഷണ അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉള്ളവർ അത് യാത്രയ്ക്ക് മുൻപ് തന്നെ ഓപ്പറേറ്ററോട് പറയാൻ ശ്രദ്ധിക്കുക. ഓരോ ബോട്ടിന്റെയും സൗകര്യങ്ങൾ വ്യത്യസ്തമാണ്. ഇതുപോലുള്ള ഡയറ്റ് ആവശ്യങ്ങൾ എങ്ങനെയാണ് കൈകാര്യം ചെയ്യാറുള്ളത്?',
 cap_en='People with food allergies or special diets should mention it to the operator in advance. Facilities vary by boat. How do you usually handle such diet needs?',
 cap_mg='Food allergy ullavar athu munkootti operatorodu parayuka. Ovvoru boatinteyum facilities vyathyasthamayirikkum. Ithupolaulla diet needs engane handle cheyyarundu?')

duo('fdd129', 'first_kerala_meal', 'B', 'houseboat', 'കേരള ഊണ് കഴിക്കാൻ\nഎന്തൊക്കെ കാര്യങ്ങൾ\nശ്രദ്ധിക്കണം?', [('A', 'wide', 'ബൈജൂ, കേരളത്തിലെ പരമ്പരാഗത ഊണ് എല്ലാവർക്കും ഇഷ്ടമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ ഇത് എല്ലാ ബോട്ടിലും ഒരേപോലെയാണോ?'), ('A', 'A', 'മെനുവിലുള്ള വിഭവങ്ങൾ എന്തൊക്കെയാണെന്ന് ചോദിക്കുക.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'മെനു ചോദിക്കുക\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='കേരള ഊണ് കഴിക്കാൻ ആഗ്രഹിക്കുന്നവർ മെനുവിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തിയിട്ടുണ്ടെന്ന് ചോദിച്ചു മനസ്സിലാക്കണം. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുന്നത് ആശയക്കുഴപ്പം ഒഴിവാക്കും. ആദ്യമായി കേരള ഊണ് കഴിക്കുന്നവർ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?',
 cap_en='Those looking forward to a traditional Kerala meal should ask what is included in the menu. Getting it in writing on WhatsApp avoids confusion. What should first-timers keep in mind?',
 cap_mg='Traditional meal kazhikkan agrahikkunnavar menu ethokke undennu chodhikkanam. WhatsAppil ezhuthi vanguka. Aadhyamayi ithu kazhikkunnavar enthanu shraddhikendathu?')
