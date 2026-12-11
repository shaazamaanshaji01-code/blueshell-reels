# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd050', 'veg_family', 'A', 'houseboat', 'വെജ് എന്ന് കരുതി ബോട്ട് എടുത്തോ?', [('A', 'wide', 'ബൈജൂ, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമാണോയെന്ന് ചോദിക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ട് മാറുന്നതിനനുസരിച്ച് മെനുവും മാറും.'), ('A', 'A', 'ചോദ്യം മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ വാങ്ങുക.'), ('V', 'wide', 'തെറ്റിധാരണ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'ശരിയായ ചോദിക്കൽ\nവഴി തുറക്കും', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമാണോയെന്ന് മുൻകൂട്ടി ചോദിക്കണം. മെനു ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടാം. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.\nഈ വിവരം നിങ്ങളുടെ കുടുംബാംഗങ്ങൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always check if only vegetarian food is provided. Menus vary by boat. Get it in writing on WhatsApp.\nSend this info to your family members.',
 cap_mg='Veg food mathramano ennu munkootti chodikkanam. Menu maram. WhatsApp il ezhuthi vanguka.\nEe vivaram ningalude kutumbathinu ayachu kodukko.')

duo('fdd053', 'special_diet', 'B', 'sunset', 'അലർജിയുള്ളവർക്ക് പ്രത്യേക ഭക്ഷണമോ?', [('A', 'wide', 'ലിജോ, ഭക്ഷണ അലർജിയുള്ളവർ ബോട്ടിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'രശ്മീ, ഓരോ ബോട്ട് അനുസരിച്ച് മെനു വ്യത്യാസപ്പെടും.'), ('A', 'A', 'ആവശ്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ മറുപടി എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.')],
 'കൃത്യമായ ചോദ്യം\nസുരക്ഷിത യാത്ര', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഭക്ഷണ അലർജിയുള്ളവർ മുൻകൂട്ടി ചോദിക്കണം. മെനുവിലും ഭക്ഷണത്തിലും മാറ്റങ്ങൾ വരാം. വാട്സാപ്പിൽ മറുപടി എഴുതി വാങ്ങുക.\nFOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='People with food allergies should ask in advance. Menus and food can vary. Get confirmation on WhatsApp.\nComment FOOD.',
 cap_mg='Bhakshana allergy ullavar munkootti chodikkanam. Menuvil mattangal varam. WhatsApp il marupadi ezhuthi vanguka.\nFOOD ennu comment cheyyoo.')
