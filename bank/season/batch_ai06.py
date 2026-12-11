# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd025', 'festival_seeker', 'B', 'jetty', 'ആഗസ്റ്റിലെ നെഹ്റു ട്രോഫി തീയതി.', [('A', 'wide', 'അജ്മലേ, രണ്ടാം ശനിയാഴ്ചയാണ് പതിവ്.'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാ വർഷവും അങ്ങനെയാണോ?'), ('A', 'A', 'ചിലപ്പോൾ തീയതി മാറാറുണ്ട്.'), ('V', 'wide', 'മുൻകൂട്ടി അറിഞ്ഞിരിക്കുക.')],
 'തീയതി പരിശോധിക്കുക\nകൃത്യമായി അറിയുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='നെഹ്റു ട്രോഫി സാധാരണയായി ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ്. എങ്കിലും തീയതി മാറ്റങ്ങൾ വരാം. സീസൺ വിവരങ്ങൾ അറിയൂ.',
 cap_en='Nehru Trophy is usually second Saturday of August. Dates can vary. Comment SEASON for info.',
 cap_mg='Nehru Trophy randam shaniyazhcha aanu. Pakshe theeyathi maaram. Comment SEASON for more.')

duo('snd026', 'summer_holiday', 'B', 'houseboat', 'ചുണ്ടൻ വള്ളത്തിന്റെ നീളം അറിയാമോ?', [('A', 'wide', 'ബൈജൂ, വളരെ നീളമുള്ള വള്ളങ്ങളാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എത്ര അടി വരും?'), ('A', 'A', 'നൂറു അടിക്ക് മുകളിലാണ്.'), ('V', 'wide', 'അത് വള്ളംകളിയുടെ പ്രത്യേകതയാണ്.')],
 'വള്ളംകളി കാണുക\nആവേശം അനുഭവിക്കുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='ചുണ്ടൻ വള്ളങ്ങൾക്ക് നൂറു അടിയിലേറെ നീളമുണ്ട്. വള്ളംകളി കാണാൻ പോകുമ്പോൾ ഇത് ഓർക്കുക. സീസൺ വിവരങ്ങൾ അറിയൂ.',
 cap_en='Snake boats are over 100 feet long. Remember this when visiting for boat races. Comment SEASON for info.',
 cap_mg='Chundan vallangalukku 100 adiyilere neelamundu. Comment SEASON for more info.')
