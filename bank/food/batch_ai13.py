# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd054', 'veg_family', 'A', 'houseboat', 'വെജ് എന്ന് കരുതി ബോട്ട് ബുക്ക് ചെയ്തോ?', [('A', 'wide', 'ബൈജൂ, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമാണോ ബോട്ടിൽ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും വെജ് കിട്ടുമോ?'), ('A', 'A', 'മെനു ഓരോ ദിവസവും മാറാം, വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'wide', 'എഴുതി വാങ്ങിയില്ലെങ്കിൽ യാത്രയിൽ വിഷമമാകും.')],
 'വെജ് മെനു\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ വെജിറ്റേറിയൻ ഭക്ഷണം സംബന്ധിച്ച് പലർക്കും സംശയമുണ്ട്. യാത്രയ്ക്ക് മുൻപ് തന്നെ മെനു ചോദിച്ചു മനസ്സിലാക്കുക. വെജ് ആണെന്ന് ഉറപ്പാക്കാൻ വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങുക. നിങ്ങളുടെ അടുത്ത സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Many people have doubts about vegetarian food on houseboats. Always check the menu beforehand and get confirmation in writing. Send this to a friend who might need it.',
 cap_mg='ഹൗസ്ബോട്ടിലെ വെജിറ്റേറിയൻ ഭക്ഷണത്തെപ്പറ്റി അറിയാമോ? വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കൂ. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('fdd055', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ കിട്ടുമെന്ന് കരുതിയാണോ യാത്ര?', [('A', 'wide', 'അജ്മലേ, എല്ലാ മെനുവിലും കരിമീൻ ഉണ്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, കടൽ വിഭവങ്ങൾ എല്ലാവർക്കും കിട്ടുമോ?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ചും മെനു മാറും.'), ('V', 'wide', 'ഇഷ്ടമുള്ള വിഭവം ഉറപ്പാക്കാൻ മുൻകൂട്ടി ചോദിക്കൂ.')],
 'കരിമീൻ ഫ്രൈ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='കരിമീൻ എല്ലാ ബോട്ടിലും ഉറപ്പായും ഉണ്ടാകണം എന്നില്ല. ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യസ്തമായിരിക്കും. യാത്രയ്ക്ക് മുൻപ് തന്നെ താൽപ്പര്യമുള്ള വിഭവങ്ങളെപ്പറ്റി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Pearl spot fish might not be available on all boats automatically. Menus vary by boat and day. Ask in advance about your food preferences. Send this to your seafood-loving friend.',
 cap_mg='കരിമീൻ എല്ലാ ബോട്ടിലും കിട്ടണമെന്നില്ല. മെനു മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ റീൽ കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('fdd059', 'veg_family', 'A', 'balcony', 'ബോട്ടിലെ ഭക്ഷണം ഒരേപോലെയാണോ?', [('A', 'wide', 'വിവേക്, എല്ലാ ഹൗസ്ബോട്ടിലും ഒരേ മെനു ആണോ?'), ('V', 'V', 'അമ്മൂ, ഞങ്ങൾ വെജാണ്, എന്ത് ഭക്ഷ്ണം കിട്ടും?'), ('A', 'A', 'ഓരോ ബോട്ട് ഉടമകളും നൽകുന്നത് വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെനു ചോദിച്ച് ഉറപ്പ് വരുത്തൂ.')],
 'ഭക്ഷണ മെനു\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകളിലെ ഭക്ഷണം എല്ലായിടത്തും ഒരേപോലെ ആയിരിക്കില്ല. വെജിറ്റേറിയൻ ഭക്ഷണം സംബന്ധിച്ചും കൃത്യമായ ധാരണ ഉണ്ടാകണം. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Food in houseboats is not the same everywhere. Always clarify vegetarian options and get the menu in writing on WhatsApp. Send this video to your friend.',
 cap_mg='ഹൗസ്ബോട്ടിലെ ഭക്ഷണം എല്ലായിടത്തും ഒരേപോലെ അല്ല. വെജ് ഫുഡിന്റെ കാര്യം വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കൂ. ഈ റീൽ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')
