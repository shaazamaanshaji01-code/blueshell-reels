# check: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd119', 'online_booker', 'A', 'home', 'അഡ്വാൻസ് കൊടുത്താൽ റീസീറ്റ് വേണോ?', [('A', 'wide', 'അരുണേ, വാട്സാപ്പിൽ അഡ്വാൻസ് അയച്ചപ്പോൾ റീസീറ്റ് ചോദിക്കാൻ മറന്നു.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്തിന് റീസീറ്റ് വേണ്ടിരുന്നു?'), ('A', 'A', 'പിന്നീട് ഏതെങ്കിലും വിഷയത്തിൽ സാക്ഷ്യം വേണമെങ്കിൽ അത് തേണേണ്ടി വരും.'), ('V', 'wide', 'കാശം അയച്ച ഉടൻ റീസീറ്റ് ചോദിക്കുക.')],
 'റീസീറ്റ് ഇല്ലാതെ\nഅഡ്വാൻസ് കൊടുക്കരുത്.', topics.CTAS['check'][0], theme='faq',
 cap_ml='ബോട്ട് ബുക്കിംഗ് ചെയ്യുമ്പോൾ അഡ്വാൻസ് അയക്കുന്നതാണ് സാധാരണ. പക്ഷേ റീസീറ്റ് വേണ്ടത് കർതവ്യമാണ്. നിങ്ങളും റീസീറ്റ് ചോദിക്കാറുണ്ടോ?',
 cap_en='Paying an advance for a boat booking is common. But asking for a receipt is essential. Do you always ask for one?',
 cap_mg='Boat booking aayippol advance ayakkanam satharanam. Pakshe receipt vendu karthavam. Ningingum receipt chodikkaarayundo?')

duo('ckd120', 'first_booking', 'A', 'kitchen', 'എസിന്റെ മണിക്കൂറുകൾ എഴുതി വാങ്ങിയോ?', [('A', 'wide', 'രാജേഷേ, രാത്രി എസി ഇല്ലാത്തത് കൊണ്ട് ഒരുക്കം കേടായി.'), ('V', 'V', 'ബിന്ദൂ, എസിന്റെ മണിക്കൂറുകൾ മുൻപ് ചോദിച്ചിരുന്നോ?'), ('A', 'A', 'എല്ലാ ബോട്ടിലും എസി മണിക്കൂറുകൾ ഒന്നല്ല, വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'എസിന്റെ സമയം എഴുതി വാങ്ങിയാൽ മാത്രം അറിയാം.')],
 'എസിന്റെ സമയം\nഎഴുതി വാങ്ങൂ.', topics.CTAS['check'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ എസി എത്ര മണിക്കൂർ ഉണ്ട് എന്ന് മുൻപ് അറിയാം. ഇത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് വളരെ അത്യാവശ്യമാണ്. എസി മണിക്കൂറുകൾ ചോദിച്ചോ?',
 cap_en='Know how many hours of AC are included in your houseboat. Getting this in writing on WhatsApp is crucial. Did you ask about AC hours?',
 cap_mg='Houseboat-il AC ethra manikura undo munnppo ariyam. Ith vattsaapp-il ezhuthi vaangattu vladhe athyavasyam. AC manikura chodikko?')

duo('ckd122', 'big_group_booking', 'B', 'home', 'എത്ര പേരെങ്കിലും ബുക്ക് ചെയ്യാമോ?', [('A', 'wide', 'അരുണേ, എനിക്ക് 10 പേർ കൂടെ പോകണം, ഒരു ബോട്ട് മതിയോ?'), ('V', 'V', 'സ്നേഹേ, എല്ലാ ബോട്ടിലും ആളുകളുടെ പരിധി ഒന്നല്ല.'), ('A', 'A', 'ഏറ്റവും കൂടുതൽ എത്ര പേർ നിൽക്കാമെന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'പരിധി നോക്കി മാത്രം ബുക്ക് ചെയ്യുക.')],
 'ആളുകളുടെ പരിധി\nവാട്സാപ്പിൽ ചോദിക്കൂ.', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂട്ടമായി യാത്ര പോകുമ്പോൾ ബോട്ടിന്റെ പരിധി അറിയാം. എല്ലാ ബോട്ടിലും ആളുകളുടെ എണ്ണം അനുവദിക്കുന്നില്ല. നിങ്ങളുടെ സംഘത്തിന് മതിയോ എന്ന് ചോദിച്ചോ?',
 cap_en="When travelling in a group, know the boat's capacity. Not all boats allow the same number of guests. Did you ask if it fits your group?",
 cap_mg='Kuttamaayi yatra pokumbol boatinte paridhi ariyam. Ellaa boat-ilum aaluglude ennam anuvadhikkunnil. Ningingude songhathin mathiyo ennod chodikko?')

duo('ckd123', 'far_away_booker', 'A', 'railway', 'മഴ വന്നാൽ വാല്യം തിരികെ കിട്ടുമോ?', [('A', 'wide', 'ദിനേശേ, മഴ കാരണം യാത്ര റദ്ദാക്കി, അഡ്വാൻസ് തിരികെ കിട്ടാഞ്ഞു.'), ('V', 'V', 'ഷീബേ, മഴ വന്നാൽ എന്ത് ചെയ്യും എന്ന് ചോദിച്ചിരുന്നോ?'), ('A', 'A', 'മഴ ഉൾപ്പെടെ ക്യാൻസലേഷൻ നിയമം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'നിയമം എഴുതി വാങ്ങിയില്ലെങ്കിൽ പണം നഷ്ടപ്പെടാം.')],
 'മഴ നിയമം\nഎഴുതി വാങ്ങുക.', topics.CTAS['check'][0], theme='new',
 cap_ml='മഴ കാരണം യാത്ര റദ്ദാക്കുമ്പോൾ അഡ്വാൻസ് തിരികെ കിട്ടണോ എന്ന് ആശങ്കയുണ്ടാകും. ഇത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് അത്യാവശ്യമാണ്. മഴ നിയമം ചോദിച്ചോ?',
 cap_en='Worry about getting an advance back if travel is cancelled due to rain. Getting the rain cancellation rule in writing on WhatsApp is essential. Did you ask about the rain rule?',
 cap_mg='Maza karanan yatra raddakkumbol advance thirike kittano ennod ashankayundo. Ith vattsaapp-il ezhuthi vaangattu athyavasyam. Maza niyamam chodikko?')

duo('ckd124', 'online_booker', 'B', 'hotellobby', 'ഇത് ഒരു സുഹൃത്ത്\u200cക്ക് അയയ്ക്കൂ!', [('A', 'wide', 'ജെയ്സൺ, ഒരാൾക്ക് ആദ്യമായി ബോട്ട് ബുക്ക് ചെയ്യണം, എന്ത് ചോദിക്കണം എന്ന് അറിയുന്നില്ല.'), ('V', 'V', 'നീതൂ, എന്തൊക്കെ ചോദിക്കണം എന്ന് രണ്ടാമത്തെ വരിയിൽ നോക്കൂ.'), ('A', 'A', 'ബോട്ടിന്റെ വീഡിയോ, എസി മണിക്കൂറുകൾ, ക്രൂസ് സമയം വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'ഇത് അറിയാത്തത് കൊണ്ട് പണം നഷ്ടപ്പെടാം.')],
 'ഇത് ആദ്യമായി\nബുക്ക് ചെയ്യുന്നവർക്ക് അയയ്ക്കൂ.', topics.CTAS['check'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിംഗ് ചെയ്യുമ്പോൾ ചോദിക്കുന്ന കാര്യങ്ങളെല്ലാം ഇവിടെ ഉണ്ട്. നിങ്ങളുടെ സുഹൃത്ത് ആദ്യമായി ബുക്ക് ചെയ്യുന്നുണ്ടെങ്കിൽ ഇത് അയയ്ക്കൂ. നിങ്ങളുടെ സുഹൃത്ത് ഇത് വായിച്ചുവോ?',
 cap_en='Here are the things to ask when booking a houseboat. If your friend is booking for the first time, send this to them. Did your friend read this?',
 cap_mg='Houseboat booking aayippol chodikkan karyangalellam ivide undo. Ningingude suhrud adyamai booking cheyyundenukil ith ayakkoo. Ningingude suhrud ith vaichuvo?')
