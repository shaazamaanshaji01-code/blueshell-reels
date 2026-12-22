# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd389', 'seafood_lover', 'A', 'canal', 'കരിമീൻ എല്ലാ ദിവസവും ഉണ്ടാകുമോ?', [('A', 'wide', 'സുനിലേ, കരിമീൻ ഇഷ്ടപ്പെടുന്നു. എല്ലാ ദിവസവും ഉണ്ടാകുമോ?'), ('V', 'V', 'പ്രിയേ, ഇല്ല. ലഭ്യതയ്ക്കനുസരിച്ച് മാറാം. എല്ലാ ദിവസവും ഒരേ മെനു വരില്ല.'), ('A', 'A', 'എന്റെ മുൻപ് ഒരു ദിവസം കിട്ടില്ലാതെ പോയി.'), ('V', 'wide', 'അതുകൊണ്ട് വിശദമായി ചോദിക്കുക. ലഭ്യതയെപ്പറ്റി അറിയാം.'), ('V', 'V', 'ലേറ്റസ് അപ്പ്ഡേറ്റ് വാട്സ്ആപ്പിൽ ഉറപ്പാക്കുക.'), ('A', 'wide', 'മെനു ലിസ്റ്റ് മുമ്പ് തന്നെ വാങ്ങാൻ ശ്രദ്ധിക്കാം.')],
 'ലഭ്യത മാറും\nമുമ്പ് തന്നെ ചോദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='കരിമീൻ എല്ലാ ദിവസവും ഫോക്സിലില്ല. ലഭ്യതയ്ക്കനുസരിച്ച് മാറാം. നിങ്ങളുടെ യാത്രയുടെ ദിവസം കരിമീൻ ലഭ്യമാണോ എന്ന് ചോദിച്ചോ?',
 cap_en='Karimeen is not available every day. Stock varies. Did you ask if fish is available on your travel day?',
 cap_mg='Karimeen every day undalla. Stock vary ayum. Ninte travel day-il fish available allo chodichu?')

duo('fdd390', 'kids_food', 'B', 'sunset', 'കുട്ടികൾക്ക് എരിവില്ലാത്ത ഊൺ വേണം', [('A', 'wide', 'ലിജോ, കുട്ടികൾക്ക് എരിവ് വേണ്ട. ബോട്ടിൽ എങ്ങനെ ചെയ്യും?'), ('V', 'V', 'രശ്മീ, ബുക്കിംഗ് ചെയ്യുമ്പോൾ കുട്ടികളുടെ വയസ്സും ഡയറ്റും പറയുക.'), ('A', 'A', 'എരിവ് കുറച്ചാൽ മതിയോ?'), ('V', 'wide', "അല്ല. പ്രത്യേകമായി 'മിൽഡ് ഫുഡ്' ആവശ്യപ്പെടുക."), ('V', 'V', 'വാട്സ്ആപ്പിൽ എഴുതി ഉറപ്പാക്കുന്നത് ഏറ്റവും നല്ലത്.'), ('A', 'wide', 'ഇത് മറന്നാൽ കുട്ടികൾക്ക് വിഷമിക്കും.')],
 'എഴുതി ഉറപ്പാക്കൂ\nകുട്ടികൾക്ക് സുഖം', topics.CTAS['food'][0], theme='crm',
 cap_ml='കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണമെങ്കിൽ ബുക്കിംഗ് സമയത്ത് പറയണം. സാധാരണ മെനുവിലെ എരിവ് കുറയ്ക്കുക മാത്രം മതിയല്ല. നിങ്ങളുടെ കുട്ടികളുടെ ഡയറ്റ് നിങ്ങളോട് ചോദിച്ചോ?',
 cap_en="If kids need mild food, mention it while booking. Just asking to reduce spice is not enough. Did they ask about your kids' diet?",
 cap_mg='Kuttikal-kku erivilla na mathram veyanam enkil booking-il parayam. Spicy menu reduce cheyyam mattam mathiyalla. Ninte kuttikal-kku diet chodichu?')

duo('fdd391', 'first_kerala_meal', 'A', 'homestay', 'ആദ്യമായി കേരള ഊൺ കഴിക്കാൻ യോജിച്ചത്', [('A', 'wide', 'ജോമോനേ, ആദ്യമായി കേരള ഊൺ കഴിക്കാൻ പോകുന്നു. എന്ത് ചോദിക്കണം?'), ('V', 'V', 'ടീനേ, നിങ്ങളുടെ പ്രിയഭക്ഷണം എന്തെന്ന് ചോദിക്കുക.'), ('A', 'A', 'കരിമീൻ മാത്രമോ?'), ('V', 'wide', 'അല്ല. ഫിഷ്, വെജ്, മിക്സ്ഡ് ഓപ്ഷനുകൾ ചോദിക്കുക.'), ('V', 'V', 'നിങ്ങൾക്ക് ഇഷ്ടമുള്ളത് തിരഞ്ഞെടുക്കാൻ മെനു ലിസ്റ്റ് വാങ്ങുക.'), ('A', 'wide', 'മെനു ലിസ്റ്റ് വാങ്ങിയിട്ട് തീരുമാനിക്കാം.')],
 'മെനു വാങ്ങി\nതിരഞ്ഞെടുക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='ആദ്യമായി കേരള ഊൺ കഴിക്കാൻ പോകുമ്പോൾ മെനു ലിസ്റ്റ് ചോദിക്കുക. നിങ്ങൾക്ക് ഇഷ്ടമുള്ള ഭക്ഷണം തിരഞ്ഞെടുക്കാൻ ഇത് പറ്റിയ കാര്യമാണ്. നിങ്ങൾക്ക് ഇഷ്ടമുള്ള ഭക്ഷണം ബോട്ടിൽ ഉണ്ടോ എന്ന് ചോദിച്ചോ?',
 cap_en='When trying Kerala food for the first time, ask for the menu list. It helps you choose what you like. Did you ask if your favorite dish is available on the boat?',
 cap_mg='First time Kerala food try cheyyum polum menu list chodichu. Ninnu-ku ishthamulla food thirunthekkanam ithu pattiya kariyam. Ninnu-ku ishthamulla food boat-il unda allo chodichu?')

duo('fdt393', 'seafood_lover', 'A', 'beach', '3 കാര്യം: കരിമീൻ മെനു ഉറപ്പാക്കാൻ', [('A', 'wide', 'നിഖിലേ, കരിമീൻ മെനു ഉറപ്പാക്കാൻ 3 കാര്യം ചെയ്യണം എന്നു പറയുന്നുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, അതെ. ഒന്ന്, ലഭ്യത ചോദിക്കുക.'), ('A', 'A', 'രണ്ട് എന്താണ്?'), ('V', 'wide', 'മെനു ലിസ്റ്റ് വാട്സ്ആപ്പിൽ അയക്കുക.'), ('V', 'V', 'മൂന്ന്, ലഭ്യത ഇല്ലാത്ത ദിവസം എന്ത് ഓപ്ഷൻ ഉണ്ടെന്ന് ചോദിക്കുക.'), ('A', 'wide', 'ഇത് മൂന്നും ചെയ്താൽ കരിമീൻ മെനു ഉറപ്പാക്കാൻ പറ്റും.')],
 '3 കാര്യം ചെയ്യൂ\nകരിമീൻ ഉറപ്പ്', topics.CTAS['food'][0], theme='tip',
 cap_ml='കരിമീൻ മെനു ഉറപ്പാക്കാൻ 3 കാര്യം ചെയ്യണം. ലഭ്യത ചോദിക്കുക, മെനു ലിസ്റ്റ് വാട്സ്ആപ്പിൽ അയക്കുക, ലഭ്യത ഇല്ലാത്ത ദിവസം എന്ത് ഓപ്ഷൻ ഉണ്ടെന്ന് ചോദിക്കുക. നിങ്ങൾക്ക് കരിമീൻ മെനു ഉറപ്പാക്കാൻ പറ്റിയോ?',
 cap_en='To confirm karimeen menu, do 3 things. Ask availability, send menu list on WhatsApp, ask for alternative options if not available. Can you confirm karimeen menu for your trip?',
 cap_mg='Karimeen menu uruppakkkan 3 kariyam cheyyanam. Availability chodichu, menu list WhatsApp-il ayakkuka, available alla na alternative options chodichu. Ninnu-ku karimeen menu uruppakkkan pattalo?')

