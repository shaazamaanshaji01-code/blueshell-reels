# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd243', 'burned_before', 'A', 'veranda', 'അഡ്വാൻസ് കൊടുത്താൽ എന്ത് ശ്രദ്ധിക്കണം?', [('A', 'wide', 'ബാലാ, അഡ്വാൻസ് തുക നൽകിയാൽ റിസീറ്റ് ലഭിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, പണം അയച്ച ഉടൻ തന്നെ കൃത്യമായ റിസീറ്റ് വാങ്ങി സൂക്ഷിക്കണം.'), ('A', 'A', 'എത്ര തുക നൽകി എന്ന് അതിൽ ഉണ്ടാകുമോ?'), ('V', 'wide', 'അമൗണ്ടും ബാക്കി തുകയും കൃത്യമായി രേഖപ്പെടുത്തിയ റിസീറ്റ് വേണം.'), ('V', 'V', 'അല്ലാത്തപക്ഷം പിന്നീട് ആശയക്കുഴപ്പങ്ങൾ ഉണ്ടായേക്കാം.'), ('A', 'wide', 'ഇനി മുതൽ റിസീറ്റ് ചോദിച്ചു വാങ്ങാൻ ശ്രദ്ധിക്കാം.')],
 'റിസീറ്റ് ചോദിച്ചു\nവാങ്ങാൻ മറക്കരുത്', topics.CTAS['check'][0], theme='faq',
 cap_ml='അഡ്വാൻസ് തുക നൽകിയ ശേഷം കൃത്യമായ റിസീറ്റ് വാങ്ങി സൂക്ഷിക്കുന്നത് സുരക്ഷിതമാണ്.',
 cap_en='Always ensure you get a proper receipt after paying the advance amount.',
 cap_mg='Advance thuka nalkiya sesham receipt vaangi sookshikkuka.')

duo('ckt246', 'far_away_booker', 'A', 'railway', 'മഴ പെയ്താൽ ബുക്കിംഗ് ക്യാൻസൽ ചെയ്യുമോ?', [('A', 'wide', 'ദിനേശേ, യാത്രയുടെ ദിവസം മഴ പെയ്താൽ പണം തിരികെ ലഭിക്കുമോ?'), ('V', 'V', 'ഷീബേ, ഓരോ ഓപ്പറേറ്ററുടെയും ക്യാൻസലേഷൻ നിയമങ്ങൾ വ്യത്യാസപ്പെടും.'), ('A', 'A', 'ഇത് മുൻകൂട്ടി അറിയാൻ എന്താണ് വഴി?'), ('V', 'wide', 'മോശം കാലാവസ്ഥ ഉണ്ടായാൽ ഉള്ള നിയമങ്ങൾ ബുക്കിംഗിന് മുൻപ് ചോദിക്കുക.'), ('V', 'V', 'റീഫണ്ട് സംബന്ധിച്ച വിവരങ്ങൾ വാട്സാപ്പിൽ വ്യക്തമായി ചോദിക്കണം.'), ('A', 'wide', 'ഈ വിവരം അറിഞ്ഞിരിക്കുന്നത് എപ്പോഴും നല്ലതാണ്.')],
 'ക്യാൻസലേഷൻ നിയമം\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['check'][0], theme='tip',
 cap_ml='മഴയോ മറ്റ് മോശം കാലാവസ്ഥയോ ഉണ്ടായാൽ ബാധകമാകുന്ന ക്യാൻസലേഷൻ നിയമങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുക.',
 cap_en='Check the cancellation and refund rules regarding bad weather before booking.',
 cap_mg='Mazha peythaalulla cancellation rules munkootti chodichariyuka.')

