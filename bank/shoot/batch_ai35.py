# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd164', 'save_the_date', 'B', 'ferry', 'സേവ് ദി ഡേറ്റ് ഷൂട്ടിന് എപ്പോൾ പോകണം?', [('A', 'wide', 'ടോണീ, സേവ് ദി ഡേറ്റ് ഷൂട്ടിന് ഏത് സമയമാണ് നല്ലത്?'), ('V', 'V', 'മീരേ, അത് നിങ്ങൾ തിരഞ്ഞെടുക്കുന്ന സ്ഥലത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'ബോട്ടിന്റെ റൂട്ടും സമയവും മാറ്റാൻ പറ്റുമോ?'), ('V', 'wide', 'അതും ഓരോ ബോട്ടിന്റെ നിയമങ്ങൾ അനുസരിച്ച് മാറും.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഞാൻ ഓപ്പറേറ്ററോട് സംസാരിച്ച് വ്യക്തത വരുത്താം.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nകൃത്യമായി മനസ്സിലാക്കുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ടും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കും ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning a save the date shoot, clearly understand the route and timings in advance. Share this with your friends too.',
 cap_mg='Save the date shoot plan cheyyumboal route-um samayavum krithyamayi chodichu manassilakkuka. Ningalude suhruthukalkum ithu ayachu kodukku.')
