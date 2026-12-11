# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd021', 'veg_family', 'A', 'houseboat', 'വെജ് മെനു ഉറപ്പില്ല', [('A', 'wide', 'ബൈജൂ, എനിക്ക് മാത്രം വെജ് ആണെങ്കിൽ ബോട്ടിൽ കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, അതെല്ലാം ബോട്ടുകൊണ്ട് വ്യത്യാസപ്പെടും.'), ('A', 'A', 'മുന്നിൽ വാട്സാപ്പിൽ മെനു ചോദിക്കണം.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ മാത്രം സമാധാനം.')],
 'മെനു വാട്സാപ്പിൽ \nചോദിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഭക്ഷണം എല്ലായിടത്തും ഒരേപോലെല്ല. വെജ് ആവശ്യമുള്ളവർ മുന്നേ ചോദിക്കണം. നിങ്ങളുടെ കുടുംബത്തിന് വെജ് മെനു വേണോ?',
 cap_en='Houseboat food varies by boat. Veg lovers should ask in advance. Does your family need a veg menu?',
 cap_mg='Houseboat food varies by boat. Veg lovers should ask in advance. Does your family need a veg menu?')

duo('fdd022', 'kids_food', 'B', 'sunset', 'കുട്ടിക്ക് എരിവ് വേണ്ട', [('A', 'wide', 'ലിജോ, കുട്ടിക്ക് ചീഞ്ഞക്കാര്യങ്ങൾ ഇഷ്ടമില്ല. എന്ത് ചെയ്യും?'), ('V', 'V', 'രശ്മീ, പ്രത്യേക ഭക്ഷണം വേണോ എന്ന് ചോദിക്കൂ.'), ('A', 'A', 'അലർജി, എരിവ് അല്ലെങ്കിൽ സാധാരണ ഭക്ഷണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങിയാൽ മതി.')],
 'കുട്ടിക്ക് പ്രത്യേകം \nഭക്ഷണം വേണോ?', topics.CTAS['food'][0], theme='crm',
 cap_ml='കുട്ടികൾക്ക് എരിവില്ലാതെ ഫുഡ് വേണമെങ്കിൽ മുന്നേ ചോദിക്കണം. അലർജി ഉണ്ടെങ്കിൽ അത് രേഖപ്പെടുത്തണം. നിങ്ങളുടെ കുട്ടികൾക്ക് പ്രത്യേക ഭക്ഷണം വേണോ?',
 cap_en='If your child needs non-spicy food, ask in advance. Note down allergies. Do your kids need special food?',
 cap_mg='If your child needs non-spicy food, ask in advance. Note down allergies. Do your kids need special food?')

duo('fdd023', 'special_diet', 'A', 'ferry', 'അലർജിയുള്ളവർക്ക് ഏതെനെ?', [('A', 'wide', 'ടോണീ, എനിക്ക് അലർജി ഉണ്ട്. ബോട്ടിൽ ഫുഡ് സുരക്ഷിതമാണോ?'), ('V', 'V', 'മീരേ, അത് പൂർണ്ണമായും ബോട്ടുകൊണ്ട് വ്യത്യാസപ്പെടും.'), ('A', 'A', 'എന്താണ് നിർബന്ധമായും ഒഴിവാക്കേണ്ടതെന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ മാത്രം സമാധാനം.')],
 'അലർജി എഴുതി \nപറയൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='അലർജിയുള്ളവർക്ക് ബോട്ടിൽ ഫുഡ് എടുക്കുമ്പോൾ ശ്രദ്ധിക്കണം. എന്തൊക്കെ ഒഴിവാക്കണം എന്ന് മുന്നേ ചോദിക്കണം. നിങ്ങൾക്ക് അലർജി ഉണ്ടോ?',
 cap_en='Those with allergies should be careful with houseboat food. Ask in advance what to avoid. Do you have allergies?',
 cap_mg='Those with allergies should be careful with houseboat food. Ask in advance what to avoid. Do you have allergies?')

duo('fdd024', 'first_kerala_meal', 'A', 'jetty', 'മലയാളി ഫുഡ് ഏതെനെ?', [('A', 'wide', 'അജ്മലേ, കേരളത്തിൽ ആദ്യമായാണ്. ഏതെനെ ഭക്ഷണം തിന്നണം?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ മെനുവിലുള്ളത് തിന്നൂ.'), ('A', 'A', 'ഇഷ്ടമുള്ള വിഭവം ചോദിച്ചാൽ കിട്ടാം.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ മാത്രം വിശ്വാസം.')],
 'ഇഷ്ട വിഭവം \nചോദിക്കൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='കേരളത്തിൽ ആദ്യമായുമ്പോൾ സാധാരണ മെനുവിലുള്ളത് തിന്നൂ. ഇഷ്ടമുള്ള വിഭവം ചോദിച്ചാൽ കിട്ടും. നിങ്ങൾക്ക് ഏത് വിഭവമാണ് ഇഷ്ടം?',
 cap_en='On your first visit to Kerala, eat from the standard menu. Ask for your favourite dish. Which dish do you like?',
 cap_mg='On your first visit to Kerala, eat from the standard menu. Ask for your favourite dish. Which dish do you like?')

duo('fdt025', 'veg_family', 'B', 'kitchen', '3 കാര്യം: ഫുഡ് ചോദിക്കാൻ', [('A', 'wide', 'രാജേഷേ, 1. മെനു എന്തൊക്കെയായു?'), ('V', 'V', 'ബിന്ദൂ, 2. വെജ്/നോൺ-വെജ് ഓപ്ഷൻ ഉണ്ടോ?'), ('A', 'A', '3. അലർജി/ഡയറ്റ് ആവശ്യം ഉണ്ടോ?'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 '3 ചോദ്യം \nഎഴുതി വാങ്ങൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='ബോട്ടിൽ ഫുഡ് കിട്ടുമോ എന്ന് ഉറപ്പാക്കാൻ 3 ചോദ്യങ്ങൾ ചോദിക്കൂ. മെനു, വെജ്/നോൺ-വെജ്, അലർജി. നിങ്ങൾക്ക് ഏത് ചോദ്യമാണ് കൂടുതൽ പ്രാധാന്യം?',
 cap_en='Ask 3 questions to ensure food on the boat. Menu, veg/non-veg, allergies. Which question is more important to you?',
 cap_mg='Ask 3 questions to ensure food on the boat. Menu, veg/non-veg, allergies. Which question is more important to you?')

