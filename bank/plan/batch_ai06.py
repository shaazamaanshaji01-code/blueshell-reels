# plan: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld021', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ വൈകിയാൽ ബോട്ട് കാത്തിരിക്കുമോ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ വൈകിയാൽ ബോട്ട് കാത്തിരിക്കില്ല.'), ('V', 'V', 'ഷീബേ, അപ്പോൾ എന്ത് ചെയ്യണം?'), ('A', 'A', 'ബോട്ട് ടൈം മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'വൈകിയാൽ ബുക്ക് മാറ്റാൻ സഹായകരമാകും.')],
 'എഴുതി വാങ്ങൂ\nപ്രശ്നം ഇല്ല', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ വൈകിയാൽ ബോട്ട് കാത്തിരിക്കില്ല. ബോട്ട് ടൈം മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം. വൈകിയാൽ ബുക്ക് മാറ്റാൻ സഹായകരമാകും. നിങ്ങൾ ട്രെയിൻ വഴി വരുന്നോ?',
 cap_en='If the train is late, the boat will not wait. Ask for the boat time in writing on WhatsApp. It helps to change the booking if delayed. Are you coming by train?',
 cap_mg='Train vaikiyaal boat kaathirikkilla. Boat time munnkutti chodiya chesha WhatsApp-il ezuthi vaanganam. Vaikiyaal book maathanu sahayakaramaakum. Ninge train vazhi varunna?')

duo('pld022', 'nri_family', 'A', 'home', 'വയലിൾ പോക്കേണ്ട കുടുംബങ്ങൾ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, വയലിൾ പോകുമ്പോൾ ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'സ്നേഹേ, എങ്ങനെയാണ് ഇവർ കയറുന്നത്?'), ('A', 'A', 'ബോട്ടിൽ കയറാൻ ആവശ്യമായ സഹായം ചോദിക്കണം.'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ ഇത് മെന്ഷൻ ചെയ്യണം.')],
 'സഹായം ചോദിക്കൂ\nയാത്ര എളുപ്പമാകും', topics.CTAS['plan'][0], theme='crm',
 cap_ml='വയലിൾ പോകുമ്പോൾ ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടാണ്. ബോട്ടിൽ കയറാൻ ആവശ്യമായ സഹായം ചോദിക്കണം. ബുക്ക് ചെയ്യുമ്പോൾ ഇത് മെന്ഷൻ ചെയ്യണം. നിങ്ങളുടെ കുടുംബം വയലിൾ പേഴ്സൺ ഉണ്ടോ?',
 cap_en='Boarding a boat is difficult for elderly people. Ask for assistance to board the boat. Mention this when booking. Do you have elderly people in your family?',
 cap_mg='Vayalil pokumbol boat-il keraan buddhimuttaan. Boat-il keraan aavashyakama sahaayam chodiikkanam. Book cheyyumbol ithu mention cheyyanam. Ninge kudumbam vayalil person undo?')

duo('pld025', 'airport_arrival', 'A', 'jetty', 'ഇത് നിന്റെ സുഹൃത്തിന് അയയ്ക്കൂ', [('A', 'wide', 'അജ്മലേ, കൊച്ചി എയർപോർട്ടിൽ നിന്ന് ആലപ്പുഴ 85 കിലോമീറ്റർ അകലെയാണ്.'), ('V', 'V', 'ഫാത്തിമാ, അതുകൊണ്ട് നേരെ ബോട്ടിലേക്ക് പോകാൻ പറ്റില്ലേ?'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യാൻ പറയൂ.'), ('V', 'wide', 'ലഗ്ഗേജ് കൈകാര്യം ചെയ്യാൻ സമയം കിട്ടും.')],
 'സ്റ്റേ പ്ലാൻ ചെയ്യൂ\nയാത്ര സുഖകരമാകും', topics.CTAS['plan'][0], theme='crm',
 cap_ml='കൊച്ചി എയർപോർട്ടിൽ നിന്ന് ആലപ്പുഴ 85 കിലോമീറ്റർ അകലെയാണ്. നേരെ ബോട്ടിലേക്ക് പോകാൻ പറ്റില്ല. യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യാൻ പറയൂ. നിന്റെ സുഹൃത്ത് ആലപ്പുഴ ചേർക്കുന്നുണ്ടോ?',
 cap_en='Alappuzha is 85 km from Cochin Airport. You cannot go directly to the boat. Tell them to plan a night stay before the trip. Is your friend visiting Alappuzha?',
 cap_mg='Kochi airport il ninnu Alleppey 85 km akale. Nerre boat-il pookaan pattilla. Yaathre munnoru raathri stay plan cheyyaan parayoo. Ninte suhruddh Alleppey cherkkunndoo?')

duo('plt026', 'train_arrival', 'A', 'railway', '3 കാര്യം: ട്രെയിൻ വഴി വരുമ്പോൾ', [('A', 'wide', 'ദിനേശേ, 1. ബോട്ട് ടൈം മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'ഷീബേ, 2. ലഗ്ഗേജ് കൈകാര്യം ചെയ്യാൻ സമയം പ്ലാൻ ചെയ്യണം.'), ('A', 'A', '3. ബോട്ട് ടൈം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'ഇത് ചെയ്താൽ യാത്ര സുഖകരമാകും.')],
 'എഴുതി വാങ്ങൂ\nപ്രശ്നം ഇല്ല', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ട്രെയിൻ വഴി വരുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണം. ബോട്ട് ടൈം മുൻകൂട്ടി ചോദിക്കണം. ലഗ്ഗേജ് കൈകാര്യം ചെയ്യാൻ സമയം പ്ലാൻ ചെയ്യണം. ബോട്ട് ടൈം വാട്സാപ്പിൽ എഴുതി വാങ്ങണം. നിങ്ങൾ ട്രെയിൻ വഴി വരുന്നോ?',
 cap_en='When coming by train, note 3 things. Ask for the boat time in advance. Plan time to handle luggage. Get the boat time in writing on WhatsApp. Are you coming by train?',
 cap_mg='Train vazhi varumbol 3 kaaryam shradhikkam. Boat time munnkutti chodiikkanam. Luggage kaikaryam cheyyaan samayam plan cheyyanam. Boat time WhatsApp-il ezuthi vaanganam. Ninge train vazhi varunna?')

