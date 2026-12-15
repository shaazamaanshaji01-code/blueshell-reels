# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd220', 'nri_couple', 'B', 'homestay', 'കേക്ക് സർപ്രൈസ് ആരാണ് ഒരുക്കുന്നത്?', [('A', 'wide', 'ജോമോനേ, ഹണിമൂൺ യാത്രയിൽ കേക്ക് സർപ്രൈസ് ബോട്ടുമായി തരുമോ?'), ('V', 'V', 'ടീനേ, ചില ബോട്ട് ഉടമകൾ അത് ഒരുക്കി നൽകാറുണ്ട്.'), ('A', 'A', 'എല്ലാ സ്ഥലത്തും ഇത് കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, ഇത് ഓരോരുത്തരുടെയും സർവീസിനെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('V', 'V', 'ബുക്ക് ചെയ്യും മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തമാക്കണം.'), ('A', 'wide', 'ശരി, ഞാൻ ഇക്കാര്യം മെസ്സേജ് ചെയ്ത് ചോദിക്കാം.')],
 'ചോദിച്ചു വ്യക്തമാക്കുക\nഎല്ലാ ബോട്ടിലും കിട്ടില്ല', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ കേക്ക് സർപ്രൈസ് എല്ലാ ബോട്ടിലും കിട്ടണമെന്നില്ല. ബുക്ക് ചെയ്യും മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.',
 cap_en='Cake arrangements vary by operator. Always ask in advance on WhatsApp. Share this tip with others.',
 cap_mg='Cake surprise ella boatilum kittumenna urappilla. Munpu thanne chodichu manassilaakkuka.')
