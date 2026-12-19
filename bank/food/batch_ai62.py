# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd299', 'veg_family', 'B', 'veranda', 'വെജിറ്റേറിയൻ ഫാമിലി ബോട്ട് യാത്ര മെനു', [('A', 'wide', 'ബാലാ, ഞങ്ങൾ വെജിറ്റേറിയൻ കുടുംബമാണ്, ബോട്ടിലെ ഭക്ഷണം എങ്ങനെയെന്ന് അറിയാമോ?'), ('V', 'V', 'ശാന്തേ, പല ബോട്ടുകളിലും വെജ് മീൽസ് നൽകുന്നുണ്ട്.'), ('A', 'A', 'നമുക്ക് ഇഷ്ടമുള്ള വിഭവങ്ങൾ ചോദിച്ചു വാങ്ങാമോ?'), ('V', 'wide', 'എല്ലാ ബോട്ടിലും ഒരേ മെനു ആയിരിക്കില്ല.'), ('V', 'V', 'ചോദിക്കാതിരുന്നാൽ ഇഷ്ടമുള്ളത് കിട്ടാതെ വരും.'), ('A', 'wide', 'ഞാൻ വാട്സാപ്പിൽ മെനു ചോദിച്ച് ഉറപ്പിക്കാം.')],
 'മെനു ചോദിച്ച് വാങ്ങൂ\nസംശയം തീർക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബത്തോടൊപ്പം യാത്ര ചെയ്യുന്ന സുഹൃത്തിന് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this information to your friend who travels with a vegetarian family.',
 cap_mg='Veg family-kkumay yatra cheyyunna friend-inu ee vivaram ayachukodukkuka.')

duo('fdd300', 'seafood_lover', 'B', 'houseboat', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്നവർ അറിയാൻ', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ട് യാത്രയിൽ കടൽ വിഭവങ്ങൾ കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, മിക്ക ബോട്ടുകളിലും നാടൻ മീൻ വിഭവങ്ങൾ ഉണ്ട്.'), ('A', 'A', 'നമുക്ക് പ്രത്യേകമായി ഫിഷ് ഫ്രൈ ചോദിക്കാമോ?'), ('V', 'wide', 'ഓരോ ദിവസത്തെയും ലഭ്യത അനുസരിച്ചാണ് ഇത്.'), ('V', 'V', 'ചോദിച്ചു ഉറപ്പാക്കാത്തത് പലപ്പോഴും നിരാശയാകും.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം സീഫുഡ് പ്രേമിക്ക് അയക്കാം.')],
 'മുൻകൂട്ടി ചോദിക്കൂ\nതീരുമാനമെടുക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='സീഫുഡ് കഴിക്കാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who loves seafood.',
 cap_mg='Seafood ishtappedaunna friend-inu ee video ayachukodukkuka.')

