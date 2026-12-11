# party: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd018', 'anniversary', 'B', 'canal', 'പ്രൈവേസിയും സുരക്ഷയും ഒരേസമയം?', [('A', 'wide', 'സുനിലേ, ഇരുവർക്കും മാത്രം സമയം വേണം, പക്ഷേ മറ്റുള്ളവർ ഉണ്ടാകാം.'), ('V', 'V', 'പ്രിയേ, അത് എങ്ങനെ ഉറപ്പിക്കും?'), ('A', 'A', 'ബോട്ടിന്റെ സവിശേഷതകളും സമയവും ചോദിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങൂ.')],
 'ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി യാത്രയിൽ പ്രൈവേസിയും സുരക്ഷയും കൂടിച്ചേർക്കണം. ബോട്ടിന്റെ സവിശേഷതകളും യാത്രാ സമയവും ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ ലിഖിതമായി വാങ്ങുക. നിങ്ങളുടെ ചോദ്യങ്ങൾ എന്നിവിടെ പോസ്റ്റ് ചെയ്തു.',
 cap_en='For an anniversary trip, balance privacy and safety. Ask the operator about boat specifics and timing, and get it in writing on WhatsApp. Post your questions here.',
 cap_mg='Anniversary yaathrayil privacy-um surakshayum koodicherakkanam. Boat-inde swivisheeshaakalum yaatra samayam-um opperater-od chodichcha WhatsApp-il lekhithamaayi vaanguka. Neengude chodhyangal ennide post cheythu.')

duo('ptd019', 'proposal', 'B', 'sunset', 'സമയം തെറ്റിയാൽ മൂഡ് പോകും.', [('A', 'wide', 'ലിജോ, സൻസെറ്റിന് സമീപിച്ചു എപ്പോൾ എന്ന് അറിയില്ല.'), ('V', 'V', 'രശ്മീ, അത് എങ്ങനെ തിട്ടപ്പെടുത്തും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'wide', 'ലിഖിതമായ ഉത്തരം വാങ്ങൂ.')],
 'ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['party'][0], theme='new',
 cap_ml='സൻസെറ്റിനിടയിലുള്ള പ്രൊപ്പോസലിന് സമയം കൃത്യമായി വേണം. ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിച്ച് സമയം വാട്സാപ്പിൽ ലിഖിതമായി വാങ്ങുക. നിങ്ങളുടെ പ്ലാൻ സുരക്ഷിതമാക്കിയിട്ടുണ്ടോ?',
 cap_en='For a proposal during sunset, precise timing is key. Ask the boat operator and get the timing in writing on WhatsApp. Have you secured your plan?',
 cap_mg='Sunset-inidil ulla proposal-ku samayam krryamaayi veyanam. Boat opperater-od chodichcha samayam WhatsApp-il lekhithamaayi vaanguka. Neengude plan surakshithamakkiyondoo?')

duo('ptd020', 'baby_shower', 'A', 'jetty', 'മുതിർന്നവർ കയറുമ്പോൾ ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'അജ്മലേ, പേഴന്റ്സ് കയറുമ്പോൾ ആക്രമണം സംഭവിക്കാം.'), ('V', 'V', 'ഫാത്തിമാ, എന്ത് ചെയ്യാമെന്ന് ചോദിക്കില്ലേ?'), ('A', 'A', 'കയറാനുള്ള മാർഗ്ഗം ഓപ്പറേറ്ററോട് ചോദിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിശദീകരണം വാങ്ങൂ.')],
 'ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബാബി ഷോറിന് ബോട്ടിൽ കയറുമ്പോൾ മുതിർന്നവർക്ക് പ്രയാസം വരാതെ കാണാൻ ഇടത്തിരിക്കുന്നു. കയറാനുള്ള മാർഗ്ഗം ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ വിശദീകരണം വാങ്ങുക. നിങ്ങളുടെ സുരക്ഷ ഉറപ്പാക്കിയിട്ടുണ്ടോ?',
 cap_en='For a baby shower on a boat, ensure elders board safely. Ask the operator about boarding methods and get details in writing on WhatsApp. Have you secured safety?',
 cap_mg='Baby shoir-ku boat-il karamppol muthirnavarku prayasam varathe kaanaan idathirikkunnu. Karamaanulla margam opperater-od chodichcha WhatsApp-il vishadeekaranam vaanguka. Neengude suraksha urappaakkiyondoo?')

duo('ptd021', 'reunion', 'B', 'ferry', 'കൂട്ടം വലുതാണോ? അംഗങ്ങളുടെ എണ്ണം?', [('A', 'wide', 'ടോണീ, എത്ര പേർ കയറാം എന്ന് പരിഗണിക്കാത്തവർ ശ്രദ്ധിക്കൂ.'), ('V', 'V', 'മീരേ, അത് എങ്ങനെ അറിയാം?'), ('A', 'A', 'ബോട്ടിന്റെ കപ്പാസിറ്റി ഓപ്പറേറ്ററോട് ചോദിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['party'][0], theme='faq',
 cap_ml='റീയൂണിയൻ യാത്രയ്ക്ക് ബോട്ടിൽ എത്ര പേർക്ക് കയറാനാകും എന്ന് അറിയണം. ബോട്ടിന്റെ കപ്പാസിറ്റി ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ ലിഖിതമായി വാങ്ങുക. നിങ്ങളുടെ കൂട്ടം പര്യാപ്തമാണോ?',
 cap_en='For a reunion trip, know how many people can board the boat. Ask the operator about boat capacity and get it in writing on WhatsApp. Is your group sufficient?',
 cap_mg='Reunion yaathrayku boat-il etram perku karamanaakum enna aryinam. Boat-inde capacity opperater-od chodichcha WhatsApp-il lekhithamaayi vaanguka. Neengude kootam paryapthamaayo?')

duo('ptd022', 'birthday', 'A', 'beach', 'കേക്ക് കൊണ്ടുവരണം? ബോട്ടിൽ എടുക്കുമോ?', [('A', 'wide', 'നിഖിലേ, കേക്ക് കൊണ്ടുവരേണ്ടതാണോ എന്ന് ചോദിക്കാത്തവർ ശ്രദ്ധിക്കൂ.'), ('V', 'V', 'ദിവ്യേ, എന്തുകൊണ്ട്? ബോട്ടിൽ സൗകര്യം വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ ലിഖിതം വാങ്ങൂ.'), ('V', 'wide', 'ഇത് കൂടി ചോദിക്കൂ.')],
 'ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബർത്ത്ഡേ ആഘോഷത്തിന് കേക്ക് കൊണ്ടുവരേണ്ടതാണോ എന്ന് ബോട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കണം. ബോട്ടിലെ സൗകര്യങ്ങൾ വ്യത്യസ്തമായതിനാൽ ഇത് അറിയണം. നിങ്ങളുടെ ചോദ്യങ്ങൾ എന്നിവിടെ പോസ്റ്റ് ചെയ്തു.',
 cap_en="For a birthday celebration, ask the boat operator if you need to bring the cake. Boat facilities vary, so it's important to know. Post your questions here.",
 cap_mg='Birthday aghosham-ku cake konduvarendathano enna boat opperater-od chodikkam. Boatile saukaryangal vythyshtamaayinaal ithu aryinam. Neengude chodhyangal ennide post cheythu.')

duo('ptt023', 'anniversary', 'A', 'hotellobby', '3 കാര്യം: ആഘോഷം പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ജെയ്സൺ, ഡെക്കോറേഷൻ, കേക്ക്, സമയം – ഇവ ചോദിക്കൂ.'), ('V', 'V', 'നീതൂ, എന്താണ് പ്രധാനം? ലിഖിതമായ ഉത്തരം.'), ('A', 'A', 'വാട്സാപ്പിൽ എല്ലാം എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'ഇത് സുരക്ഷിതമാക്കും.')],
 'വാട്സാപ്പിൽ ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ.', topics.CTAS['party'][0], theme='tip',
 cap_ml='ആഘോഷം പ്ലാൻ ചെയ്യുമ്പോൾ ഡെക്കോറേഷൻ, കേക്ക്, സമയം തുടങ്ങിയവ ഓപ്പറേറ്ററോട് ചോദിക്കുക. ഇവ എല്ലാം വാട്സാപ്പിൽ ലിഖിതമായി വാങ്ങുക. നിങ്ങളുടെ ആഘോഷം സുരക്ഷിതമാണോ? ഈ വീഡിയോ ഒരു കൂട്ടുകാരിലേക്ക് അയയ്ക്കൂ.',
 cap_en='When planning a celebration, ask the operator about decoration, cake, and timing. Get all of these in writing on WhatsApp. Is your celebration safe? Send this video to a friend.',
 cap_mg='Aghosham plan cheyyumpole decoration, cake, samayam thudangiya opperater-od chodikka. Iva ellam WhatsApp-il lekhithamaayi vaanguka. Neengude aghosham surakshithamaano? Ee video oru kootukarylekk ayangku.')

