# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd279', 'budget_couple', 'A', 'home', 'ഹണിമൂൺ ബോട്ടിൽ വേറെ ആളുകളോ? ഇത് അറിയൂ\nവേറെ ആളുകൾ\nഇഷ്ടമല്ല', [('A', 'wide', 'അരുണേ, ഞങ്ങൾ ബജറ്റ് നിറഞ്ഞത്. ഷെയറിങ് ബോട്ട് വേണോ?'), ('V', 'V', 'സ്നേഹേ, ഷെയറിങ് ബോട്ടിൽ വേറെ ആളുകൾ ഉണ്ടാകാം. നിങ്ങൾക്ക് മാത്രമല്ല.'), ('A', 'A', 'എന്ന്പോയി? ഞങ്ങൾ സ്വകാര്യത വേണം.'), ('V', 'wide', "അന്ന് 'പ്രൈവറ് ബോട്ട്' എന്ന് ചോദിക്കണം. 'ഷെയറിങ്' അല്ല എന്ന് വ്യക്തമാക്കുക. അല്ലാതെ വേറൊരാൾ കൂടെ വരാം."), ('V', 'V', 'ബജറ്റ് കൂടുതലാകാം, പക്ഷേ സ്വകാര്യത കിട്ടും. അത് ഹണിമൂണിന് പ്രധാനമാണ്.'), ('A', 'wide', 'തീർച്ചയായും. അത് എന്റെ വാട്സാപ്പിൽ ചോദിക്കാം.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nഇത് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml="ബജറ്റ് കൂടുതലാകാം, പക്ഷേ സ്വകാര്യത കിട്ടുമെന്ന് ഉറപ്പാക്കാൻ 'പ്രൈവറ് ബോട്ട്' എന്ന് ചോദിക്കണം. ഷെയറിങ് ബോട്ടിൽ വേറെ ആളുകൾ ഉണ്ടാകാം. നിങ്ങളുടെ സ്വകാര്യത വേണോ?",
 cap_en="Budget may increase, but ensure privacy by asking for a 'private boat'. Shared boats may have other people. Do you want privacy?",
 cap_mg="Budget kooduthalam, pakshe privacy kittum ennu urppaakkana 'private boat' ennu chodikkanam. Sharing bootil vere aalukal undaakam. Niyengalu privacy veyanno?")
