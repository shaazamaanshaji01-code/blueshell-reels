# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld236', 'multi_day_kerala', 'A', 'balcony', 'ആലപ്പുഴ യാത്രയ്ക്ക് എത്തുന്ന വഴി പ്ലാൻ', [('A', 'wide', 'വിവേക്, ഞങ്ങൾ രണ്ടു ദിവസത്തെ യാത്രയ്ക്കാണ് വരുന്നത്.'), ('V', 'V', 'അമ്മൂ, ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷൻ ഉണ്ട്.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് എന്ത് ചെയ്യണം?'), ('V', 'wide', 'റൂട്ട്, സമയം എന്നിവ ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'വാട്സാപ്പിൽ ചോദിച്ച് രേഖയായി വാങ്ങി വെക്കുക.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'വിവരങ്ങൾ ചോദിച്ചറിയൂ\nഎഴുതി സൂക്ഷിക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിലേക്ക് ട്രെയിൻ വഴിയും റോഡ് വഴിയും എത്തിച്ചേരാം. റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ വാങ്ങി വെക്കുക.',
 cap_en='Plan your multi-day trip to Alleppey by checking all routes and timings in writing. Drop your questions below.',
 cap_mg='Alleppey varumbol route, time ellam boat anusarichu marum. WhatsApp-il chodichu vaanguka.')

duo('pld238', 'train_arrival', 'A', 'canal', 'ട്രെയിൻ വഴി വരുമ്പോൾ ഇത് അറിയണം', [('A', 'wide', 'സുനിലേ, ഞങ്ങൾ ട്രെയിനിലാണ് ആലപ്പുഴ എത്തുന്നത്.'), ('V', 'V', 'പ്രിയേ, ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷൻ ലഭ്യമാണ്.'), ('A', 'A', 'നേരെ ബോട്ട് യാത്രയാകാമോ?'), ('V', 'wide', 'ട്രെയിൻ സമയം നോക്കി പ്ലാൻ ചെയ്യണം.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ ആ വിവരം ഇപ്പോൾ നോക്കാം.')],
 'ട്രെയിൻ യാത്രികർക്കായി\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ട്രെയിൻ വഴി ആലപ്പുഴ എത്തുന്നവർ യാത്രാ സമയക്രമം കൃത്യമായി പാലിക്കുക. വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.',
 cap_en='Arriving by train in Alleppey? Check your timings and get all details in writing. Share this with friends.',
 cap_mg='Train വഴി varunnavar time check cheyyuka. Details WhatsApp-il vaanguka.')

