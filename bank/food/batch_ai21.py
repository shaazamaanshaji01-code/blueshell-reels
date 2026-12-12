# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd097', 'veg_family', 'B', 'houseboat', 'വെജ് ഫാമിലി ബോട്ട് യാത്ര\nമെനു ചോദിച്ചില്ലെങ്കിൽ\nഎന്തു സംഭവിക്കും?', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾ വെജ് മാത്രമാണ് കഴിക്കുന്നത്.'), ('V', 'V', 'ലക്ഷ്മീ, മെനു മുൻകൂട്ടി ചോദിച്ചോ സുഹൃത്തേ?'), ('A', 'A', 'ഇല്ല, ചോദിക്കാൻ മറന്നുപോയി.'), ('V', 'wide', 'എഴുതി വാങ്ങണം അല്ലെങ്കിൽ വിഷമമാകും.')],
 'വെജ് മെനു ചോദിക്കുക\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജ് കുടുംബത്തോടൊപ്പം യാത്ര പോകുമ്പോൾ മെനു ചോദിക്കാൻ മറക്കരുത്. എന്തൊക്കെയാണ് ലഭിക്കുന്നത് എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പുവരുത്തുക. നിങ്ങളുടെ കുടുംബ യാത്രകളിൽ എന്തൊക്കെ ഭക്ഷണം ആണ് സാധാരണ കരുതുന്നത്?',
 cap_en='Always confirm the vegetarian menu on WhatsApp before your trip. What food do you usually pack for family trips?',
 cap_mg='Veg family trip pokumbol menu chodikkan marakkaruth. WhatsApp-il chodichu urappu varuthuka. Ningalude family trip-il enthenkilum food karutharundō?')

duo('fdd100', 'special_diet', 'A', 'homestay', 'ഭക്ഷണ അലർജിയുള്ളവർ\nബോട്ടിൽ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ജോമോനേ, എനിക്ക് ചില ഭക്ഷണങ്ങൾ അലർജിയാണ്.'), ('V', 'V', 'ടീനേ, ഇത് ബോട്ടിൽ പറയാമോ?'), ('A', 'A', 'തീർച്ചയായും മുൻകൂട്ടി അറിയിക്കണം.'), ('V', 'wide', 'എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'അലർജി വിവരങ്ങൾ\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജി ഉള്ളവർ യാത്രയ്ക്ക് മുൻപ് തന്നെ അത് വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കണം. മെനു വിവരങ്ങൾ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക. ഇത്തരം പ്രശ്നങ്ങൾ നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='If you have food allergies, inform in advance and get details in writing. Have you faced similar issues before?',
 cap_mg='Bhakshana allergy ullavar yathraykku munpu thanne athu vyaktamaayi chodichu manasilaakkanam. Menu விவரங்கள் ezhuthi vaangan ശ്രദ്ധിക്കുക. Ithupole ulla prasnangal ningal nerittittundō?')

duo('fdd103', 'special_diet', 'A', 'veranda', 'പ്രത്യേക ഡിഷ് വേണമെങ്കിൽ\nഇത് ചെയ്യൂ', [('A', 'wide', 'ബാലാ, എനിക്ക് പ്രത്യേക ഭക്ഷണം വേണം.'), ('V', 'V', 'ശാന്തേ, ഇത് ബോട്ടിൽ കിട്ടുമോ?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും മെനു വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'സാധ്യതകൾ മുൻകൂട്ടി ചോദിക്കുക.')],
 'പ്രത്യേക വിഭവങ്ങൾക്കായി\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='പ്രത്യേക ഭക്ഷണങ്ങൾ ആവശ്യമുണ്ടെങ്കിൽ അത് ഷോപ്പോ കൂട്ടുകാരോ അല്ല, ബോട്ട് ഓപ്പറേറ്ററോട് നേരിട്ട് ചോദിക്കണം. ഈ വിവരം ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='If you need special dishes, ask the operator directly in advance. Send this reel to a friend who needs it.',
 cap_mg='Prathyeka bhakshangal aavasyamundenkil athu operator-odu neerittu chodikkanam. Indriyamaya ee vivaranngal oru koottukaranu ayachu kodukku.')

