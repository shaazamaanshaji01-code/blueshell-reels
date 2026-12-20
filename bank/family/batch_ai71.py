# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd298', 'first_family_trip', 'B', 'houseboat', 'ആദ്യ കുടുംബ യാത്രയിൽ സമയം മാറുമോ?', [('A', 'wide', 'ബൈജൂ, ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ സമയക്രമം എങ്ങനെയാണ്?'), ('V', 'V', 'ലക്ഷ്മീ, ചെക്ക് ഇൻ സമയവും ക്രൂയിസിങ് സമയവും ഓരോ ദിവസവും മാറാം.'), ('A', 'A', 'അത് ഉറപ്പിക്കാൻ എന്താണ് വഴി?'), ('V', 'wide', 'ഏത് ദിവസമാണ് യാത്ര എന്ന് പറഞ്ഞ് കൃത്യമായി ചോദിക്കുക.'), ('V', 'V', 'എസി പ്രവർത്തിക്കുന്ന സമയവും റൂട്ടും മുൻകൂട്ടി ചോദിച്ചറിയണം.'), ('A', 'wide', 'ഇനി യാത്രയ്ക്ക് മുൻപ് ഇതൊക്കെ ചോദിച്ചുറപ്പിക്കാം.')],
 'ആദ്യ യാത്ര\nകൃത്യമായി ചോദിച്ചറിയുക', topics.CTAS['family'][0], theme='new',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ സമയവും റൂട്ടും മാറാം. യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചറിയുക. ഈ വിവരം ഷെയർ ചെയ്യൂ.',
 cap_en='Timings and routes can change on your first family houseboat trip. Ask on WhatsApp before traveling. Share this info.',
 cap_mg='Aadhyamayi kutumbathodoppam houseboat yatra cheymbol samayavum routum maram. Yatraykku munpu WhatsApp-il chodichariyuka.')
