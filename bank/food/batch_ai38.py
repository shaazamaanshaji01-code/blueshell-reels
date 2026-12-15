# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd178', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ ഉണ്ടോ എന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ കിട്ടുമോ എന്ന് എങ്ങനെ ഉറപ്പാക്കാം?'), ('V', 'V', 'ഫാത്തിമാ, കരിമീൻ നാടൻ വിഭവമായി ലഭിക്കാറുണ്ട്.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും കരിമീൻ കാണുമോ?'), ('V', 'wide', 'അങ്ങനെയല്ല, ബോട്ടുകൾ അനുസരിച്ച് മെനു മാറും.'), ('V', 'V', 'കരിമീൻ വേണമെങ്കിൽ ബുക്കിംഗിന് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കണം.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ വാട്സാപ്പിൽ ചോദിക്കാം.')],
 'ഇഷ്ടവിഭവം മുൻകൂട്ടി\nചോദിച്ചു ഉറപ്പിക്കൂ.', topics.CTAS['food'][0], theme='crm',
 cap_ml='കരിമീൻ പോലുള്ള നാടൻ വിഭവങ്ങൾ എല്ലാ ബോട്ടിലും ഒരേപോലെ ഉണ്ടാകണമെന്നില്ല. യാത്രയ്ക്ക് മുൻപ് തന്നെ വാട്സാപ്പിൽ ചോദിച്ച് മെനു ഉറപ്പാക്കുന്നതാണ് നല്ലത്. നിങ്ങളുടെ ഇഷ്ടവിഭവങ്ങൾ മുൻകൂട്ടി ചോദിക്കാറുണ്ടോ?',
 cap_en='Local delicacies like pearl spot fish might not be included on every boat. It is best to confirm the menu via WhatsApp before your trip. Do you ask for your favourite dishes in advance?',
 cap_mg='Karimeen poleyulla naadan dishes ellaa boat-ilum undakanam ennilla. Yaathra-kk munpu WhatsApp-il chodhichu menu urappaakkuka. Ningal ishtappetta food munkootti chodhikkarundho?')

duo('fdd181', 'special_diet', 'A', 'veranda', 'അലർജി ഉള്ളവർ ബോട്ടിൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ബാലാ, ഭക്ഷണ അലർജിയുള്ളവർക്ക് ബോട്ടിൽ അനുയോജ്യമായ ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, പ്രത്യേക ഡയറ്റുകളും അലർജികളും മുൻകൂട്ടി പറഞ്ഞാൽ ക്രമീകരിക്കാം.'), ('A', 'A', 'ബോട്ടിൽ കയറിയ ശേഷം പറഞ്ഞാൽ മതിയോ?'), ('V', 'wide', 'പോരാ, ഓരോ ബോട്ടിലും മെനു രീതികൾ വ്യത്യസ്തമാണ്.'), ('V', 'V', 'നിങ്ങളുടെ ഭക്ഷണ ആവശ്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'എങ്കിൽ ഇപ്പോഴേ വാട്സാപ്പിൽ സന്ദേശം അയക്കാം.')],
 'പ്രത്യേക ഡയറ്റ്\nമുൻകൂട്ടി ഉറപ്പാക്കൂ.', topics.CTAS['food'][0], theme='new',
 cap_ml='ഭക്ഷണ അലർജിയോ പ്രത്യേക ഡയറ്റോ ഉള്ളവർ ബുക്കിംഗ് സമയത്ത് തന്നെ അത് വ്യക്തമാക്കണം. വാട്സാപ്പിൽ സന്ദേശം അയച്ച് മെനു ക്രമീകരണം ഉറപ്പാക്കുക. പ്രത്യേക ഡയറ്റ് ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയാറുണ്ടോ?',
 cap_en='If you have food allergies or specific diet requirements, inform the operator during booking. Confirm all meal details via WhatsApp. Do you share special diet requirements in advance?',
 cap_mg='Food allergy-o special diet-o ullavar booking samayathu thanne parayanam. WhatsApp-il message ayachu menu urappaakkuka. Special diet munkootti parayaarundho?')
