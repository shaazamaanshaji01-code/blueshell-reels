# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd055', 'non_swimmers', 'B', 'houseboat', 'നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ നിൽക്കുമ്പോൾ', [('A', 'wide', 'ബൈജൂ, തുറന്ന ഡെക്കിൽ നിൽക്കുമ്പോൾ ശ്രദ്ധ വേണം'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ലഭ്യമമാണോ?'), ('A', 'A', 'കുട്ടികൾക്കും ചെറിയ സൈസ് ജാക്കറ്റ് ചോദിക്കൂ'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കാൻ ഇത് നിർബന്ധമാണ്')],
 'ലൈഫ് ജാക്കറ്റ്\nഉറപ്പാക്കുക', topics.CTAS['family'][0], theme='faq',
 cap_ml='നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ നിൽക്കുമ്പോൾ ശ്രദ്ധിക്കണം. കുട്ടികൾക്കുള്ള ലൈഫ് ജാക്കറ്റ് ചോദിച്ചു വാങ്ങുക. സുരക്ഷയ്ക്ക് മുൻഗണന നൽകാറുണ്ടോ?',
 cap_en='Non-swimmers must be careful on open decks. Always ask for kids-sized life jackets too. Do you prioritize safety always?',
 cap_mg='Neenthal ariyathavar deck-il nilkumbol sredhikkuka. Kuttikalkulla life jacket chodichu vanguka. Surakshakku munganana nalkarundo?')
