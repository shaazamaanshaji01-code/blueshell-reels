# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt143', 'long_weekend', 'A', 'sunset', 'ഒക്ടോബർ മാർച്ച് വേഴ്സസ് ഏപ്രിൽ മെയ്', [('A', 'wide', 'ലിജോ, ഏത് സമയത്താണ് യാത്ര ചെയ്യാൻ നല്ലത്?'), ('V', 'V', 'രശ്മീ, ഓരോ മാസവും അനുഭവങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'നിങ്ങളുടെ സൗകര്യാർത്ഥം സമയം തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ നേരത്തെ ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'സൗകര്യം നോക്കുക\nയാത്ര ആസ്വദിക്കുക', topics.CTAS['season'][0], theme='tip',
 cap_ml='ഏത് മാസമാണ് യാത്ര ചെയ്യാൻ നല്ലത് എന്ന് ചിന്തിക്കാറുണ്ടോ? നിങ്ങളുടെ സൗകര്യം പോലെ സമയം തിരഞ്ഞെടുക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് പങ്കുവെക്കൂ.',
 cap_en='Confused about which month is best to visit? Choose the time that fits your schedule best. Share this tip with your friends.',
 cap_mg='Ethu samayamanu yatra cheyyan nallathu ennu nokkuka. Ningalude saukaryam pole plan cheyyuka. Share this with your travel group.')
