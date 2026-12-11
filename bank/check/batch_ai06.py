# check: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd031', 'online_booker', 'A', 'home', 'ഫോട്ടോ മാത്രം വിശ്വസിക്കരുത്!', [('A', 'wide', 'അരുണേ, ഇൻസ്റ്റാഗ്രാമിൽ കണ്ട ഫോട്ടോ മാത്രം നോക്കി ബുക്ക് ചെയ്തോ.'), ('V', 'V', 'സ്നേഹേ, അതേ, പക്ഷേ ബോട്ട് എങ്ങനെ എന്ന് അറിയില്ലെന്ന്.'), ('A', 'A', 'ബോട്ടിന്റെ നാമവും ആ റിയൽ ടൈം വീഡിയോയും ചോദിക്കൂ.'), ('V', 'wide', 'ഫോട്ടോ അല്ല, വീഡിയോ തന്നെയാണ് സത്യം.')],
 'വീഡിയോ ചോദിക്കൂ\nഅതിന്റെ ശേഷം ബുക്ക് ചെയ്യൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഭാരത്തിൽ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോ മാത്രം മതിയല്ല. ആ ബോട്ടിന്റെ നാമം അറിയാൻ ഒരു റിയൽ ടൈം വീഡിയോ ചോദിക്കൂ. നിങ്ങൾ ഇത് ചെയ്യുമോ?',
 cap_en='When booking a houseboat online, photos are not enough. Ask for a recent video of the actual boat and its name to be sure. Will you do this?',
 cap_mg='Online houseboat booking-il photo matram eppol. Recent video and boat name thoinukku. Eniku chethum?')

duo('ckd032', 'first_booking', 'A', 'jetty', 'എന്തെല്ലാം ഉൾപ്പെടുന്നു എന്ന് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, പൈസ കൊടുത്തു, പക്ഷേ എസി കെട്ടിപ്പിടിച്ചു.'), ('V', 'V', 'ഫാത്തിമാ, എന്താണ് ഉൾപ്പെട്ടത് എന്ന് പേപ്പറിൽ എഴുതില്ലോ?'), ('A', 'A', 'എസിന്റെ മണിക്കൂറും ക്രൂസിംഗ് സമയവും വാട്സാപ്പിൽ എഴുതി എടുക്കൂ.'), ('V', 'wide', 'വായിച്ചത് അല്ല, എഴുതിയത് മാത്രം വിശ്വസിക്കൂ.')],
 'എഴുതി എടുക്കൂ\nവായിച്ചത് വിശ്വസിക്കരുത്', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ഉൾപ്പെടുന്നു എന്ന് എഴുതി എടുക്കുക. വാക്കുകൾ മാത്രം മതിയല്ല. നിങ്ങൾ ഇത് ചെയ്തിട്ടുണ്ടോ?',
 cap_en='For your first boat booking, get the inclusions like AC hours and cruising time in writing on WhatsApp. Words alone are not enough. Did you do this?',
 cap_mg='First boat booking-il inclusions like AC hours and cruising time-ayi written-il edukku. Words matrum eppol. Iniku chethittundo?')

duo('ckd033', 'burned_before', 'B', 'canal', 'അധികം ആളുകൾ ഉണ്ടോ എന്ന് ചോദിച്ചോ?', [('A', 'wide', 'സുനിലേ, കൂട്ടമായി പോയി, പക്ഷേ ബെഡ് മാത്രം മതിയായില്ല.'), ('V', 'V', 'പ്രിയേ, എത്ര പേരാണ് പരമാവധി വരാവുന്നതെന്ന് ചോദിച്ചോ?'), ('A', 'A', 'ഗസ്റ്റ് ലിമിറ്റും എക്സ്ട്രാ റൂളും വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി എടുക്കൂ.'), ('V', 'wide', 'മുന്നോട്ട് ചോദിച്ചാൽ പിന്നെ കോപിക്കേണ്ട.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nഎഴുതി എടുക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂട്ടമായി യാത്ര പോകുമ്പോൾ ബോട്ടിലെ പരമാവധി ആളുകൾ എത്ര എന്ന് അറിയാൻ മറക്കരുത്. എക്സ്ട്രാ പേരുള്ളതിന്റെ നിയമവും എഴുതി എടുക്കൂ. നിങ്ങൾ ചോദിച്ചോ?',
 cap_en="When traveling in a group, don't forget to ask for the maximum guest limit on the boat. Also get the rules for extra people in writing. Did you ask?",
 cap_mg='Group travel-il boat-il max guest limit evar eppol. Extra people rules-ayi written-il edukku. Iniku chodichonam?')

duo('ckd035', 'far_away_booker', 'A', 'ferry', 'യറ്റം കിട്ടാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ടോണീ, കാലാവസ്ഥ മോശമാണെന്ന് കേട്ട് പേടി ഓടി.'), ('V', 'V', 'മീരേ, അടുത്ത വർഷം കേരളം പോകണം എന്നു പറഞ്ഞു.'), ('A', 'A', 'കാലാവസ്ഥ കാരണം ക്യാൻസൽ ആണെങ്കിൽ റിഫണ്ട് നിയമം ചോദിക്കൂ.'), ('V', 'wide', 'നിയമം അറിഞ്ഞാൽ ആശങ്ക ഇല്ല.')],
 'റിഫണ്ട് നിയമം\nചോദിച്ചറിയൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='കാലാവസ്ഥ മോശമായാൽ യാത്ര റദ്ദാക്കേണ്ടി വന്നാൽ പോലും പണം തിരികെ കിട്ടുന്ന നിയമം അറിയാൻ മറക്കരുത്. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കുക. നിങ്ങൾ ഇത് ചെയ്തിട്ടുണ്ടോ?',
 cap_en="Don't forget to ask about the refund policy if the trip is cancelled due to bad weather. Do this before you book. Did you do this?",
 cap_mg='Bad weather-il trip cancel aavum polum refund policy-ayi aliyam makkal. Booking-kunnam poryil chodichu. Iniku chethittundo?')

duo('ckd036', 'online_booker', 'A', 'beach', 'അഡ്വാൻസ് കൊടുത്ത ശേഷം പേടി അല്ലേ?', [('A', 'wide', 'നിഖിലേ, ആളുകൾക്ക് കൂടുതൽ അടുത്തേക്കും ഘട്ടി ഓടി.'), ('V', 'V', 'ദിവ്യേ, ബോട്ടിന്റെ നാമവും വീഡിയോയും ചോദിച്ചോ?'), ('A', 'A', 'ബോട്ടിന്റെ നാമം അറിയുക, റിയൽ ടൈം വീഡിയോയും എടുക്കുക.'), ('V', 'wide', 'സത്യം കാണാൻ വീഡിയോ മാത്രം മതി.')],
 'നാമം + വീഡിയോ\nഅത് മാത്രം മതി', topics.CTAS['check'][0], theme='crm',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അഡ്വാൻസ് കൊടുക്കുന്നതിന് മുൻപ് ബോട്ടിന്റെ നാമവും അത് തോന്നുന്ന വീഡിയോയും ചോദിക്കുക. ഫോട്ടോ മാത്രം മതിയല്ല. നിങ്ങൾ ഇത് ചെയ്തോ?',
 cap_en="Before paying the advance for a boat booking, ask for the boat's name and a recent video of it. Photos alone are not enough. Did you do this?",
 cap_mg='Boat booking-il advance thoonnu munnum boat name and recent video-ayi chodichu. Photo matrum eppol. Iniku chethonam?')

duo('ckt037', 'first_booking', 'A', 'kitchen', '3 കാര്യം: വാട്സാപ്പിൽ എഴുതി എടുക്കൂ!', [('A', 'wide', 'രാജേഷേ, എന്തൊക്കെ ചോദിക്കണം എന്ന് മറന്നു പോയി.'), ('V', 'V', 'ബിന്ദൂ, എന്നാൽ എന്താണ് ഏറ്റവും പ്രധാനം എന്ന് പറയൂ.'), ('A', 'A', 'ആഹാരം, എസി മണിക്കൂറും, ക്രൂസിംഗ് സമയവും എഴുതി എടുക്കൂ.'), ('V', 'wide', 'എഴുതിയത് മാത്രം വിശ്വസിക്കൂ.')],
 'എഴുതി എടുക്കൂ\nസുരക്ഷിതമാണ്', topics.CTAS['check'][0], theme='tip',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ആഹാരം, എസി മണിക്കൂറും, ക്രൂസിംഗ് സമയവും വാട്സാപ്പിൽ എഴുതി എടുക്കുക. വാക്കുകൾ മാത്രം മതിയല്ല. നിങ്ങൾ ഇത് ചെയ്യുമോ?',
 cap_en='When booking a boat, get the meals, AC hours, and cruising time in writing on WhatsApp. Words alone are not enough. Will you do this?',
 cap_mg='Boat booking-il meals, AC hours, and cruising time-ayi WhatsApp-il written-il edukku. Words matrum eppol. Iniku chethum?')

