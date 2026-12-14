# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grt212', 'bachelor_trip', 'A', 'hotellobby', 'ഗ്രൂപ്പ് ട്രിപ്പിന് മുൻപ് ഇത് ചെയ്യൂ', [('A', 'wide', 'ജെയ്സൺ, കൂട്ടുകാരോടൊപ്പം യാത്ര പ്ലാൻ ചെയ്യുകയാണോ?'), ('V', 'V', 'നീതൂ, എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കൂ.'), ('A', 'A', 'റൂട്ടും സമയവും എസിയും കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങി കൺഫേം ചെയ്യുക.')],
 'കൃത്യമായി ചോദിക്കൂ\nവിവരങ്ങൾ നേടൂ', topics.CTAS['group'][0], theme='tip',
 cap_ml='കൂട്ടുകാരുമായി ഒരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാനപ്പെട്ട വിവരങ്ങൾ വാട്സാപ്പിൽ തന്നെ ചോദിച്ചു വാങ്ങുക. ഇത് യാത്ര എളുപ്പമാക്കും.',
 cap_en='When planning a trip with friends, get all details confirmed on WhatsApp. This makes your trip smooth and clear.',
 cap_mg='Koottukarodomppam trip plan cheyyumbol mukhyappetta vivarangal whatsappil thanne chodichu vanguka.')
