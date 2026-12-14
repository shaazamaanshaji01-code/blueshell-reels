# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd160', 'veg_family', 'A', 'veranda', 'വെജ് മാത്രം കഴിക്കുന്ന കുടുംബത്തിനോ?', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ വെജിറ്റേറിയൻ കുടുംബമാണ്, ഭക്ഷണം ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ശാന്തേ, വെജ് വിഭവങ്ങൾ വേറെ തയാറാക്കി നൽകുമോ?'), ('A', 'A', 'തീർച്ചയായും, എന്നാൽ വെജ് മെനു മുൻകൂട്ടി അറിയിക്കണം.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ മെനു വാട്സാപ്പിൽ വാങ്ങുക.')],
 'വെജ് മെനു\nഎഴുതി വാങ്ങൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രം കഴിക്കുന്ന കുടുംബങ്ങൾക്ക് ഹൗസ്ബോട്ടിൽ പ്രത്യേക മെനു ചോദിക്കാം. ബുക്ക് ചെയ്യുമ്പോൾ മെനു വാട്സാപ്പിൽ ഉറപ്പാക്കുക. യാത്ര ആസൂത്രണം ചെയ്യുകയാണോ?',
 cap_en='Vegetarian families can request custom menus for their houseboat trip in Alleppey. Always confirm menu details on WhatsApp before booking. Are you planning a trip?',
 cap_mg='Vegetarian familykku houseboatil special menu chodhikkam. Booking samayath WhatsAppil medhikkoo. Yaathra plan cheyyunno?')

duo('fdd162', 'special_diet', 'A', 'balcony', 'അലർജിയുള്ളവർക്ക് ബോട്ടിൽ എന്തുചെയ്യും?', [('A', 'wide', 'വിവേക്, പ്രത്യേക അലർജിയുള്ളവർക്ക് ഭക്ഷണം എങ്ങനെ ക്രമീകരിക്കും?'), ('V', 'V', 'അമ്മൂ, അവർക്ക് അനുയോജ്യമായ വിഭവങ്ങൾ കിട്ടുമോ?'), ('A', 'A', 'മുൻകൂട്ടി പറഞ്ഞാൽ ഭക്ഷണത്തിൽ മാറ്റങ്ങൾ വരുത്താം.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വാട്സാപ്പിൽ നൽകി ഉറപ്പുവരുത്തുക.')],
 'ഡയറ്റ് ആവശ്യങ്ങൾ\nമുൻകൂട്ടി പറയൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉള്ളവർ ബുക്കിംഗ് സമയത്ത് തന്നെ അത് അറിയിക്കണം. മുൻകൂട്ടി പറഞ്ഞാൽ ആവശ്യാനുസരണം മാറ്റാം. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Guests with food allergies or special dietary needs should inform the houseboat team early. Requests can be catered to if confirmed in writing. Any questions?',
 cap_mg='Food allergy ullavar booking samayath thanne parayanam. Munknootti paranjaal maattaam. Ningalude doubts chodhikkam.')

duo('fdd163', 'first_kerala_meal', 'A', 'canal', 'പ്രത്യേക വിഭവം വേണമെങ്കിൽ കിട്ടുമോ?', [('A', 'wide', 'സുനിലേ, ഞങ്ങൾക്ക് ഇഷ്ടമുള്ള പ്രത്യേക വിഭവം ചോദിക്കാമോ?'), ('V', 'V', 'പ്രിയേ, ബോട്ടിൽ പറയുമ്പോൾ ഉണ്ടാക്കി തരുമോ?'), ('A', 'A', 'ചില ബോട്ടുകളിൽ സാധ്യമാണ്, എന്നാൽ മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'മെനു വിശദാംശങ്ങൾ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.')],
 'ഈ വിവരം കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രത്യേക വിഭവങ്ങൾ വേണമെങ്കിൽ മുൻകൂട്ടി ചോദിക്കണം. ഈ വിവരം യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='If you wish to order special dishes on a houseboat, request them in advance. Send this useful tip to a friend planning a trip.',
 cap_mg='Houseboatil special dishes venamengil munknootti chodikkanam. Ee vivaram yaathra plan cheyyunna koottukaaranu ayachu kodukkoo.')
