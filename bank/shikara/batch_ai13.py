# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd065', 'elders_short', 'B', 'homestay', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടോ?\nയാത്രയിൽ ശ്രദ്ധിക്കേണ്ടത്\nചില കാര്യങ്ങളാണ്.', [('A', 'wide', 'ജോമോനേ, പ്രായമായവർ കൂടെയുണ്ടോ യാത്രയിൽ?'), ('V', 'V', 'ടീനേ, എങ്ങനെ കയറും?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് എളുപ്പമുള്ളത് തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'സുരക്ഷാ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.')],
 'സുരക്ഷയാണ്\nഏറ്റവും പ്രധാനം.', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവർ കൂടെയുണ്ടെങ്കിൽ ബോർഡിങ് പോയിന്റ് എളുപ്പമുള്ളത് നോക്കുക.',
 cap_en='Choose an easy boarding point if elders are travelling with you.',
 cap_mg='Muthirnavor undel easy aya boarding point nokkuka.')

duo('skd066', 'two_hours_only', 'A', 'canal', 'വലിയ ബോട്ടുകൾ പോകാത്ത\nവഴികൾ അറിയാമോ?\nഇതുവഴി പോകാം.', [('A', 'wide', 'സുനിലേ, ഇടവഴികളിലൂടെ പോകാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'പ്രിയേ, എങ്ങനെ പോകും?'), ('A', 'A', 'ചെറിയ ബോട്ടുകളിൽ കനാലുകൾ കാണാം.'), ('V', 'wide', 'സമയം ചോദിച്ചു മനസിലാക്കുക.')],
 'കനാലുകൾ കാണാൻ\nഇത് മികച്ചതാണ്.', topics.CTAS['shikara'][0], theme='new',
 cap_ml='വലിയ ബോട്ടുകൾക്ക് എത്താൻ പറ്റാത്ത ചെറിയ കനാലുകൾ കാണാൻ ഇത് സഹായിക്കും.',
 cap_en='Explore smaller canals where large boats cannot reach.',
 cap_mg='Valiya botukalkku pattanathatha kanalukal ith vazhi kanam.')

duo('skd067', 'day_trip', 'A', 'jetty', 'യാത്ര പോകും മുൻപ്\nഇത് ചോദിച്ചോ?\nഇല്ലെങ്കിൽ ശ്രദ്ധിക്കുക.', [('A', 'wide', 'അജ്മലേ, എല്ലാ കാര്യങ്ങളും ചോദിച്ചറിഞ്ഞോ?'), ('V', 'V', 'ഫാത്തിമാ, എന്ത് ചോദിക്കണം?'), ('A', 'A', 'യാത്രാ സമയവും ബോർഡിങ് പോയിന്റും ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ വാങ്ങുക.')],
 'സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ.', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ഈ വിവരം യാത്ര ചെയ്യാൻ പോകുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this useful information to your friend who loves traveling.',
 cap_mg='Ee vivaram yathra cheyyan pokunna koottukarkku ayachu kodukku.')

