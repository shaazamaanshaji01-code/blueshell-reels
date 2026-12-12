# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd107', 'winter_visitor', 'A', 'sunset', 'സീസൺ സമയത്ത് റൂട്ട് മാറുമോ?', [('A', 'wide', 'ലിജോ, തിരക്കുള്ള ദിവസങ്ങളിൽ യാത്രാ റൂട്ട് മാറാം.'), ('V', 'V', 'രശ്മീ, ഇത് എല്ലാ ദിവസവും ഒരേപോലെയാണോ?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും റൂട്ട് വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഇക്കാര്യം ചോദിക്കൂ.')],
 'റൂട്ടുകൾ മാറാറുണ്ട്\nമുൻപ് ചോദിക്കുക', topics.CTAS['season'][0], theme='new',
 cap_ml='സീസൺ ദിവസങ്ങളിൽ റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ട്. യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Routes can change during peak season. Ask about this before your trip.',
 cap_mg='Season divasangalil routukal maran sadhyathayundu. Yathraykku munpu thanne ithu chodichu manassilakkoo.')

duo('snd108', 'festival_seeker', 'B', 'houseboat', 'ഓണം സീസണിൽ തിരക്ക് അറിയാമോ?', [('A', 'wide', 'ബൈജൂ, ഓണം ദിവസങ്ങളിൽ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യാം.'), ('V', 'V', 'ലക്ഷ്മീ, ഈ സമയത്ത് തിരക്ക് കൂടുതലായിരിക്കുമോ?'), ('A', 'A', 'ആവശ്യമായ വിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'തിരക്കുള്ള ദിവസം\nമുൻകൂട്ടി അറിയുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഓണം പോലുള്ള ആഘോഷ ദിവസങ്ങളിൽ തിരക്ക് കൂടുതലായിരിക്കും. യാത്രയ്ക്ക് മുൻപ് എല്ലാ വിവരങ്ങളും ചോദിച്ചുറപ്പക്കൂ.',
 cap_en='Festive seasons are busy. Confirm all details in writing beforehand.',
 cap_mg='Onam polulla aghosha divasangalil thirakk koodulayirikkum. Yathraykku munpu ella விவரങ്ങളും chodichurappakkoo.')
