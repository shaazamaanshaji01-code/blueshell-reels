# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sht133', 'content_creator', 'A', 'canal', '3 കാര്യം: ഡ്രോൺ പറത്താമോ?', [('A', 'wide', 'സുനിലേ, ഇന്ത്യയിലെ ഡ്രോൺ ചട്ടങ്ങൾ കർശനമാണ്.'), ('V', 'V', 'പ്രിയേ, പറത്തുന്നതിന് മുൻപ് അനുമതി തേടുക.'), ('A', 'A', 'സുരക്ഷ മുൻനിർത്തി ചട്ടങ്ങൾ പാലിക്കുക.'), ('V', 'wide', 'ആദ്യം തന്നെ പെർമിഷൻ വാങ്ങി വെക്കുക.')],
 'ഡ്രോൺ പറത്താൻ\nഅനുമതി വേണം', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ഡ്രോൺ പറത്താൻ അനുമതി ആവശ്യമുണ്ടോ? ഇന്ത്യയിലെ ഡ്രോൺ ചട്ടങ്ങൾ കൃത്യമായി പാലിച്ച് മാത്രം പറത്തുക. ഷൂട്ടിന് മുൻപ് അനുമതി വാങ്ങിയിട്ടുണ്ടെന്ന് ഉറപ്പുവരുത്തുക.',
 cap_en="Do you need permission to fly a drone? Always check India's drone rules before flying. Get proper clearance in advance to avoid any issues.",
 cap_mg='Drone parattaamo ennariyamo? India-yude drone rules check cheythittu mathram parathuka. Munpulla anuvadangal vanguka.')
