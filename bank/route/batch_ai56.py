# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd231', 'first_timer_route', 'A', 'veranda', 'രാത്രി ഹൗസ്\u200cബോട്ട് എവിടെ നിർത്തും?', [('A', 'wide', 'ബാലാ, രാത്രി മുഴുവൻ ഹൗസ്\u200cബോട്ട് കായലിലൂടെ ഓടിക്കൊണ്ടിരിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, ഇല്ല, സർക്കാർ നിയമപ്രകാരം വൈകുന്നേരം നിശ്ചിത സമയത്ത് ബോട്ട് ഒരിടത്ത് നിർത്തണം.'), ('A', 'A', 'അതെന്താ രാത്രി ഓടിക്കാൻ പാടില്ലേ?'), ('V', 'wide', 'മീൻപിടുത്തക്കാരുടെ വലകളിൽ തടയാതിരിക്കാനാണ് രാത്രി ബോട്ട് നിർത്തുന്നത്.'), ('V', 'V', 'ബോട്ട് എവിടെയാണ് രാത്രി നിർത്തുന്നത് എന്ന് ബുക്ക് ചെയ്യുമ്പോൾ ചോദിക്കണം.'), ('A', 'wide', 'ശരി, എന്നാലേ രാത്രിയിലെ കാഴ്ചകളും സൗകര്യങ്ങളും മനസ്സിലാക്കാൻ പറ്റൂ.')],
 'പാർക്കിംഗ് സ്ഥലം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്\u200cബോട്ട് രാത്രിയിൽ എവിടെയാണ് നിർത്തുക എന്ന് അറിയാമോ? സുരക്ഷാ നിയമങ്ങൾ പാലിച്ചാണ് പാർക്കിംഗ് നിശ്ചയിക്കുന്നത്. കൂടുതൽ അറിയാൻ മെസ്സേജ് അയക്കൂ.',
 cap_en='Wondering where houseboats park at night? For safety and local fishing rules, they dock at fixed spots. Message us for details.',
 cap_mg='Houseboat rathri evideya nirthuka ennu nishchayamundo? Fishing rules anusarichu boat nirthum. Kooduthal ariyan message cheyyoo.')
