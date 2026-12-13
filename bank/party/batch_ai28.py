# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptt120', 'anniversary', 'B', 'sunset', '3 കാര്യം: ആനിവേഴ്സറി യാത്ര', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ'), ('V', 'V', 'രശ്മീ, സമയക്രമം വളരെ പ്രധാനമാണ്'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ മുൻകൂട്ടി ഉറപ്പാക്കൂ')],
 'സന്തോഷകരമായ യാത്ര\nസ്വന്തമാക്കൂ', topics.CTAS['party'][0], theme='tip',
 cap_ml='ആനിവേഴ്സറി യാത്ര കൂടുതൽ മനോഹരമാക്കാൻ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Three things to keep in mind for an anniversary trip. Get all details confirmed on WhatsApp.',
 cap_mg='Anniversary yathrakku 3 karyangal shradhikkuka. Ella vivarangalum WhatsApp-il chodichu urappakkuka.')
