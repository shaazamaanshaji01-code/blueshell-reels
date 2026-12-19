# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd309', 'first_kerala_meal', 'B', 'jetty', 'ഹൗസ്ബോട്ടിലെ കേരള ഊണ് എന്തൊക്കെയാണ്?', [('A', 'wide', 'അജ്മലേ, കേരള ഊണ് കഴിക്കാൻ വലിയ ആഗ്രഹമുണ്ട്, എന്തൊക്കെ കിട്ടും?'), ('V', 'V', 'ഫാത്തിമാ, ചോറ്, കറികൾ, മീൻ കറി എന്നിവ സാധാരണയായി ഉണ്ടാകും.'), ('A', 'A', 'ഇത് എല്ലാ ബോട്ടിലും ഒരേ പോലെയാണോ?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ട് അനുസരിച്ച് മെനു മാറും.'), ('V', 'V', 'ഏതൊക്കെ മീൽസ് ഉൾപ്പെടുത്തിയിട്ടുണ്ടെന്ന് ചോദിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് വരും യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചു നോക്കാം.')],
 'കേരള ഊണ്\nവിവരങ്ങൾ ചോദിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ആദ്യമായി കേരള ഊണ് കഴിക്കാൻ പോകുന്നവർ ഹൗസ്ബോട്ടിൽ എന്തൊക്കെയാണ് ചോദിക്കേണ്ടത്? അറിയാൻ ഇത് കാണൂ.',
 cap_en='Curious about the traditional Kerala meals served on houseboats? Here is a simple guide to asking the right questions.',
 cap_mg='Kerala meals houseboat-il egane aayirikkum? Trip-nu munpu ariyendathokke ithilundu.')
