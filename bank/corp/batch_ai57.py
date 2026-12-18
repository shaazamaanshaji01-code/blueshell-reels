# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd244', 'award_trip', 'B', 'balcony', 'അവാർഡ് വിന്നേഴ്സിനുള്ള യാത്രയാണോ?\nഭക്ഷണം നേരത്തെ പറയണം', [('A', 'wide', 'വിവേക്, അവാർഡ് കിട്ടിയവർക്ക് നൽകുന്ന ട്രിപ്പിൽ ഇഷ്ടമുള്ള ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'അമ്മൂ, മെനു നേരത്തെ സംസാരിക്കണം, വെജിറ്റേറിയൻ ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ അത് പ്രത്യേകം പറയണം.'), ('A', 'A', 'അതൊക്കെ അന്നേരം പറഞ്ഞാൽ പോരേ?'), ('V', 'wide', 'പോരാ, യാത്ര തുടങ്ങുന്നതിന് മുൻപേ സാധനങ്ങൾ കരുതേണ്ടതുണ്ട്.'), ('V', 'V', 'എന്തെങ്കിലും പ്രത്യേക വിഭവങ്ങൾ വേണമെങ്കിൽ അതും വാട്സ്ആപ്പിൽ എഴുതി നൽകണം.'), ('A', 'wide', 'എങ്കിൽ എല്ലാവരോടും ചോദിച്ചിട്ട് ലിസ്റ്റ് നൽകാം.')],
 'മെനു വിവരങ്ങൾ\nനേരത്തെ നൽകൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് വിന്നേഴ്സിനായി സംഘടിപ്പിക്കുന്ന യാത്രകളിൽ ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ പ്രത്യേക ശ്രദ്ധ വേണം. വെജിറ്റേറിയൻ ആവശ്യങ്ങളും പ്രത്യേക വിഭവങ്ങളും നേരത്തെ അറിയിക്കുക. കൂടുതൽ അറിയാൻ കോർപ്പറേറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Organizing an award trip for employees? Make sure to finalize the menu, including vegetarian options, well in advance. Comment CORPORATE to know more.',
 cap_mg='Award winnersinu vendiyulla yathrayil food menu nerathe parayanam. Veg items undengil athum nalkanam. Kooduthal ariyan CORPORATE ennu comment cheyyu.')
