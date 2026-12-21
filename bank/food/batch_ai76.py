# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd359', 'first_kerala_meal', 'A', 'houseboat', 'ഹൗസ്ബോട്ടിൽ ഏതൊക്കെ\nനേരത്തെ ഭക്ഷണം കിട്ടും?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ ഏതൊക്കെ നേരത്തെ ഭക്ഷണമാണ് ഉൾപ്പെടുന്നത്?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ ബോട്ടിനും ഓരോ രീതിയാണ്, അത് ബുക്കിംഗിന് മുൻപ് ചോദിക്കണം.'), ('A', 'A', 'സാധാരണയായി മൂന്ന് നേരത്തെ ഭക്ഷണവും ഉണ്ടാവില്ലേ?'), ('V', 'wide', 'മിക്കവാറും കാണും, പക്ഷെ ചെക്ക് ഇൻ സമയം അനുസരിച്ച് മാറ്റം വരാം.'), ('V', 'V', 'വൈകുന്നേരത്തെ ചായയും പലഹാരവും ഉണ്ടോ എന്നും ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'എങ്കിൽ ഓരോ നേരത്തെ മെനുവും ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'ഭക്ഷണ സമയം\nനേരത്തെ ചോദിക്കുക', topics.CTAS['food'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിൽ ഏതൊക്കെ നേരത്തെ ഭക്ഷണം ലഭിക്കും? നിങ്ങളുടെ ട്രിപ്പിൽ ഉൾപ്പെടുന്ന ഭക്ഷണത്തെക്കുറിച്ച് ചോദിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Wondering about the meal plan on a houseboat? Check which meals are included before you book your trip.',
 cap_mg='Houseboat-il ethoookke food kittum? Breakfast, lunch, dinner list nerathe chodikkuka.')
