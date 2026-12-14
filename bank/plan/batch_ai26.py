# plan: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld129', 'airport_arrival', 'B', 'jetty', 'എയർപോർട്ടിൽ നിന്ന് ആലപ്പുഴ എങ്ങനെ?', [('A', 'wide', 'അജ്മലേ, കോച്ചി എയർപോർട്ടിൽ ഇറങ്ങി നേരെ ബോട്ടിലേക്ക് പോകാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, 85 കിലോമീറ്റർ ദൂരം. ട്രാഫിക് അനുസരിച്ച് സമയം മാറും.'), ('A', 'A', 'എത്തിയ സമയവും ബോട്ട് സമയവും ചോദിച്ച് വാട്\u200cസാപ്പിൽ എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'ട്രാഫിക് നോക്കി സമയം കണക്കാക്കുമ്പോൾ ബഫർ വേണം.')],
 'എയർപോർട്ട് ട്രാൻസ്പോർട്ട്\nപ്ലാൻ മുൻപ് ചെയ്യൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='കോച്ചി എയർപോർട്ടിൽ നിന്ന് ആലപ്പുഴ ഹൗസ്ബോട്ട് ജെട്ടി വരെ 85 കിലോമീറ്റർ. ട്രാഫിക് അനുസരിച്ച് യാത്രാ സമയം മാറാം. എത്തിയ സമയവും ബോട്ട് സമയവും വാട്\u200cസാപ്പിൽ എഴുത്തിൽ തെളിവ് വാങ്ങൂ. നിങ്ങൾ എപ്പോൾ എത്തുന്നു?',
 cap_en='From Kochi Airport to Alappuzha houseboat jetty is about 85 km. Travel time varies with traffic. Confirm your arrival and boat time in writing on WhatsApp. When are you arriving?',
 cap_mg='Kochi Airport il ninnu Alappuzha houseboat jetti varayude 85 km. Traffic anussarikkunna travel time maarum. Arrival time um boat time um WhatsAppil writing-il thervil vangk. Ninge eppol ethum?')

duo('pld130', 'train_arrival', 'B', 'railway', 'റെയിൽവേ സ്റ്റേഷനിൽ ഇറങ്ങി ഉടൻ പോകാം?', [('A', 'wide', 'ദിനേശേ, ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ ഇറങ്ങി ഉടൻ ബോട്ടിലേക്ക് പോകാമോ?'), ('V', 'V', 'ഷീബേ, ലഗ്ഗേജ് ഡ്രോപ്പ് ചെയ്യാൻ ലോക്കർ അല്ലെങ്കിൽ ഹോട്ടൽ വേണോ?'), ('A', 'A', 'ലഗ്ഗേജ് എങ്ങനെ സേവ് ചെയ്യും എന്ന് അവതാരത്തിൽ ചോദിക്കൂ.'), ('V', 'wide', 'ലഗ്ഗേജ് പ്രോബ്ലം ഇല്ലാതെ ബോട്ടിൽ കയറൂ.')],
 'ലഗ്ഗേജ് പ്ലാൻ\nമുൻപ് ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ ഇറങ്ങുമ്പോൾ ലഗ്ഗേജ് എങ്ങനെ സേവ് ചെയ്യും? ലോക്കർ അല്ലെങ്കിൽ ഹോട്ടൽ ഓപ്ഷൻ ചോദിക്കൂ. ബോട്ടിൽ കയറുമ്പോൾ ലഗ്ഗേജ് പ്രോബ്ലം ഇല്ലാതിരിക്കണം. നിങ്ങളുടെ ലഗ്ഗേജ് പ്ലാൻ എന്താണ്?',
 cap_en='When arriving at Alappuzha railway station, how to store luggage? Ask about locker or hotel options. Ensure no luggage issues when boarding the boat. What is your luggage plan?',
 cap_mg='Alappuzha railway stationil irangunappol luggage enge save cheyyum? Locker illa hotel option chodikku. Boatil kayrumappol luggage problem illathirikkunna. Ninge luggage plan enthan?')

duo('pld132', 'multi_day_kerala', 'A', 'veranda', 'ഒരു രാത്രി സ്റ്റേ ബോട്ടിന് മുൻപ് വേണോ?', [('A', 'wide', 'ബാലാ, ബോട്ടിന് മുൻപ് ഒരു രാത്രി സ്റ്റേ വേണോ?'), ('V', 'V', 'ശാന്തേ, എത്തിയ സമയം, ലഗ്ഗേജ്, ബോട്ട് സമയം. ഇവ നോക്കൂ.'), ('A', 'A', 'എത്തിയ സമയവും ബോട്ട് സമയവും ചോദിച്ച് എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'സമയം കണക്കാക്കുമ്പോൾ ബഫർ വേണം.')],
 'ഒരു രാത്രി സ്റ്റേ\nപ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ബോട്ടിന് മുൻപ് ഒരു രാത്രി സ്റ്റേ വേണോ? എത്തിയ സമയം, ലഗ്ഗേജ്, ബോട്ട് സമയം നോക്കൂ. എത്തിയ സമയവും ബോട്ട് സമയവും എഴുത്തിൽ തെളിവ് വാങ്ങൂ. നിങ്ങൾ ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്തുണ്ടോ?',
 cap_en='Do you need a night stay before the boat? Check arrival time, luggage, and boat time. Confirm arrival and boat time in writing. Have you planned a night stay?',
 cap_mg='Boat-kku munnpe oru raathri stay veenno? Arrival time, luggage, boat time nokku. Arrival um boat time um writing-il thervil vangk. Ninge oru raathri stay plan cheythundoo?')
