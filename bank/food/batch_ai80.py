# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd375', 'seafood_lover', 'B', 'canal', 'കരിമീൻ ഫ്രൈ ഉറപ്പ് വരുത്താൻ പറ്റില്ലേ?', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ കരിമീൻ ഫ്രൈ കിട്ടുമെന്ന് ഉറപ്പിച്ച് പറയാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, ഇല്ല, എല്ലാ ദിവസവും ഒരേ മെനു ആയിരിക്കില്ല.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും കരിമീൻ ഉണ്ടാകില്ലേ?'), ('V', 'wide', 'അത് ഓരോ ബോട്ടിന്റെയും ദിവസത്തെ മെനു അനുസരിച്ച് മാറും.'), ('V', 'V', 'വേണമെങ്കിൽ മുൻകൂട്ടി പറഞ്ഞ് ചോദിച്ചു ഉറപ്പിക്കുക മാത്രമാണ് വഴി.'), ('A', 'wide', 'ശരി, യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചു മനസിലാക്കാം.')],
 'കരിമീൻ ഉറപ്പില്ല\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ബോട്ടിൽ കരിമീൻ ഫ്രൈ ഉറപ്പായും കിട്ടുമോ? എല്ലാ ദിവസവും ഒരേ മെനു വരണമെന്നില്ല. ആലപ്പുഴ ബോട്ട് യാത്രയെക്കുറിച്ച് കൂടുതൽ അറിയാൻ ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Can we get Karimeen fry for sure on boats? Menus vary daily. Comment food to know more about Alleppey boat trips.',
 cap_mg='Boatil Karimeen fry urappaayum kittumo? Ella ദിവസവും orae menu varanamennilla. Alleppey boat trip-inepatti kooduthal ariyaan food ennu comment cheyyoo.')
