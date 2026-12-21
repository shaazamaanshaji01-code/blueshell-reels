# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld300', 'multi_day_kerala', 'B', 'hotellobby', 'ഒരു ദിവസം മാത്രമാണോ ആലപ്പുഴയിൽ?', [('A', 'wide', 'ജെയ്സൺ, ഒരു ദിവസം മാത്രം ഉണ്ടെങ്കിൽ എങ്ങനെ പ്ലാൻ ചെയ്യും?'), ('V', 'V', 'നീതൂ, ബോട്ടിന് മുൻപൊരു രാത്രി സ്റ്റേ വേണോ എന്ന് നോക്കാം.'), ('A', 'A', 'അത് ആവശ്യമാണോ?'), ('V', 'wide', 'യാത്ര എളുപ്പമാക്കാൻ ഒരു രാത്രി സ്റ്റേ നല്ലതാണ്.'), ('V', 'V', 'റൂട്ടും സമയവും ഓരോ ബോട്ടിനും മാറും.'), ('A', 'wide', 'ഞാൻ ഇത് മുൻകൂട്ടി പ്ലാൻ ചെയ്യാം.')],
 'ഒരു ദിവസം\nകൃത്യമായി പ്ലാൻ ചെയ്യുക', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ഒരു ദിവസം മാത്രമാണ് ഉള്ളതെങ്കിൽ സ്റ്റേ കൂടി പ്ലാൻ ചെയ്യണം. ബോട്ട് യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി നിൽക്കുന്നത് എങ്ങനെയുണ്ട്?',
 cap_en='Got only one day in Alleppey? Plan a night stay before the boat trip. How do you manage single day trips?',
 cap_mg='Oru divasam mathram aanu ullathenkil stay koodi plan cheyyanam. Boat yathraykku munpu oru rathri nilkkunnathu enganeyundu?')
