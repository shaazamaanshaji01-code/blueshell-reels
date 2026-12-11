# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd032', 'prewedding', 'A', 'houseboat', 'വെളിച്ചം കുറഞ്ഞോ?\nപെർഫെക്റ്റ് ഷൂട്ടിന്\nഎപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'ബൈജൂ, ബോட்டில் വെളിച്ചം എപ്പോൾ കിട്ടും?'), ('V', 'V', 'ലക്ഷ്മീ, രാവിലെയോ അതോ വൈകിട്ടോ?'), ('A', 'A', 'ഗോൾഡൻ അവർ ടൈം ചോദിച്ചുറപ്പിക്കൂ.'), ('V', 'wide', 'കൃത്യമായ വെളിച്ചം ഫോട്ടോസ് നന്നാക്കും.')],
 'വെളിച്ചം അറിയുക\nനല്ല ചിത്രങ്ങൾ', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ടിന് മികച്ച വെളിച്ചം ലഭിക്കാൻ എപ്പോൾ തുടങ്ങണം? ബോട്ട് ഓപ്പറേറ്ററോട് കൃത്യമായ സമയം ചോദിച്ചു മനസ്സിലാക്കുക. ഫോട്ടോസ് മനോഹരമാക്കാൻ ഇത് സഹായിക്കുമോ?',
 cap_en='When is the best time for lighting during a pre-wedding shoot on board? Ask the operator about golden hour timings. Does good light make your photos stand out?',
 cap_mg='Pre-wedding shoot lighting eppo kittum? Boat operatornodu samayam chodichu manassilakkuka. Ithu photos nannakkan sahajakamo?')

duo('shd033', 'content_creator', 'B', 'canal', 'ഡ്രോൺ പറത്താൻ\nഅനുമതി വേണോ?\nഅറിയാതെ ചെയ്യരുത്', [('A', 'wide', 'സുനിലേ, ഡ്രോൺ പറത്താൻ പെർമിഷൻ വേണം.'), ('V', 'V', 'പ്രിയേ, ഇന്ത്യയുടെ നിയമങ്ങൾ അറിയാമോ?'), ('A', 'A', 'പറത്തുന്നതിന് മുൻപ് അനുമതി ഉറപ്പാക്കൂ.'), ('V', 'wide', 'നിയമങ്ങൾ പാലിച്ച് ഷൂട്ട് ചെയ്യാം.')],
 'ഡ്രോൺ അനുമതി\nതീർച്ചയായും നോക്കുക', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കണ്ടന്റ് ഷൂട്ടിനിടയിൽ ഡ്രോൺ പറത്തുമ്പോൾ ഇന്ത്യയുടെ ഡ്രോൺ ചട്ടങ്ങൾ പാലിക്കേണ്ടതുണ്ട്. പറത്തുന്നതിന് മുൻപ് അനുമതി പരിശോധിക്കുക. സുരക്ഷിതമായി ഡ്രോൺ പറത്താറുണ്ടോ?',
 cap_en="Flying a drone requires proper permissions under India's drone rules. Check before you fly on board. Have you checked the rules for your next shoot?",
 cap_mg='Drone parathunnu munpu anumathi venam. Indiaude drone rules arinjirikkuka. Ningal ithu varai drone parathiylundo?')

duo('shd034', 'family_photos', 'A', 'jetty', 'വസ്ത്രങ്ങൾ മാറ്റാൻ\nസ്ഥലം വേണം\nആദ്യം ചോദിച്ചോ?', [('A', 'wide', 'അജ്മലേ, ഫാമിലി ഫോട്ടോയ്ക്ക് വസ്ത്രം മാറ്റണം.'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിനുള്ളിൽ സൗകര്യം ഉണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'സ്ഥലം ഉറപ്പാക്കൂ\nആശങ്കകൾ ഒഴിവാക്കാം', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ഫാമിലി ഫോട്ടോ ഷൂട്ടിനിടയിൽ വസ്ത്രങ്ങൾ മാറ്റാൻ ബോട്ടിനുള്ളിൽ സൗകര്യം ഉണ്ടോ എന്ന് ചോദിക്കുക. കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതിവാങ്ങുന്നത് നന്നായിരിക്കും. വസ്ത്രങ്ങൾ മാറ്റാൻ എവിടെയാണ് സൗകര്യം നോക്കാറുള്ളത്?',
 cap_en='Need to change outfits during a family photo shoot? Ask the operator in advance about space on board and get details in writing. Do you check outfit spaces beforehand?',
 cap_mg='Family photoshootidayil vasthrangal matan sthalam undo? Operatornodu munkootti chodichu whatsappil vaanguka. Ningal engane angane cheyyarundu?')

duo('shd035', 'brand_shoot', 'A', 'sunset', 'ഡെക്കിൽ ഷൂട്ട്\nസുരക്ഷിതമാണോ?\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ലിജോ, ബ്രാൻഡ് ഷൂട്ട് ഡെക്കിൽ നടത്താം.'), ('V', 'V', 'രശ്മീ, സുരക്ഷ ഉറപ്പാക്കാൻ എന്താണ് വഴി?'), ('A', 'A', 'ഡെക്കിലെ സുരക്ഷ പ്രത്യേകം നോക്കണം.'), ('V', 'wide', 'എല്ലാവരുടെയും സുരക്ഷ പ്രധാനമാണ്.')],
 'ഡെക്ക് സുരക്ഷ\nഒന്നാമത് കരുതുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ബ്രാൻഡ് ഷൂട്ടുകൾക്കായി ബോട്ടിന്റെ ഡെക്ക് ഉപയോഗിക്കുമ്പോൾ സുരക്ഷ ഉറപ്പാക്കുക. കുട്ടികളും മറ്റും നിൽക്കുമ്പോൾ കൂടുതൽ ശ്രദ്ധ വേണം. ഡെക്ക് ഷൂട്ടുകളിൽ എന്തൊക്കെ ശ്രദ്ധിക്കാറുണ്ട്?',
 cap_en='Shooting brand content on the deck requires keeping the area safe for everyone. Always supervise near edges. Do you prioritize deck safety during shoots?',
 cap_mg='Brand shoot deckil cheyyumbol suraksha ennennum mukhyamanu. Kuttikal undenkil kooduthal sradhikkuka. Ningal dekkil shoot cheyyarundo?')

duo('shd036', 'save_the_date', 'A', 'ferry', 'ഷൂട്ട് പ്ലാൻ\nമാറിപ്പോയോ?\nതെറ്റുകൾ ഒഴിവാക്കാം', [('A', 'wide', 'ടോണീ, സേവ് ദി ഡേറ്റ് പ്ലാൻ ചെയ്തോ?'), ('V', 'V', 'മീരേ, റൂട്ടും സമയവും മാറാറുണ്ടോ?'), ('A', 'A', 'എല്ലാം മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ സൂക്ഷിക്കുക.')],
 'വിവരങ്ങൾ ചോദിക്കുക\nഎഴുതി വാചിക്കുക', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ടിനായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ റൂട്ടും സമയവും ദിവസവും മാറാം. കൃത്യമായ വിവരങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ വാങ്ങുക. പ്ലാനിംഗ് എങ്ങനെയാണ് ചെയ്യാറുള്ളത്?',
 cap_en='Save the date shoots need clear planning as routes and timings vary by boat. Always ask the operator and get details in writing on WhatsApp. How do you plan your shoot schedule?',
 cap_mg='Save the date shoot cheyyumbol routeum samayavum maram. Operatornodu chodichu whatsappil details vaanguka. Ningal ingane plan cheyyarundo?')

duo('shd037', 'prewedding', 'A', 'hotellobby', 'ബോട്ട് ഷൂട്ട്\nഅനുമതി ഉണ്ടോ?\nചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'ജെയ്സൺ, ബോട്ടിനുള്ളിൽ ഷൂട്ട് ചെയ്യാമോ?'), ('V', 'V', 'നീതൂ, എല്ലാ ബോടിലും അനുമതി ഉണ്ടോ?'), ('A', 'A', 'ആദ്യം തന്നെ അനുമതി ചോദിക്കുക.'), ('V', 'wide', 'വ്യക്തത വരുത്തി മുന്നോട്ട് പോകൂ.')],
 'അനുമതി പ്രധാനം\nആദ്യം ചോദിക്കുക', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ബോട്ടിനുള്ളിൽ ഷൂട്ട് നടത്താൻ അനുമതി ആവശ്യമുണ്ടോ? ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്. ഷൂട്ട് ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിച്ചു മനസ്സിലാക്കൂ. അനുമതിയെക്കുറിച്ച് എന്ത് കരുതുന്നു?',
 cap_en='Are shoots allowed on board every boat? Rules vary by operator, so always ask beforehand. Have you checked if shooting is permitted on your chosen boat?',
 cap_mg='Boatullil shoot cheyyan anumathi undo? Ovvoru boatinum rules vyathyasamanu. Munpu thanne chodichu manassilakkuka. Ningal ithu sradhikarundo?')

duo('sht038', 'content_creator', 'A', 'homestay', '3 കാര്യം:\nഷൂട്ട് ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'ജോമോനേ, വെളിച്ചം, സുരക്ഷ, അനുമതി മൂന്നും വേണം.'), ('V', 'V', 'ടീനേ, ഇവയെല്ലാം ശരിയാണോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതിവാങ്ങുക.')],
 'മൂന്ന് കാര്യങ്ങൾ\nഓർമ്മയിൽ വെക്കുക', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='സുഹൃത്തേ, ഫോട്ടോ ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ. ഷൂട്ട് സമയത്ത് വെളിച്ചവും സുരക്ഷയും അനുമതിയും പ്രധാനമാണ്. ഇവയെല്ലാം കൃത്യമായി ചോദിച്ചുറപ്പിക്കാൻ ഈ റീൽ അവന് അയക്കൂ.',
 cap_en='Send this reel to a friend planning a shoot. Lighting, safety, and permissions are crucial on board. Share this with them to help them plan better.',
 cap_mg='Shoot plan cheyyunna koottukaran ithu ayachukodukku. Velichavum surakshayu anumathiyum mukhya karyamanu. Ithu avarude sahayakkayi share cheyyu.')

