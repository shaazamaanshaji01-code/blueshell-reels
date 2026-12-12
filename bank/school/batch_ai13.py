# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct056', 'school_teacher', 'A', 'veranda', '3 കാര്യം: സ്കൂൾ ടൂറിന് ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബാലാ, ടൂർ പ്ലാൻ ചെയ്യുമ്പോൾ എന്ത് ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, ആദ്യം എന്താണ് നോക്കേണ്ടത്?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി അറിയുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വിവരങ്ങൾ\nഎഴുതി വാങ്ങുക', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ ടൂർ പ്ലാൻ ചെയ്യുമ്പോൾ മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ബോർഡിങ് സമയം ചോദിച്ചറിയുക. ഈ റീൽ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Note three main points while planning a school tour. Ask about boarding time. Send this reel to friends.',
 cap_mg='School tour plan cheyyumbo moonu pradhaana kaaryangal shraddhikkuka.')
