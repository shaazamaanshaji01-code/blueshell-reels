# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd071', 'veg_family', 'B', 'houseboat', 'വെജ് മെനു ചോദിക്കാതെ ബോട്ട് എടുത്തോ?', [('A', 'wide', 'ബൈജൂ, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമാണോ ബോട്ടിൽ?'), ('V', 'V', 'ലക്ഷ്മീ, മെനു ഓരോ ബോട്ടിലും മാറാറുണ്ട്.'), ('A', 'A', 'ഏത് ഭക്ഷണമാണ് ലഭിക്കുന്നത് എന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി കൺഫോം ചെയ്യൂ.')],
 'വെജ് മെനു\nചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രം കഴിക്കുന്നവരാണെങ്കിൽ ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് മെനു ചോദിക്കണം. ഓരോ ബോട്ടിലും ഭക്ഷണരീതികൾ വ്യത്യസ്തമായിരിക്കും. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുമല്ലോ?',
 cap_en='If you prefer vegetarian food, always ask for the menu before booking the boat. Menus vary by boat and day. Did you get it confirmed in writing on WhatsApp?',
 cap_mg='Veg food mathram kazhikkunnavar anel boat book cheyyum munpu menu chodikkanam. Oru boatilum menus vyathyasthamayirikkum. Whatsappil ithu ezhuthi vangumallo?')

duo('fdd072', 'kids_food', 'B', 'homestay', 'കുട്ടികൾക്കായി പ്രത്യേക ഭക്ഷണം വേണോ?', [('A', 'wide', 'ജോമോനേ, കുട്ടിക്ക് എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ടീനേ, ബോട്ടിലെ മെനുവിൽ ഇത് വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'കുട്ടികളുടെ ഭക്ഷണത്തെക്കുറിച്ച് ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='കൂടെ കുട്ടികൾ ഉണ്ടെങ്കിൽ അവർക്കായുള്ള എരിവില്ലാത്ത ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ എന്ന് ചോദിക്കണം. ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യസ്തമാണ്. വാട്സാപ്പിൽ ഇത് മുൻകൂട്ടി കൺഫോം ചെയ്യുക.',
 cap_en='Travelling with kids? Always ask if mild food options are available for them. Menus vary by boat. Did you confirm this on WhatsApp before the trip?',
 cap_mg='Koode kuttikal undengil avarkkayulla erivillatha khabhannam boatil kittumo ennu chodikkanam. Oru boatinteyum menu vyathyasthamanu. Whatsappil ithu munkootti confirm cheyyuka.')

duo('fdd075', 'veg_family', 'B', 'veranda', 'ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ സംശയമുണ്ടോ?', [('A', 'wide', 'ബാലാ, ഏതൊക്കെ ഭക്ഷണങ്ങൾ ലഭിക്കുമെന്ന് അറിയാമോ?'), ('V', 'V', 'ശാന്തേ, ഓരോ ബോട്ടിലെയും മെനു വ്യത്യസ്തമാണ്.'), ('A', 'A', 'നിങ്ങളുടെ ആവശ്യങ്ങൾ വ്യക്തമായി ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി സേവ് ചെയ്യൂ.')],
 'ഭക്ഷണ കാര്യങ്ങൾ\nഎഴുതി വാങ്ങൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ബോട്ടിലെ ഭക്ഷണ കാര്യങ്ങളിൽ വ്യക്തത വരുത്തേണ്ടത് അത്യാവശ്യമാണ്. മെനുവും ലഭിക്കുന്ന വിഭവങ്ങളും ഓരോ ബോട്ടിനും മാറും. വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഈ സംശയം ഒഴിവാക്കുമല്ലോ?',
 cap_en='Clarity on houseboat meals is essential. Menus and dishes vary from boat to boat. Did you get all the details confirmed in writing on WhatsApp?',
 cap_mg='Boatile bhojana karyangalil vyakthatha varuthendathu athyavashyamanu. Menum labhikkum vibhavangalum oru boatinum maarum. Whatsappil ezhuthi vangi ee samshayam ozhivakkumallo?')

