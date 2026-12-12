# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd070', 'veg_family', 'A', 'houseboat', 'വെജ് മെനു ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, വെജിറ്റേറിയൻ കുടുംബം ബോട്ട് യാത്ര പോകുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും വെജ് ഭക്ഷണം ഉണ്ടോ?'), ('A', 'A', 'മെനു ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പുവരുത്തുക.')],
 'വെജ് ചോദിച്ചറിയുക\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ എന്ന് യാത്രയ്ക്ക് മുൻപ് ചോദിക്കണം. ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യസ്തമായിരിക്കും. വെജ് ആണെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കൂ.',
 cap_en='Check if vegetarian food is available before your trip. Menus vary by boat. Always get confirmation in writing on WhatsApp.',
 cap_mg='Veg food boatil kittumo ennu yathrakku munpu chodikkannam. Menu vyathyasappadum. WhatsAppil ezhuthi vanguka.')
