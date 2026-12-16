# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd239', 'avoid_surprises', 'B', 'jetty', 'രാത്രിയിൽ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമോ?', [('A', 'wide', 'അജ്മലേ, രാത്രിയിൽ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഇല്ല, വൈകുന്നേരത്തോടെ ബോട്ട് കരയ്ക്കടുക്കും.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ക്രൂയിസ് സമയം?'), ('V', 'wide', 'പകൽ സമയത്താണ് പ്രധാനമായും ക്രൂയിസ് ഉണ്ടാകുന്നത്.'), ('V', 'V', 'രാത്രി മീൻപിടുത്തക്കാർ വലയിടുന്നതിനാൽ ബോട്ട് അനങ്ങില്ല.'), ('A', 'wide', 'ഇത് മുൻകൂട്ടി ചോദിക്കുന്നത് നന്നായി.')],
 'രാത്രി ബോട്ട് ഒടുമോ?\nസത്യം അറിഞ്ഞു യാത്ര ചെയ്യൂ.', topics.CTAS['check'][0], theme='crm',
 cap_ml='രാത്രിയിൽ ഹൗസ്ബോട്ട് ഓടുമോ? പലർക്കും അറിയാത്ത യാഥാർത്ഥ്യം എന്താണെന്ന് നോക്കൂ.',
 cap_en='Does the houseboat cruise at night? Find out how it actually works.',
 cap_mg='Rathriyil houseboat odumo? Palarkkum ariyatha yatharthyam.')
