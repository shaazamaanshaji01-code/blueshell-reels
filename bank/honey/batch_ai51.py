# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd236', 'newly_married', 'A', 'balcony', 'ഹണിമൂണിന് ഷെയറിംഗ് ബോട്ട് വേണ്ടോ?', [('A', 'wide', 'വിവേക്, ആദ്യത്തെ യാത്ര. വേറെ ആളുകൾ ഉണ്ടോ എന്ന് ഭയം.'), ('V', 'V', "അമ്മൂ, സ്വകാര്യത വേണമെങ്കിൽ 'ഓണിലി ബോട്ട്' എന്ന് ചോദിക്കൂ."), ('A', 'A', 'എങ്ങനെ ഉറപ്പാക്കും?'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതിയത് ഹോൾഡ് ചെയ്യൂ. വെറും വാക്ക് മതിയല്ല.'), ('V', 'V', 'ബോട്ടിൽ വേറെ ആരെയും കാണാൻ വേണ്ടാത്തതിനാലാണ് ഇത്.'), ('A', 'wide', 'നാളെയേ വാട്സാപ്പ് ചെയ്യാം.')],
 'സ്വകാര്യത വേണ്ടവർക്ക്\nഇത് അയക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml="ഹണിമൂൺ ബോട്ടിൽ വേറെ ആളുകൾ ഉണ്ടോ എന്ന് ഭയപ്പെടേണ്ടന്നില്ല. 'ഓണിലി ബോട്ട്' എന്ന് വാട്സാപ്പിൽ എഴുതി ശ്രദ്ധിക്കൂ. നിങ്ങളുടെ സ്വകാര്യത പാലിക്കാനാണ് ഇത്.",
 cap_en="Worried about others on your honeymoon boat? Ask for an 'only boat' on WhatsApp. This ensures total privacy for just the two of you.",
 cap_mg="Honeymoon boat-il vere aalukal undo ennu bhayamilla. 'Only boat' ennu WhatsApp-il ezhuthi shradhikkoo. Ningalude privacy paalikananu ithu.")

duo('hnd238', 'surprise_planner', 'A', 'veranda', 'കേക്ക് ആരാണ് കരുതുന്നത്?', [('A', 'wide', 'ബാലാ, സർപ്രൈസ് ആഗ്രഹിക്കുന്നു. കേക്ക് ആരാണുണ്ടാക്കുന്നത്?'), ('V', 'V', 'ശാന്തേ, ഓരോ ഓപ്പറേറ്ററും വ്യത്യസ്തമാണ്. ഇവർ ഒരുക്കുമോ എന്ന് ചോദിക്കൂ.'), ('A', 'A', 'അല്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ബോട്ടിൽ ഇല്ലെങ്കിൽ, ജെറ്റിയിൽ നിന്ന് കൊണ്ടുവരുന്നതാകാം.'), ('V', 'V', 'സർപ്രൈസ് പ്ലാൻ പാതിവഴി തുടങ്ങരുത്. മുൻപ് എഴുതിയ ഉറപ്പ് വേണം.'), ('A', 'wide', 'അപ്പോൾ ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'സിക്രീറ്റ് പ്ലാൻ\nഏർപ്പാടാക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹണിമൂണിൽ കേക്ക് സർപ്രൈസ് വേണോ? ഓരോ ബോട്ടിലും സർവീസ് വ്യത്യസ്തമാണ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് കേക്ക് ഉണ്ടോ എന്ന് ചോദിക്കൂ. പ്ലാൻ പാതിവഴി തീരാതിരിക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Want a cake surprise on your honeymoon? Services vary by boat. Ask before booking if they provide it. This ensures your surprise plan works out smoothly.',
 cap_mg='Honeymoon-il cake surprise vena? Oro boat-il service vythyasthamanu. Book cheyyunnu munnpu cake undo ennu chodikku. Plan pathi vazhi thiraathirikkunnu ithu sahaiyakkum.')

duo('hnd239', 'nri_couple', 'B', 'ferry', 'സൂര്യാസ്തമയം കാണാൻ സമയം?', [('A', 'wide', 'ടോണീ, സൂര്യാസ്തമയം കാണണം. ബോട്ട് എവിടെയാകും?'), ('V', 'V', 'മീരേ, ഭൂമിധരം അനുസരിച്ച് സമയം മാറുന്നു. ഫിക്സഡ് സമയം ഇല്ല.'), ('A', 'A', 'എങ്ങനെ അറിയാം?'), ('V', 'wide', 'ആ പ്രത്യേക ദിവസത്തെ സമയം ഓപ്പറേറ്ററിനോട് ചോദിക്കൂ.'), ('V', 'V', 'കായലിലെ ഭൂമിധരം മാറുമ്പോൾ കാഴ്ചയും മാറും. ഇത് അറിയാൻ വേണം.'), ('A', 'wide', 'ഇന്ന് തന്നെ ചോദിക്കാം.')],
 'കാഴ്ച നഷ്ടമാകരുത്\nസമയം ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='സൂര്യാസ്തമയം കാണാൻ ബോട്ട് എവിടെയാകും എന്ന് ഫിക്സഡ് ഇല്ല. ദിവസം അനുസരിച്ച് മാറും. യാത്രയ്ക്ക് മുൻപ് സമയം ചോദിക്കൂ. മനോഹര കാഴ്ച നഷ്ടമാകാതിരിക്കാൻ ഇത് വേണം.',
 cap_en="There is no fixed time for sunset views on the boat. It varies daily. Ask the operator before your trip. This ensures you don't miss the beautiful view.",
 cap_mg='Sunset kaanaan boat evideyaakkum ennu fixed illa. Divasam anusareechi marum. Yaathrayku munnpu samayam chodikku. Manohara kazhcha nashthamaakathirikku ithu venaam.')

duo('hnd241', 'newly_married', 'B', 'sunset', 'കേക്ക് വേണം. ആരാണ് ഒരുക്കുന്നത്?', [('A', 'wide', 'ലിജോ, കേക്ക് സർപ്രൈസ് വേണം. ആരാണ് ഒരുക്കുന്നതെന്ന് ചോദിച്ചോ?'), ('V', 'V', 'രശ്മീ, ബോട്ടിൽ ഉള്ളവർ അല്ല. പുറത്തുനിന്ന് കൊണ്ടുവരുന്നവരുമാകാം.'), ('A', 'A', 'എങ്ങനെ അറിയാം?'), ('V', 'wide', "ബുക്ക് ചെയ്യുമ്പോൾ 'കേക്ക് ഉണ്ടോ' എന്ന് വാട്സാപ്പിൽ ചോദിക്കൂ."), ('V', 'V', 'ഉറപ്പില്ലെങ്കിൽ, ജെറ്റിയിൽ നിന്ന് കൊണ്ടുവരുന്നതിനുള്ള സമയം നോക്കൂ.'), ('A', 'wide', 'ഇന്ന് തന്നെ ചോദിക്കാം.')],
 'സർപ്രൈസ് പ്ലാൻ\nഏർപ്പാടാക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='കേക്ക് സർപ്രൈസ് വേണമെങ്കിൽ ആരാണ് ഒരുക്കുന്നത് എന്ന് ചോദിക്കൂ. ബോട്ടിൽ ഉള്ളവർ അല്ല. പുറത്തുനിന്ന് കൊണ്ടുവരുന്നവരുമാകാം. ബുക്ക് ചെയ്യുമ്പോൾ വാട്സാപ്പിൽ ചോദിക്കൂ. പ്ലാൻ പാതിവഴി തീരാതിരിക്കാൻ.',
 cap_en='If you want a cake surprise, ask who is arranging it. It might not be from the boat. Ask on WhatsApp when booking. This prevents your plan from falling through.',
 cap_mg='Cake surprise vena mennu araan orukunnu ennu chodikku. Boat-il ullavar alla. Purathunnir konduvaranvarumakam. Book cheyyumbolil WhatsApp-il chodikku. Plan pathi vazhi thiraathirikkunnu.')

