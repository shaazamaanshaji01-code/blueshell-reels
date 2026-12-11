# party: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd009', 'proposal', 'A', 'canal', 'പ്രൊപ്പോസ് പ്ലാൻ ചെയ്യുമ്പോൾ?', [('A', 'wide', 'സുനിലേ, ബോട്ട്\u200cൽ പ്രൊപ്പോസ് ചെയ്യാൻ, എന്താണ് തയ്യാറാക്കേണ്ടത്?'), ('V', 'V', 'പ്രിയേ, ഓപ്പറേറ്ററുടെ സൗകര്യങ്ങൾ എന്താണ്?'), ('A', 'A', 'അലങ്കാരം, പ്രത്യേക സമയം, കേക്ക് എന്നിവ മുൻകൂട്ടി വാട്ട്സ്ആപ്പിൽ ഉറപ്പാക്കി, ഡെക്കിൽ ചലനങ്ങൾ നിയന്ത്രിച്ച് സുരക്ഷ ഉറപ്പാക്കൂ.'), ('V', 'wide', 'പ്ലാൻ സങ്കീർണ്ണമല്ല, സ്നേഹം മാത്രം.')],
 'പ്രേമം പറക്കും\nബോട്ട്\u200cൽ', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ട്\u200cൽ പ്രൊപ്പോസ് ചെയ്യാൻ എന്തു ചോദിക്കണം? അലങ്കാരം, സമയം, കേക്ക് എന്നിവ വാട്ട്സ്ആപ്പിൽ ഉറപ്പാക്കൂ. നിങ്ങളുടെ പ്രൊപ്പോസ് പ്ലാൻ എന്താണ്?',
 cap_en='What should you ask for a houseboat proposal? Secure decoration, timing, and cake on WhatsApp. What is your proposal plan?',
 cap_mg='Boat il propose cheyyan evide ask cheyyanam? Decoration, timing, cake WhatsApp il confirm cheyyu. Ningalude propose plan enthanu?')
