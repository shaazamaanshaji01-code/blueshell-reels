# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckt201', 'night_halt_first_timer', 'B', 'sunset', 'രാത്രിയിൽ ഹൗസ്ബോട്ട് ഓടുമോ?', [('A', 'wide', 'ലിജോ, രാത്രി മുഴുവൻ ഹൗസ്ബോട്ട് വെള്ളത്തിലൂടെ സഞ്ചരിക്കുമോ?'), ('V', 'V', 'രശ്മീ, ഇല്ല, രാത്രിയാകുമ്പോൾ ബോട്ടുകൾ ഏതെങ്കിലും സ്ഥലത്ത് നിർത്തിയിടും.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് എന്ന് അറിയാമോ?'), ('V', 'wide', 'മീൻപിടുത്തക്കാരുടെ വലകൾ ഉള്ളതിനാൽ രാത്രി സർവീസ് ഉണ്ടാകാറില്ല.'), ('V', 'V', 'വൈകുന്നേരത്തോടെ ബോട്ട് ഒരു സ്ഥലത്ത് നങ്കൂരമിടും.'), ('A', 'wide', 'ഈ വിവരം നേരത്തെ അറിഞ്ഞത് വളരെ നന്നായി.')],
 'രാത്രി ബോട്ട് നിർത്തിയിടും\nയാത്ര പ്ലാൻ ചെയ്യുക', topics.CTAS['check'][0], theme='tip',
 cap_ml='രാത്രികാലങ്ങളിൽ ഹൗസ്ബോട്ട് സർവീസ് ഉണ്ടാകാറില്ലെന്ന കാര്യം പലർക്കും അറിയ ላይ. വൈകുന്നേരത്തോടെ ബോട്ടുകൾ നിർത്തിയിടാറുണ്ട്. ഇത് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന വിവരമാണ്, സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Many people don't know that houseboat services do not operate at night. Boats are parked by evening. This is important information to know, send it to friends.",
 cap_mg='Rathrikalangalil houseboat service undaakarillenna karyam palarkkum ariyilla. Vaikuneerathode boatukal nirtheetaarundu. Idhu arinjirikkenda pradhanappetta vivaramanu, suhruthukarkku ayachu kodukkoo.')

