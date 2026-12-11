# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd053', 'monsoon_lover', 'A', 'houseboat', 'മഴക്കാലത്ത് മഴ ഉറപ്പായും പെയ്യുമോ?', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് പോയാൽ മഴ കാണാമല്ലോ.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ മഴ ഉറപ്പ് പറയാൻ പറ്റുമോ?'), ('A', 'A', 'ഐഎംഡി പ്രവചനം നോക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ചുറപ്പിക്കുക.')],
 'കാലാവസ്ഥ പരിശോധിക്കുക\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ കാലാവസ്ഥ മുൻകൂട്ടി അറിയുക. ഐഎംഡി പ്രവചനം നോക്കുന്നത് നല്ലതാണ്. ഈ വീഡിയോ ആ നാട്ടിലെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check the weather before traveling in the monsoon. Always look at IMD forecasts. Send this reel to your friend who loves rain trips.',
 cap_mg='Mazhakkalath yathra cheyyumbol kalavastha munkootti ariyunnu. IMD pravachanam nokkuka. ee video aniyanthrikamayi koottukaranaykk ayakku.')

duo('snd057', 'winter_visitor', 'A', 'homestay', 'ശീതകാലത്ത് യാത്ര ചെയ്യാറുണ്ടോ?', [('A', 'wide', 'ജോമോനേ, ഈ സമയത്ത് യാത്ര നല്ലതാണ്.'), ('V', 'V', 'ടീനേ, എല്ലാ ദിവസവും ഒരേ പോലെയാണോ?'), ('A', 'A', 'തിരക്ക് വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'വ്യവസ്ഥകൾ ചോദിച്ചറിയുക.')],
 'വ്യവസ്ഥകൾ മാറും\nചോദിച്ചറിയുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='ശീതകാലത്ത് ആലപ്പുഴയിലേക്ക് നിരവധി പേർ എത്താറുണ്ട്. ആ സമയത്തെ റൂട്ടുകളും സമയവും ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. നിങ്ങൾ എപ്പോഴാണ് പോകുന്നത്?',
 cap_en='Many people visit Alappuzha during winter. Routes and timings can vary for each boat during this time. When are you planning to go?',
 cap_mg='Sheetakalath Alappuzhayilekku niravadhi per etharundu. Aa samayathe rootukalum samayavum ororo bottinum vyathyasappedaam. Ningal eppozhanu pokunnathu?')
