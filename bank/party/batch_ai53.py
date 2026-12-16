# party: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd234', 'reunion', 'B', 'ferry', 'ഒത്തുകൂടൽ യാത്ര, ആളുകൾ എത്ര?', [('A', 'wide', 'ടോണീ, ഒത്തുകൂടൽ യാത്ര, ആളുകൾ എത്രയാകാം?'), ('V', 'V', 'മീരേ, ഓപ്പറേറ്റർക്ക് ചോദിക്കൂ, എത്ര പേർക്ക് ഇടമുണ്ട്.'), ('A', 'A', 'അത് ഓരോ ബോട്ടിലും മാറുമോ?'), ('V', 'wide', 'അതെ, ബോട്ടിനാൽ മാറും. എഴുത്തായി ചോദിക്കൂ.'), ('V', 'V', 'വാട്സാപ്പിൽ ചോദിച്ചു, എഴുത്തായി ഇടാൻ പറയൂ.'), ('A', 'wide', 'ഇത് ഞാൻ ചെയ്തോളെ.')],
 'ആളുകൾ എഴുത്ത്.\nപ്ലാൻ സഫ്.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഒത്തുകൂടൽ യാത്ര. ആളുകൾ എത്രയാകാം? നിങ്ങളുടെ കൂട്ടം എത്ര?',
 cap_en='Reunion trip. How many people can fit? How many in your group?',
 cap_mg='Reunion trip. Aalukal ethraayakam? Ningingude group ethra?')
