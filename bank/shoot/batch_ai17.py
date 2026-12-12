# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd085', 'content_creator', 'A', 'canal', 'ബോட்டில் ഡ്രോൺ പറത്താൻ അനുമതി വേണോ?', [('A', 'wide', 'സുനിലേ, ഇന്ത്യയിലെ ഡ്രോൺ ചട്ടങ്ങൾ കർശനമാണ്.'), ('V', 'V', 'പ്രിയേ, അനുമതി ഇല്ലാതെ പറത്തിയാൽ പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'പറത്തുന്നതിന് മുൻപ് അനുമതികൾ ഉറപ്പാക്കണം.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞു മാത്രം ഡ്രോൺ പറത്തുക.')],
 'ചട്ടങ്ങൾ പാലിക്കുക\nസുരക്ഷിതമായി ഷൂട്ട് ചെയ്യാം', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ഡ്രോൺ ഉപയോഗിക്കുമ്പോൾ ഇന്ത്യയിലെ ഡ്രോൺ ചട്ടങ്ങൾ പാലിക്കേണ്ടതുണ്ട്. അനുമതിയെക്കുറിച്ച് മുൻകൂട്ടി അന്വേഷിക്കുക. സുരക്ഷിതമായി ഷൂട്ട് ചെയ്യൂ.',
 cap_en='Follow Indian drone rules when using a drone. Inquire in advance about permissions. Shoot safely.',
 cap_mg='ഡ്രോൺ ഉപയോഗിക്കുമ്പോൾ ഇന്ത്യയിലെ ഡ്രോൺ ചട്ടങ്ങൾ പാലിക്കേണ്ടതുണ്ട്. അനുമതിയെക്കുറിച്ച് മുൻകൂട്ടി അന്വേഷിക്കുക. സുരക്ഷിതമായി ഷൂട്ട് ചെയ്യൂ.')

duo('shd086', 'family_photos', 'B', 'ferry', 'ഡെക്കിൽ ഷൂട്ട് ചെയ്യുമ്പോൾ സുരക്ഷ?', [('A', 'wide', 'ടോണീ, അപ്പർ ഡെക്കിൽ ഫോട്ടോ എടുകകുമ്പോൾ ശ്രദ്ധ വേണം.'), ('V', 'V', 'മീരേ, കുട്ടികൾ ഒപ്പമുണ്ടെങ്കിൽ കൂടുതൽ കരുതൽ വേണം.'), ('A', 'A', 'ഡെക്കിലെ സുരക്ഷ ഉറപ്പാക്കാൻ ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായിരുന്ന് നല്ല ചിത്രങ്ങൾ പകർത്താം.')],
 'സുരക്ഷയ്ക്ക് മുൻഗണന നൽകുക\nസന്തോഷത്തോടെ ഷൂട്ട് ചെയ്യാം', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ഫാമിലി ഫോട്ടോകൾ എടുക്കുമ്പോൾ ഡെക്കിലെ സുരക്ഷ വളരെ പ്രധാനമാണ്. കുട്ടികളെ പ്രത്യേകം ശ്രദ്ധിക്കുക. സുരക്ഷിതമായി ഷൂട്ട് ചെയ്യൂ.',
 cap_en='Deck safety is very important when taking family photos. Pay special attention to children. Shoot safely.',
 cap_mg='ഫാമിലി ഫോട്ടോകൾ എടുക്കുമ്പോൾ ഡെക്കിലെ സുരക്ഷ വളരെ പ്രധാനമാണ്. കുട്ടികളെ പ്രത്യേകം ശ്രദ്ധിക്കുക. സുരക്ഷിതമായി ഷൂട്ട് ചെയ്യൂ.')
