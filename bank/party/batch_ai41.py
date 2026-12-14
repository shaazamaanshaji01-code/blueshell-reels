# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptt177', 'proposal', 'B', 'canal', '3 കാര്യം: പ്രൊപ്പോസ് ചെയ്യാൻ.', [('A', 'wide', 'സുനിലേ, മികച്ച നിമിഷത്തിനായി ഒരുങ്ങുമ്പോൾ.'), ('V', 'V', 'പ്രിയേ, ഏത് സമയമാണ് ഏറ്റവും അനുയോജ്യം?'), ('A', 'A', 'റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിച്ചറിയുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ചെറിയ കാര്യങ്ങൾ\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['party'][0], theme='tip',
 cap_ml='ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹമുണ്ടോ? ഈ മൂന്ന് കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to propose during a boat trip? Keep these three things in mind and confirm on WhatsApp. Send this video to your friend.',
 cap_mg='Boat trip-il propose cheyyan agrahamentundo? EE moonu karyangal WhatsApp-il chodichu manasilakkuka. Send this video to your friend.')
