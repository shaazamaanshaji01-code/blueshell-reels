# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtt158', 'lake_vs_canal', 'A', 'canal', '3 കാര്യം: കായലും തോടും കാണാൻ.', [('A', 'wide', 'സുനിലേ, വലിയ കായലും ഇടുങ്ങിയ തോടുകളും കാണണം.'), ('V', 'V', 'പ്രിയേ, എല്ലാ ബോട്ടിനും തോടുകളിലേക്ക് പോകാൻ പറ്റുമോ?'), ('A', 'A', 'ബോട്ട് സൈസ് അനുസരിച്ച് റൂട്ട് മാറാറുണ്ട്.'), ('V', 'wide', 'ഏത് വഴിയാണ് പോകുന്നതെന്ന് വാട്സാപ്പിൽ ചോദിക്കൂ.')],
 'തോടുകൾ കാണാൻ\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['route'][0], theme='tip',
 cap_ml='വെമ്പനാട് കായലും ചെറിയ തോടുകളും കാണാൻ ആഗ്രഹമുണ്ടോ? ബോട്ടിന്റെ വലിപ്പം അനുസരിച്ച് റൂട്ട് മാറാറുണ്ട്. ആലപ്പുഴയിൽ കായൽ യാത്ര ചെയ്യുമ്പോൾ നിങ്ങൾ ഏത് വഴിയാണ് തിരഞ്ഞെടുക്കാറുള്ളത്?',
 cap_en='Want to see both Vembanad lake and narrow canals on your houseboat trip? Routes depend on boat size and water levels. Which do you prefer more, the big lake or small canals?',
 cap_mg='Vembanad kayalum cheriya thodukalum kaanan agrahamundo? Botinte valippam anusارichu route maararundu. Alappuzhayil kayal yathra cheyyumbol ningal ethu vazhiyaanu theredukkunnathu?')
