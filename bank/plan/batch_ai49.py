# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld245', 'multi_day_kerala', 'A', 'houseboat', 'ഒരു ദിവസം മാത്രാമെന്ന് ആലപ്പുഴ പ്ലാൻ', [('A', 'wide', 'ബൈജൂ, ഒരു ദിവസം മാത്രം സമയം ഉള്ളൂ എങ്കിൽ ആലപ്പുഴ എങ്ങനെ പ്ലാൻ ചെയ്യണം?'), ('V', 'V', 'ലക്ഷ്മീ, ഒരു ദിവസം കൊണ്ട് കായൽക്കാഴ്ചകൾ കാണാൻ ഡേ ക്രൂസ് തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'ഡേ ക്രൂസ് സമയവും റൂട്ടും എങ്ങനെ അറിയാൻ കഴിയും?'), ('V', 'wide', 'അവ ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് മാറും.'), ('V', 'V', 'അതുകൊണ്ട് ബോട്ട് ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ ഒരു ദിവസത്തെ യാത്രയ്ക്കായി ഡേ ക്രൂസ് വിവരങ്ങൾ ചോദിക്കാം.')],
 'ഒരു ദിവസം കൊണ്ട്\nആലപ്പുഴ കണ്ടുതീർക്കാം', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ഒരു ദിവസം മാത്രം സമയം ഉണ്ടെങ്കിൽ ആലപ്പുഴ എങ്ങനെ പ്ലാൻ ചെയ്യാം? ഡേ ക്രൂസ് തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='How to plan Alappuzha if you have only one day? Things to keep in mind when choosing a day cruise.',
 cap_mg='Oru divasam mathram undenkil Alleppey engane plan cheyyanam? Day cruise theredukkumbol sradhikkendathu.')

duo('pld247', 'nri_family', 'B', 'home', 'പെട്ടെന്ന് ഒരു ബോട്ട് യാത്ര?', [('A', 'wide', 'അരുണേ, പെട്ടെന്ന് ഒരു ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം തന്നെ കുട്ടികൾക്കും മുതിർന്നവർക്കും ആവശ്യമായ ലൈഫ് ജാക്കറ്റുകൾ ഉറപ്പാക്കുക.'), ('A', 'A', 'മറ്റു കാര്യങ്ങൾ എങ്ങനെ ചോദിച്ചറിയാം?'), ('V', 'wide', 'ബെഡ്റൂം വിവരങ്ങളും എസി സമയവും ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'V', 'അതുറപ്പാക്കാൻ വാട്സാപ്പിൽ ചോദಿಸಿ രേഖയായി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഈ കൂട്ടുകാരൻ അടുത്ത ആഴ്ച വരുന്നുണ്ട്, അവന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'ഈ സുഹൃത്തിനെ ഓർമ്മപ്പെടുത്തൂ\nഇത് അവനുവേണ്ടിയാണ്', topics.CTAS['plan'][0], theme='new',
 cap_ml='പെട്ടെന്ന് ഒരു ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഈ വീഡിയോ പുതിയതായി യാത്ര പോകുന്ന ആ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to watch out for when planning a quick boat trip? Send this video to your friend who is travelling soon.',
 cap_mg='Pettennu oru boat yatra plan cheyyanam? ee video puthiyayi yatra pokunna aa koottukaran anachukodukku.')

