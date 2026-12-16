# group: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd294', 'big_gang', 'B', 'balcony', 'വലിയ ഗ്രൂപ്പിന്\nഎത്ര റൂം വേണം?', [('A', 'wide', 'വിവേക്, മുപ്പത് പേരുള്ള ഗ്രൂപ്പിന് നൈറ്റ് സ്റ്റേ ചെയ്യാൻ എത്ര റൂമുള്ള ബോട്ട് വേണം?'), ('V', 'V', 'അമ്മൂ, ഒരു റൂമിൽ എത്ര പേർക്ക് താമസിക്കാം എന്നത് ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടും.'), ('A', 'A', 'അപ്പോൾ എക്സ്ട്രാ ബെഡ് കിട്ടുമോ എന്ന് ചോദിക്കണമല്ലേ?'), ('V', 'wide', 'അതെ, ഓരോ റൂമിലും എത്ര പേർക്ക് കഴിയാം എന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിക്കണം.'), ('V', 'V', 'ചിലപ്പോൾ വലിയ ഗ്രൂപ്പിന് രണ്ട് ബോട്ടുകൾ വേണ്ടി വന്നേക്കാം.'), ('A', 'wide', 'ശരിയാണ്, റൂമുകളുടെ എണ്ണം നോക്കി തന്നെ ബുക്ക് ചെയ്യാം.')],
 'റൂം കപ്പാസിറ്റി\nനേരത്തെ ചോദിക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് നൈറ്റ് സ്റ്റേ പ്ലാൻ ചെയ്യുമ്പോൾ ഗ്രൂപ്പിന് എത്ര റൂം വേണം? ഓരോ ബോട്ടിന്റെയും റൂം കപ്പാസിറ്റി ചോദിച്ചറിയുക. കൂടുതൽ അറിയാൻ ഗ്രൂപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How many rooms do you need for a group stay in an Alleppey houseboat? Check the room capacity of each boat. Comment GROUP to know more.',
 cap_mg='Alleppey houseboat night stay plan cheyyumpol group-inu ethra room venam? Comment GROUP to know more.')
