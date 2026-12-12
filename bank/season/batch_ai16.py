# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd075', 'festival_seeker', 'A', 'canal', 'വള്ളംകളി കാണാൻ പോകാറുണ്ടോ?', [('A', 'wide', 'സുനിലേ, ഓഗസ്റ്റ് മാസത്തിലെ നെഹ്റു ട്രോഫി തീയതി മാറാം.'), ('V', 'V', 'പ്രിയേ, തീയതി മാറ്റങ്ങൾ എങ്ങനെ അറിയാൻ പറ്റും?'), ('A', 'A', 'ഔദ്യോഗിക അറിയിപ്പുകൾ നോക്കുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം ഉറപ്പാക്കുക.')],
 'തീയതി മാറാറുണ്ട്\nശ്രദ്ധിക്കുക', topics.CTAS['season'][1], theme='new',
 cap_ml='വള്ളംകളി ദിവസങ്ങളിൽ തീയതി മാറാൻ സാധ്യതയുണ്ട്. അതിനാൽ ഔദ്യോഗിക സൈറ്റ് വഴി വിവരം നോക്കുക. വള്ളംകളി കാണാൻ പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Boat race dates can change some years. Always check official announcements. Send this to your boat race buddy.',
 cap_mg='Vallamkali divasangalil theeyathi maran sadhyathayundu. Athinal ഔദ്യോഗിക site vazhi vivaram nokkuka. Send to your buddy.')
