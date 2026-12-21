# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd335', 'kids_small', 'A', 'houseboat', 'കുട്ടികളുടെ ലൈഫ്ജാക്കെന്റ്? ഏത് സൈസ്?', [('A', 'wide', 'ബൈജൂ, മൂന്ന് വയസ്സ് കഴിഞ്ഞ കുട്ടിയുടെ ലൈഫ്ജാക്കെന്റ് ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും അതല്ല, ചോദിച്ചു വെറിയൽ ആയി കിട്ടണം.'), ('A', 'A', 'എങ്ങനെ ചോദിക്കണം?'), ('V', 'wide', 'കുട്ടികളുടെ ലൈഫ്ജാക്കെന്റ് സൈസുകൾ ഉണ്ടോ എന്ന് വാട്ട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'V', 'കുട്ടികൾ എഡ്ജ്കളുടെ അടുത്തും ടോപ്പ് ഡെക്കിലും നിൽക്കുമ്പോൾ പലപ്പോഴും ഒരുമിച്ച് ഇരിക്കണം.'), ('A', 'A', 'അതെ, ഫോട്ടോയ്ക്ക് മുൻപ് സേഫറ്റി ആദ്യം.'), ('A', 'wide', 'ഈ ടിപ്പ് എന്റെ സഹോദരത്തിന് അയക്കണം.')],
 'ലൈഫ്ജാക്കെന്റ് ഉണ്ടെന്ന്\nപറഞ്ഞിട്ട് മതിയാകില്ല', topics.CTAS['family'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ കുട്ടികളുടെ ലൈഫ്ജാക്കെന്റ് സൈസ് ഉണ്ടോ എന്ന് ഒരുമിച്ച് ചോദിക്കണം. എഡ്ജ്കളുടെ അടുത്തും ടോപ്പ് ഡെക്കിലും കുട്ടികൾക്ക് നിരീക്ഷണം ആവശ്യമാണ്. എന്റെ കുടുംബത്തിന്റെ യാത്രയിൽ ലൈഫ്ജാക്കെന്റ് ഉണ്ടായിരുന്നോ?',
 cap_en='Always ask for child-sized life jackets in writing before a houseboat trip. Kids need supervision near edges and on the upper deck. Did your family have the right sizes?',
 cap_mg='Houseboat-ku pokumbol kuttikalude life jacket size undo onnum cheethikkanam. Edge-kalude aduthu top deck-il kuttikal-kku nireekshanam aavashyamanu. Ninte kitchen-de trip-ilu life jacket undayirunno?')
