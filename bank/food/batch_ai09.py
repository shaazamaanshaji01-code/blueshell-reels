# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd044', 'veg_family', 'B', 'houseboat', 'വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമാണോ ബോട്ടിൽ?', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾ വെജ് മാത്രം കഴിക്കുന്ന കുടുംബമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിൽ വെജ് ഫുഡ് കിട്ടുമോ എന്ന് സംശയമുണ്ട്.'), ('A', 'A', 'ഏത് മെനു വേണമെങ്കിലും ചോദിച്ചു മനസ്സിലാക്കാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെനു ചോദിച്ചു വാങ്ങി കൺഫോം ചെയ്യൂ.')],
 'വെജ് ചോദിച്ചു വാങ്ങുക\nവിശപ്പില്ലാതെ യാത്ര ചെയ്യാം', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ വെജിറ്റേറിയൻ ഭക്ഷണം ലഭിക്കുമോ എന്നതിനെക്കുറിച്ചുള്ള വിവരങ്ങൾ. നിങ്ങളുടെ യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ മെനു ചോദിച്ചു മനസ്സിലാക്കുക. ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn about vegetarian food options on houseboats before your trip. Always ask for the menu on WhatsApp in advance. Comment FOOD.',
 cap_mg='ഹൗസ്ബോട്ടിൽ വെജിറ്റേറിയൻ ഫുഡ് കിട്ടുമോ? വാട്സാപ്പിൽ മെനു ചോദിച്ചു വാങ്ങി കൺഫോം ചെയ്യൂ. ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.')
