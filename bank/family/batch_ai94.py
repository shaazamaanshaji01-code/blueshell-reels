# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd387', 'kids_small', 'A', 'homestay', 'ആദ്യ യാത്രയിൽ ഈ 3 കാര്യം ചോദിക്കൂ', [('A', 'wide', 'ജോമോനേ, ആദ്യ കുടുംബ യാത്രയിൽ എന്ത് ചോദിക്കണം?'), ('V', 'V', 'ടീനേ, ലൈഫ് ജാക്കറ്റ്, ബോർഡിംഗ് സഹായം, ഭക്ഷണ സൗകര്യം ചോദിക്കുക.'), ('A', 'A', 'എന്ത് ഭക്ഷണ സൗകര്യം?'), ('V', 'wide', 'കുട്ടികൾക്ക് മിൽഡ് ഫുഡ് ഉണ്ടോ എന്ന് ചോദിക്കുക.'), ('V', 'V', 'ഇവെല്ലാം റൈറ്റിംഗ് ആയി എടുത്ത് സൗകര്യപ്പെട്ട് യാത്ര ചെയ്യൂ.'), ('A', 'wide', 'ശരി, ഞാൻ ചോദിക്കുന്നു.')],
 '3 ചോദ്യം\nറൈറ്റിംഗ് ആയി', topics.CTAS['family'][0], theme='crm',
 cap_ml='ആദ്യ കുടുംബ യാത്രയിൽ 3 കാര്യം ചോദിക്കുക. ലൈഫ് ജാക്കറ്റ്, ബോർഡിംഗ്, ഭക്ഷണം. നിങ്ങളുടെ യാത്രയിൽ ഇത് ചോദിച്ചോ?',
 cap_en='Ask 3 things for first family trip. Life jackets, boarding, food. Did you ask in your trip?',
 cap_mg='Aadya kuttumbam yaathra-il 3 karyam chodikku. Life jacket, boarding, food. Ngingalude yaathra-il ithu chodikku?')
