# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd128', 'first_timer_route', 'B', 'houseboat', 'Raathri boat evide nirthum?', [('A', 'wide', 'ബൈജൂ, രാത്രി ബോട്ട് എവിടെ നിർത്തിയിടും?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എല്ലാവർക്കും ഉള്ള സംശയമാണ്.'), ('A', 'A', 'സ്ഥലം ഓരോ ദിവസവും മാറാം.'), ('V', 'wide', 'നൈറ്റ് സ്റ്റോപ്പ് എവിടെയെന്ന് ചോദിക്കുക.')],
 'രാത്രി പാർക്കിംഗ്\nസ്ഥലം ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='രാത്രി ബോട്ട് എവിടെയാണ് നിർത്തുന്നത്? ഇത് ഓരോ ദിവസവും മാറാം. യാത്രയ്ക്ക് മുൻപ് രാത്രിയിലെ സ്റ്റോപ്പ് എവിടെയെന്ന് ചോദിക്കുക.',
 cap_en='Where does the boat park at night? This can change daily. Always ask about the night halt location.',
 cap_mg='Rathri boat evideyannu nirthunnathu? Ithu oru divasavum maaram. Yathraykku munpu rathriyile stop evideyannu chodikkuka.')
