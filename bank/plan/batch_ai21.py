# plan: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld105', 'out_of_state', 'A', 'canal', 'ടാമിൽ നാടു, കർണാടകയിൽ നിന്ന് വരുമ്പോൾ?', [('A', 'wide', 'സുനിലേ, പുറത്തുനിന്ന് വരുമ്പോൾ ഏത് ബോട്ട് എടുക്കണം എന്ന് അറിയില്ല.'), ('V', 'V', 'പ്രിയേ, വയ്ക്കേണ്ട കാര്യങ്ങൾ വ്യത്യാസപ്പെട്ടിരിക്കാം.'), ('A', 'A', 'ബോട്ടിലെ സൗകര്യങ്ങൾ, വെള്ളം, ഭക്ഷണം എല്ലാം എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'വാഗ്ദാനങ്ങളില്ല. എഴുതിയവ മാത്രം വിശ്വാസം.')],
 'വാഗ്ദാനം മോശം.\nഎഴുത്ത് നല്ലത്.', topics.CTAS['plan'][0], theme='faq',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് വരുമ്പോൾ ബോട്ടിന്റെ സൗകര്യങ്ങൾ മുൻകൂട്ടി അറിയുക. ഭക്ഷണം, വെള്ളം, സൗകര്യങ്ങൾ എല്ലാം എഴുതി വാങ്ങുക. വാഗ്ദാനങ്ങളെക്കാൾ എഴുത്താണ് വിശ്വസനീയം. നിങ്ങൾ പുറത്തുനിന്ന് വരുന്നതാണോ?',
 cap_en='When coming from other states, know the boat facilities beforehand. Get food, water, and facilities in writing. Written details are more reliable than promises. Are you coming from out of state?',
 cap_mg='Methu samasthanangalil ninnu vrunnaavarkku boat soucharyangal munpe ariyuka. Bhojanam, vellam, soucharyangal ellam ezuthi vanguka. Vagdanangalekkal ezuthaanu viswasaneeyam. Ninge purathunnillu varaanaathano?')
