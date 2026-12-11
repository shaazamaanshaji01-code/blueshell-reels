# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd050', 'content_creator', 'B', 'ferry', 'ബോട്ട് ഷൂട്ട് അനുമതി ചോദിച്ചോ?', [('A', 'wide', 'ടോണീ, ബോട്ടിനുള്ളിൽ ഷൂട്ട് ചെയ്യാൻ അനുമതിയുണ്ടോ?'), ('V', 'V', 'മീരേ, ഇത് എല്ലാവർക്കും അനുവദിക്കാറുണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ഷൂട്ട് അനുമതിയെക്കുറിച്ച് ഓപ്പറേറ്ററോട് ചോദിക്കൂ.')],
 'ഷൂട്ട് അനുമതി\nമുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കുക.', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ബോട്ടിനുള്ളിൽ ഷൂട്ട് ചെയ്യുന്നതിന് അനുമതിയുണ്ടോ എന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുക. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always ask the operator if shooting is allowed inside the boat and get it in writing. Send this reel to a friend.',
 cap_mg='Boat-il shoot cheyyunathinu permission undo ennu operatorod chodikkuka. WhatsApp-il എഴുതി vanganam. Send this reel to your friend.')

