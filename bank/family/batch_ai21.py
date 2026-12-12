# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt101', 'non_swimmers', 'B', 'sunset', '3 കാര്യം: നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ!', [('A', 'wide', 'ലിജോ, ഡെക്കിൽ ഇരിക്കുമ്പോൾ ജാക്കറ്റ് നിർബന്ധമാണ്.'), ('V', 'V', 'രശ്മീ, എല്ലാവർക്കും കറക്റ്റ് സൈസ് കിട്ടുമോ?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് ലഭ്യത വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കാൻ ഇത് സഹായിക്കും.')],
 'സുരക്ഷിത യാത്ര\nനമ്മുടെ കയ്യിൽ', topics.CTAS['family'][0], theme='tip',
 cap_ml='നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ ഇരിക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് വേണം. കുട്ടികൾക്കും മുതിർന്നവർക്കും കറക്റ്റ് സൈസ് ഉണ്ടെന്ന് ചോദിച്ചറിയുക. സുരക്ഷിതമായി യാത്ര ചെയ്യാൻ ഇത് ശ്രദ്ധിക്കൂ.',
 cap_en='Non-swimmers must wear life jackets on the deck. Check for the right sizes on WhatsApp. Have you confirmed this for your group?',
 cap_mg='Nīntal aṟiyāttavar kkaḷil irikkumboḷ laiph jākkaṭṭu venam. Kuṭṭikaḷkkum mutirnnvarkkum ṭhikkāya sais uṇṇeṟiyuka. Surakṣitamāya yātrākkāyi ithu śraddhikkū.')
