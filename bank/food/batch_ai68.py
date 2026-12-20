# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt323', 'veg_family', 'A', 'balcony', '3 കാര്യം: വെജിറ്റേറിയൻ ഫുഡ് അറിയാൻ', [('A', 'wide', 'വിവേക്, വെജിറ്റേറിയൻ ഫാമിലിക്ക് ഹൗസ്ബോട്ടിൽ ശ്രദ്ധിക്കാൻ 3 കാര്യം എന്താണ്?'), ('V', 'V', 'അമ്മൂ, ഒന്ന്: ഏത് മീൽസ് ആണ് ഉൾപ്പെടുത്തിയിരിക്കുന്നത് എന്ന് ചോദിക്കുക.'), ('V', 'V', 'രണ്ട്: വെജ് കറികൾ ഏതൊക്കെയാണെന്ന് വാട്സാപ്പിൽ എഴുതിവാങ്ങുക.'), ('V', 'wide', 'മൂന്ന്: യാതൊരുവിധ ധൃതിയും കാട്ടാതെ മെനു മുൻകൂട്ടി ഉറപ്പിക്കുക.'), ('V', 'V', 'ഇത് ചെയ്യാതിരുന്നാൽ യാത്രയിൽ ഭക്ഷണത്തിനായി ബുദ്ധിമുട്ടേണ്ടി വരും.'), ('A', 'wide', 'ഞാൻ ഈ മൂന്ന് കാര്യങ്ങളും യാത്രയ്ക്ക് മുൻപ് തന്നെ ഉറപ്പാക്കാം.')],
 '3 കാര്യം ശ്രദ്ധിക്കുക\nസുഖമായി യാത്ര ചെയ്യുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='വെജിറ്റേറിയൻ ഫാമിലിയാണോ? ഹൗസ്ബോട്ട് ഫുഡിനെക്കുറിച്ച് അറിയേണ്ട 3 കാര്യങ്ങൾ ഇതാ. ഈ ടിപ്പ് സഹപ്രവർത്തകർക്കും യാത്ര പോകുന്ന സുഹൃത്തുക്കൾക്കും അയച്ചു കൊടുക്കൂ.',
 cap_en='Vegetarian family? Here are 3 things to know about houseboat food. Send this tip to friends planning a trip.',
 cap_mg='Veg family aano? Houseboat food-inekkurichu ariyyenda 3 karyangal ithaa. Ee tip yatra pokunna suhruthukalkku ayachu kodukku.')

