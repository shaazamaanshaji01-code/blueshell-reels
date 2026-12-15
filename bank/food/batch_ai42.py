# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt200', 'seafood_lover', 'A', 'houseboat', '3 കാര്യം: ഫുഡ് ചോദിക്കാൻ ഇത് അറിയണം', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിലെ ഭക്ഷണത്തെക്കുറിച്ച് പ്രധാനമായും എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, ഒന്ന്: ഏതെല്ലാം നേരം ഭക്ഷണം ഉൾപ്പെടുത്തിയിട്ടുണ്ട് എന്ന് നോക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്: വെജ് ആണോ നോൺ വെജ് ആണോ എന്ന് വ്യക്തമാക്കുക.'), ('V', 'V', 'മൂന്ന്: പ്രത്യേക ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ അതും മുൻകൂട്ടി പറയുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഇനി ഞാൻ മറക്കില്ല.')],
 '3 കാര്യങ്ങൾ\nഓർക്കുക സുഹൃത്തേ', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് ഭക്ഷണത്തെക്കുറിച്ച് അറിയേണ്ട 3 കാര്യങ്ങൾ. ഇത് നിങ്ങളുടെ യാത്രയ്ക്ക് കൂട്ടുകാരായ ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en='3 essential things to ask about houseboat food. Send this reel to your travel partner.',
 cap_mg='Houseboat food-ne patti ariyanulla 3 karyangal. Ithu nante travel partner-ku ayachu kodukku.')

