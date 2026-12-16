# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd235', 'budget_couple', 'A', 'jetty', 'മുറി ഫോട്ടോ പോലെ തന്നെയാണോ? ഇതറിയാമോ', [('A', 'wide', 'അജ്മലേ, ഇൻസ്റ്റഗ്രാമിൽ കണ്ട ഫോട്ടോ പോലെ മുറി കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടോട് ചോദിക്കൂ. ഫോട്ടോയിലെ മുറിയേ അത്യാണോ എന്ന്.'), ('A', 'A', 'വേറെ മുറികളും ഉണ്ടാകില്ലേ? അതിനാൽ സംശയം.'), ('V', 'wide', 'എല്ലാ ബോട്ടിലും മുറികൾ ഒന്നിച്ച് ഉറപ്പിച്ച് കിട്ടില്ല.'), ('V', 'V', 'ഏത് മുറിയെന്ന്, എവിടെയാണെന്ന് വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങൂ.'), ('A', 'wide', 'സത്യം, ഫോട്ടോ മാത്രം കണ്ട് ബുക്ക് ചെയ്താൽ തെറ്റ് വരാം. ഇത് ചെയ്യണം.')],
 'ഫോട്ടോ മാത്രം മതിയാകില്ല\nലിഖിതം വേണം', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടിൽ ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോ മാത്രം കണ്ട് നിലനിൽക്കരുത്. ഏത് മുറിയെന്ന് ലിഖിതമാക്കി വാങ്ങുക. നിങ്ങൾക്ക് വേണ്ട വിവരം ലഭിക്കും.',
 cap_en="Don't rely just on photos when booking a houseboat. Get the specific room details in writing. This ensures you get what you expect.",
 cap_mg='Booth book cheyyumbol photo matram kanundu nililakuru. Room details written cheyyun. Expectation match aakum.')
