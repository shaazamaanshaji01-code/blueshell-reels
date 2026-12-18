# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd367', 'newly_married', 'B', 'veranda', 'സ്വകാര്യത വേണോ? ഇത് അയക്കൂ', [('A', 'wide', 'ബാലാ, ഞാൻ ഒരു സഹോദരനെ കൊണ്ട് വരുന്നുണ്ട്. അവൻ സ്വകാര്യത വേണം.'), ('V', 'V', "ശാന്തേ, അവൻ വാട്സ്ആപ്പിൽ 'സ്വകാര്യ ബോട്ട്' എന്ന് ചോദിക്കണം. എഴുതി ഉത്തരം എടുക്കണം."), ('A', 'A', 'എന്തുകൊണ്ട് അത് പ്രധാനമാണ്? എന്താണ് അപകടം?'), ('V', 'wide', 'വായ്മിച്ച് പറഞ്ഞത് പിന്നീട് വിസ്മരിക്കപ്പെടാം. എഴുതിയത് സേവ് ചെയ്യാം. ഇത് സഹായിക്കും.'), ('V', 'V', 'ഇത് അവൻ്റെ യാത്രയെ സൗകര്യപ്രദമാക്കും. ഇത് ചെയ്താൽ മതി. ഇത് ഉപയോഗിക്കൂ.'), ('A', 'wide', 'വെടിച്ച് അയക്കും. നന്ദി.')],
 'സഹോദരനേ\nഇത് അയക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ സ്വകാര്യത വേണോ? എഴുതി ഉറപ്പാക്കുന്നത് പ്രധാനമാണ്. ഇത് സഹോദരനേയ്ക്കു അയക്കൂ. നിങ്ങൾക്കു സ്വകാര്യത വേണോ?',
 cap_en='Need privacy on a honeymoon boat? Written confirmation is key. Send this to your brother. Do you need privacy?',
 cap_mg='Honeymoon boat-il privacy venna? Ezhuthiy urappakkathu pradhanaam. Itho sahodaraneeyku ayakku. Ninnkku privacy venna?')
