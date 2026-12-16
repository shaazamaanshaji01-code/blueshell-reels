# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd248', 'long_weekend', 'A', 'ferry', 'ഒക്ടോബർ മുതൽ മാർച്ച് സീസണിൽ അറിയേണ്ടത്', [('A', 'wide', 'ടോണീ, ഈ സീസണിൽ ആലപ്പുഴയിലേക്ക് യാത്ര ചെയ്യാൻ നല്ലതാണോ?'), ('V', 'V', 'മീരേ, വളരെ നല്ല സമയമാണ്, എന്നാൽ നല്ല തിരക്ക് ഉണ്ടാകും.'), ('A', 'A', 'റൂട്ടും ഭക്ഷണ മെനുവും ഒക്കെ എങ്ങനെ അറിയും?'), ('V', 'wide', 'അവ ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ അനുസരിച്ച് മാറും.'), ('V', 'V', 'അതുകൊണ്ട് ബുക്കിംഗിന് മുൻപ് തന്നെ ചോദിച്ചു വ്യക്തമാക്കണം.'), ('A', 'wide', 'ശരി, വിവരങ്ങൾ എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങാം.')],
 'സീസൺ യാത്രയ്ക്ക്\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='ഒക്ടോബർ മുതൽ മാർച്ച് വരെയുള്ള സീസണിൽ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം എന്ന് അറിയൂ. ഈ വിവരം യാത്ര ചെയ്യാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Planning an Alleppey trip during the October to March season? Know what to ask. Send this to your travel buddy.',
 cap_mg='October muthal March varulla season-il Alleppey trip plan cheyyumpol. Send this to your travel buddy.')
