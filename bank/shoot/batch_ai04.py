# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd018', 'content_creator', 'A', 'canal', 'കണ്ടന്റ് ക്രിയേറ്റർമാർ\nഷൂട്ടിംഗ് പെർമിഷൻ\nഅറിഞ്ഞോ?', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ വെച്ച് ഷൂട്ട് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, എല്ലാ ബോട്ടിലും അത് ഒരേ പോലെയാണോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി അനുവാദം ചോദിക്കൂ.'), ('V', 'wide', 'വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കൂ.')],
 'അനുവാദം വാങ്ങി\nതുടങ്ങൂ', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കണ്ടന്റ് ക്രിയേറ്റർമാർ ബോട്ടിൽ ഷൂട്ട് ചെയ്യുമ്പോൾ ഓപ്പറേറ്ററുടെ അനുവാദം തേടണം. ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യാസപ്പെടാം. വാട്ട്സാപ്പിൽ ഇത് കൺഫോം ചെയ്യുക. ഇത്തരം വീഡിയോകൾ ചെയ്യാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Content creators must take operator permission before shooting on board. Rules vary by boat. Always get confirmation on WhatsApp. Send this to a fellow creator friend.',
 cap_mg='കണ്ടന്റ് ക്രിയേറ്റർമാർ ബോട്ടിൽ ഷൂട്ട് ചെയ്യുമ്പോൾ അനുവാദം തേടണം. റൂൾസ് വ്യത്യാസപ്പെടാം. വാട്ട്സാപ്പിൽ കൺഫോം ചെയ്യുക. ഇത് ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.')

