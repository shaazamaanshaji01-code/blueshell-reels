# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld135', 'train_arrival', 'A', 'railway', 'ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ എത്തിയാൽ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ മാർഗ്ഗം എത്തുമ്പോൾ.'), ('V', 'V', 'ഷീബേ, സ്റ്റേഷനിൽ നിന്ന് എവിടേക്ക് പോകും?'), ('A', 'A', 'വാഹന സൗകര്യം നോക്കുക.'), ('V', 'wide', 'യാത്ര സുഗമമാക്കുക.')],
 'റെയിൽവേ സ്റ്റേഷൻ\nയാത്ര എളുപ്പമാക്കാം', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ എത്തിയാൽ അടുത്ത യാത്ര എങ്ങനെ പ്ലാൻ ചെയ്യണം? വിവരങ്ങൾ ചോദിച്ചറിയൂ.',
 cap_en='How to plan your next travel after reaching Alleppey railway station? Ask for details.',
 cap_mg='Alleppey railway station-il ethiyal adutha yathra engane plan cheyyanam? Vivarangal chodichariyoo.')

duo('pld136', 'out_of_state', 'A', 'homestay', 'യാത്രയ്ക്ക് മുൻപ് വിവരങ്ങൾ ചോദിച്ചറിയൂ', [('A', 'wide', 'ജോമോനേ, യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സംശയങ്ങൾ.'), ('V', 'V', 'ടീനേ, എല്ലാ കാര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'A', 'വാട്സാപ്പ് വഴി വിവരങ്ങൾ നേടുക.'), ('V', 'wide', 'എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nറൂട്ട് മനസ്സിലാക്കുക', topics.CTAS['plan'][0], theme='crm',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് എല്ലാ വിവരങ്ങളും ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പ് വഴി ചോദിക്കുന്നത് നന്നായിരിക്കും.',
 cap_en='Ask and understand all details before your trip. Getting info via WhatsApp is helpful.',
 cap_mg='Yathrakku munpu ella vivarangalum chodichu manassilakkuka. WhatsApp vazhi chodikkunnu nallathanu.')
