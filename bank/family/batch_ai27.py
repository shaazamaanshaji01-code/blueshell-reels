# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt128', 'first_family_trip', 'A', 'houseboat', '3 കാര്യം: ആദ്യ കുടുംബ യാത്രയിൽ!', [('A', 'wide', 'ബൈജൂ, ആദ്യമായി പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്.'), ('V', 'V', 'ലക്ഷ്മീ, റൂട്ട് വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'A', 'സമയക്രമം എഴുതി വാങ്ങി വയ്ക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിക്കൂ.')],
 'ആദ്യ യാത്രയായാലും\nആലോചിച്ച് ചെയ്യാം', topics.CTAS['family'][0], theme='tip',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ഹൗസ്\u200cബോട്ട് യാത്ര പോകുന്നവർ ഈ 3 കാര്യം വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='First-timers traveling with family should ask these 3 things on WhatsApp.',
 cap_mg='Aadhyamayi kudumbathodoppam houseboat yatra pokunnavar ee 3 karyam WhatsApp-il chodichu manassilakkuka.')

duo('fmd130', 'first_family_trip', 'B', 'houseboat', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ മികച്ച ദിവസം?', [('A', 'wide', 'ബൈജൂ, விடுமுறை நாட்களில் തിരക്ക് കൂടുതലാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ശാന്തമായ ദിവസങ്ങൾ തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'മുൻകൂട്ടി പ്ലാൻ ചെയ്ത് സംസാരിക്കുക.'), ('V', 'wide', 'യാത്രാ ദിവസം കൃത്യമായി ചോദിക്കുക.')],
 'മികച്ച ദിവസം തിരഞ്ഞെടുത്ത്\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ കുടുംബത്തോടൊപ്പം ഹൗസ്\u200cബോട്ട് യാത്ര ചെയ്യാൻ ഏത് ദിവസമാണ് നല്ലതെന്ന് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Find out which day is best for a houseboat trip with family when coming on leave from the Gulf.',
 cap_mg='Gulf-il ninnu avadhikku varumbol kudumbathodoppam houseboat yatra cheyyan ethu divasamamanu nallatennu chodichu manassilakkoo.')

