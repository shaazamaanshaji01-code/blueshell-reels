# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd087', 'two_hours_only', 'A', 'jetty', 'സമയം കുറവാണോ കായൽ കാണാൻ?\nവലിയ ബോട്ടുകൾ അല്ല വേണ്ടത്.\nചെറിയ ബോട്ടുകൾ നോക്കൂ.', [('A', 'wide', 'അജ്മലേ, രണ്ട് മണിക്കൂർ മാത്രം ഉണ്ടോ കായലിൽ പോകാൻ?'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെയാണ് ഈ ചെറിയ ബോട്ട് യാത്ര?'), ('A', 'A', 'ഇത്തരം യാത്രകൾക്ക് സമയം വളരെ കുറവാണ്.'), ('V', 'wide', 'കൃത്യമായ സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ചെറിയ യാത്രകൾക്ക്\nസമയം ചോദിക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='സമയം കുറവുള്ളപ്പോൾ വലിയ ബോട്ടുകൾ ഒഴിവാക്കാം. ചെറിയ ബോട്ടുകൾ വേഗത്തിൽ കായൽ കാണാൻ സഹായിക്കും. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Short on time? Small boats are great for quick backwater trips. When is your next trip planned?',
 cap_mg='Samayam kuravannol valiya botukal ozhivakkam. Cheriya botukal vegam kayal kanan sahajikkum. Ningalude adutha yatra eppozhanu?')

duo('skt089', 'sunset_seeker', 'B', 'sunset', '3 കാര്യം: സൂര്യാസ്തമയം കാണുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട ചില കാര്യങ്ങൾ.\nഇത് നോക്കൂ.', [('A', 'wide', 'ലിജോ, സൂര്യാസ്തമയം കാണാൻ എന്ത് സമയത്താണ് ഇറങ്ങേണ്ടത്?'), ('V', 'V', 'രശ്മീ, ഏത് സമയത്താണ് ഏറ്റവും നല്ലത്?'), ('A', 'A', 'സമയം നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'റൈഡ് സമയം ഓരോ ദിവസവും മാറാം.')],
 'സൂര്യാസ്തമയം കാണാൻ\nസമയം നോക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='സൂര്യാസ്തമയ സമയത്ത് കായലിൽ പോകാൻ ആഗ്രഹമുണ്ടോ? സമയം വളരെ പ്രധാനമാണ്. ഏത് സമയത്താണ് കായലിൽ കൂടുതൽ ഭംഗി?',
 cap_en='Want to see the sunset over the backwaters? Timing is very important. What time do you think is best?',
 cap_mg='Sooryastamaya samayathu kayalil pokan agrahamundo? Samayam valiya pradhanamanu. Ethu samayathanu kayalil kooduthal bhangi?')

duo('skd091', 'two_hours_only', 'B', 'canal', 'രണ്ട് മണിക്കൂർ സമയം\nമാത്രം ഉണ്ടോ കായലിൽ?\nഇത് അറിയണം.', [('A', 'wide', 'സുനിലേ, പെട്ടെന്ന് ഒന്ന് കായൽ ചുറ്റി കാണാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'പ്രിയേ, കുറഞ്ഞ സമയം കൊണ്ട് എവിടെ പോകാം?'), ('A', 'A', 'ചെറിയ ബോട്ട് യാത്രകൾ ഇതിന് അനുയോജ്യമാണ്.'), ('V', 'wide', 'സമയം സംബന്ധിച്ച് കൃത്യമായി ചോദിക്കുക.')],
 'ചെറിയ സമയത്ത്\nനല്ല യാത്രകൾ', topics.CTAS['shikara'][0], theme='new',
 cap_ml='കുറഞ്ഞ സമയം കൊണ്ട് കായൽ കാണാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഇത് ഉപകാരപ്പെടും. സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. പെട്ടെന്ന് ഒരു യാത്ര പോകാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Helpful for those who want to see the backwaters in a short time. Ask about timings clearly. Want to take a quick trip?',
 cap_mg='Kuranja samayam kondu kayal kanan agrahikkunverukku ithu upakarappadum. Samayam kruthyamayi chodichu manassilakkanam. Pettannu oru yatra pokan agrahamundo?')
