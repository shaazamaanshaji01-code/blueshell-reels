# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sht125', 'brand_shoot', 'A', 'sunset', '3 കാര്യം: ബ്രാൻഡ് ഷൂട്ട്', [('A', 'wide', 'ലിജോ, വസ്ത്രങ്ങൾ മാറ്റാൻ ഇടമുണ്ടോ?'), ('V', 'V', 'രശ്മീ, റൂട്ടും സമയവും ചോദിച്ചറിയുക.'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിംഗ് അത്യാവശ്യമാണ്.')],
 'വിവരങ്ങൾ എല്ലാം\nഎഴുതി വാങ്ങുക', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ബ്രാൻഡ് ഷൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. വസ്ത്രങ്ങൾ മാറ്റാനുള്ള സൗകര്യം, റൂട്ട്, സമയം എന്നിവ ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Planning a brand shoot on a houseboat? Remember these 3 things: check for outfit change spaces, cruising hours, and get all details in writing on WhatsApp.',
 cap_mg='Brand shoot cheyyumbol 3 karyam: dress change cheyyan sthalam undo, route, timing enniya chodhichu WhatsApp-il medikkuka.')
