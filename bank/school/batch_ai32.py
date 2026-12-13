# school: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct144', 'school_teacher', 'B', 'classroom', '3 കാര്യം: സ്കൂൾ ട്രിപ്പ് സുരക്ഷ', [('A', 'wide', 'ആദർശേ, 3 കാര്യം: സ്കൂൾ ട്രിപ്പ് സുരക്ഷ'), ('V', 'V', 'നിമ്മീ, ഒറ്റ ബന്ധപ്പെടുന്ന വ്യക്തി, ലൈഫ് ജാക്കറ്റ്, ഡെക്ക് മേൽ നിരീക്ഷണം'), ('A', 'A', 'വാട്ട്സ്ആപ്പ്‑ൽ എല്ലാം എഴുതിയുള്ള സ്ഥിരീകരണം നേടുക'), ('V', 'wide', 'എഴുത്തിൽ ഉറപ്പുണ്ടെങ്കിൽ, ആശങ്കയില്ല')],
 'മൂന്ന് ചുവടു\nസുരക്ഷ ഉറപ്പ്', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ ട്രിപ്പ് സുരക്ഷയ്ക്ക് മൂന്ന് പ്രധാന ചുവടുകൾ: ഏകബന്ധം, ലൈഫ് ജാക്കറ്റ്, ഡെക്ക് മേൽ നിരീക്ഷണം. വാട്ട്സ്ആപ്പ്‑ൽ എഴുതിയ സ്ഥിരീകരണം നേടുക. നിങ്ങൾ ഇതു ചെയ്തോ?',
 cap_en='Three key steps for school trip safety: single contact, life jackets, deck supervision. Get written confirmation via WhatsApp. Have you done this?',
 cap_mg='School trip safety-ku three steps: single contact, life jacket, deck supervision. WhatsApp-il written confirmation kittuka. Ninge done?')

