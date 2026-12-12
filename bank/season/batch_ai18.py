# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd080', 'winter_visitor', 'A', 'balcony', 'സീസൺ സമയത്ത് തിരക്ക് അറിയാമോ', [('A', 'wide', 'വിവേക്, സീസൺ സമയത്ത് നല്ല തിരക്കാകും.'), ('V', 'V', 'അമ്മൂ, സമയം മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങുക.')],
 'വിവരങ്ങൾ ചോദിച്ചു\nമനസ്സിലാക്കുക', topics.CTAS['season'][1], theme='faq',
 cap_ml='തിരക്കുള്ള സീസണിൽ യാത്ര ചെയ്യുമ്പോൾ സമയവും റൂട്ടും മാറാം. അതിനാൽ മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കുക. തിരക്കുള്ള സീസണിൽ യാത്ര ചെയ്യാറുണ്ടോ?',
 cap_en='Timings and routes can change during busy seasons. Always check in advance. Do you travel during peak seasons?',
 cap_mg='Thirakkulla seasonil yathra cheyumbol samayum rootum maram. Athinal munkootti chodichu manassilakkuka. Thirakkulla seasonil yathra cheyaarundo?')
