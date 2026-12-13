# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtt151', 'photo_route', 'B', 'sunset', '3 കാര്യം: നല്ല കാഴ്ചകൾക്ക്.', [('A', 'wide', 'ലിജോ, ഫോട്ടോ എടുക്കാൻ നല്ല സ്ഥലം വേണം.'), ('V', 'V', 'രശ്മീ, സൂര്യഅസ്തമയം എവിടെ കാണാം?'), ('A', 'A', 'കായലിലെ കാഴ്ചകൾ ഓരോ ദിവസവും മാറും.'), ('V', 'wide', 'റൂട്ട് വിവരങ്ങൾ എഴുതി വാങ്ങുക.')],
 'നല്ല കാഴ്ചകൾക്കായി\nറൂട്ട് ചോദിക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='നല്ല ഫോട്ടോ എടുക്കാൻ ഏത് റൂട്ടാണ് നല്ലതെന്ന് ചോദിക്കുക. സമയവും കാഴ്ചകളും മാറാം.',
 cap_en='Want great sunset photos? Ask where the boat stops during the evening cruise.',
 cap_mg='Photo edukkan nalla sthalam evide? Route munkootti chodhikkuka.')
