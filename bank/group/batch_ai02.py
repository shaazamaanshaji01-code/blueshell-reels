# group: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grt013', 'office_friends', 'A', 'houseboat', '3 കാര്യം:\nഗ്രൂപ്പ് ഹൗസ്\u200cബോട്ട് പ്ലാൻ', [('A', 'wide', 'ബൈജൂ, A: ഗ്രൂപ്പിന്റെ വലിപ്പം, ശേഷി, ബെഡ്\u200cറൂം.'), ('V', 'V', 'ലക്ഷ്മീ, B: മ്യൂസിക്, സമയം, മാറ്റം.'), ('A', 'A', 'A: എല്ലാം വാട്ട്സ്ആപ്പ്‑ൽ എഴുതി, ഒപ്പിട്ടു.'), ('V', 'wide', 'B: എഴുത്തിൽ ഉറപ്പ്, ആശങ്ക ഇല്ല.')],
 'എഴുത്തിൽ ഉറപ്പ്, സുഖം\nപ്ലാൻ സഫലമാകും', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പ് ഹൗസ്\u200cബോട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ മൂന്ന് പ്രധാന കാര്യങ്ങൾ: ആളുകളുടെ എണ്ണം, ബെഡ്\u200cറൂം, മ്യൂസിക് നിയമം. ഇവയെല്ലാം വാട്ട്സ്ആപ്പിൽ എഴുതിയ സ്ഥിരീകരണത്തോടെ ഉറപ്പാക്കുക. നിങ്ങൾ ഇതു ചെയ്തു കഴിഞ്ഞോ?',
 cap_en='When planning a group houseboat trip, focus on three things: people count, bedrooms, and music rules. Confirm all via WhatsApp. Have you done this?',
 cap_mg='Group houseboat plan cheyyumbol three things: people count, bedroom, music rules. WhatsAppil confirm cheyyuka. Done yet?')

